"""Protocol fixtures for generated support files; no provider credentials or network fees."""
import hashlib
import io
import json
import os
import pickle
import socket
import tempfile
import threading
import time
import traceback
import unittest
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from types import SimpleNamespace
from unittest import mock
from urllib.parse import urlsplit, parse_qs

import urllib3

import ucloud_managed_agents as sdk
from ucloud_managed_agents import Client
from ucloud_managed_agents.eventstream import EventStream, StreamProtocolError
from ucloud_managed_agents.lifecycle import CursorLoop, StreamDisconnected, Turn
from ucloud_managed_agents.exceptions import ApiException
from ucloud_managed_agents.models.event_input import EventInput

EVENT = {"id":"evt_1", "type":"agent.message", "processed_at":None,
         "input_event_id":"in_1", "content":[{"type":"text", "text":"你好"}]}

def frame(event=EVENT, ending=b'\n'):
    return b'data: '+json.dumps(event, ensure_ascii=False).encode()+ending+ending

class Body(io.BytesIO):
    def __init__(self, data, chunk=1):
        super().__init__(data); self.chunk=chunk; self.released=False; self.headers={"Content-Type":"text/event-stream"}
    def read1(self, n): return self.read(min(n, self.chunk))
    def release_conn(self): self.released=True

def stream(data, chunk=1, **kwargs):
    return EventStream(SimpleNamespace(response=Body(data, chunk)), **kwargs)

@contextmanager
def server(handle):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *_): pass
        def reply(self, value, status=200, mime='application/json', headers=None):
            data = value if isinstance(value, bytes) else json.dumps(value).encode()
            self.send_response(status); self.send_header('Content-Type', mime)
            self.send_header('Content-Length', str(len(data)))
            for k,v in (headers or {}).items(): self.send_header(k,v)
            self.end_headers(); self.wfile.write(data)
        def do_GET(self): handle(self, b'')
        def do_POST(self): handle(self, self.rfile.read(int(self.headers.get('Content-Length',0))))
        do_PUT=do_POST
    http=ThreadingHTTPServer(('127.0.0.1',0),Handler)
    worker=threading.Thread(target=http.serve_forever,args=(.01,),daemon=True); worker.start()
    try: yield f'http://127.0.0.1:{http.server_port}'
    finally: http.shutdown(); http.server_close(); worker.join()

class Decode(unittest.TestCase):
    def test_boolean_const_response_uses_python_boolean(self):
        from ucloud_managed_agents.models.response_vault_deleted import ResponseVaultDeleted
        value = {'id':'vlt_test', 'type':'vault_deleted', 'deleted': True}
        self.assertTrue(ResponseVaultDeleted.from_dict(value).deleted)
        with self.assertRaises(ValueError):
            ResponseVaultDeleted.from_dict(dict(value, deleted=False))

    def test_typed_request_dict_is_not_silently_serialized_as_null(self):
        value={'type':'user.message','content':[{'type':'text','text':'hello'}]}
        self.assertEqual(EventInput.model_validate(value).to_dict(),value)
        with self.assertRaises(ValueError): EventInput.model_validate({'type':'unknown'})

    def test_every_byte_utf8_cr_lf_and_multiline(self):
        for ending in (b'\n', b'\r', b'\r\n'):
            payload=json.dumps(EVENT,ensure_ascii=False).encode().replace(b', ', b','+ending+b'data: ')
            raw=b'\xef\xbb\xbf:heartbeat'+ending+b'id: evt_1'+ending+b'event: agent.message'+ending+b'data: '+payload+ending+ending
            with stream(raw) as s:
                self.assertEqual(next(s).actual_instance.content[0].text,'你好')
                with self.assertRaises(StopIteration): next(s)
            self.assertTrue(s._response.closed); self.assertTrue(s._response.released)

    def test_close_stops_buffered_delivery(self):
        s=stream(frame()+frame(),chunk=4096); next(s); s.close(); s.close()
        with self.assertRaises(StopIteration): next(s)

    def test_invalid_and_oversized_frames_release_connection(self):
        for raw in (b'data: {}\n', b'data: {}', b'data: \xff\n\n', b'data: nope\n\n', b'data: '+b'x'*100+b'\n\n'):
            s=stream(raw,max_frame_bytes=64)
            with self.assertRaises(Exception): list(s)
            self.assertTrue(s._response.closed)

    def test_unknown_event_is_protocol_error(self):
        s=stream(frame(dict(EVENT,type='agent.future')))
        with self.assertRaises(Exception): next(s)
        self.assertTrue(s._response.closed)

class HTTP(unittest.TestCase):
    def test_wrong_media_type_rejected_and_client_close_releases_stream(self):
        def handle(h,_): h.reply(frame(),mime='application/json')
        with server(handle) as url, Client(url,'test') as client:
            with self.assertRaises(StreamProtocolError): client.sessions.stream_events('s')
        def handle(h,_): h.reply(frame(),mime='text/event-stream; charset=utf-8')
        with server(handle) as url:
            client=Client(url,'test'); s=client.sessions.stream_events('s'); client.close()
            with self.assertRaises(StopIteration): next(s)

    def test_errors_headers_and_never_replay_keyless_writes(self):
        requests=[]
        def handle(h,raw):
            requests.append((h.command,h.headers,raw))
            h.reply({'type':'error','error':{'type':'api_error','code':'SERVICE_UNAVAILABLE','message':'retry later'}},503)
        with server(handle) as url, Client(url,'test') as client:
            for key in (None,'once'):
                with self.assertRaises(ApiException) as exc: client.start_turn('s','hello',idempotency_key=key)
                self.assertEqual(exc.exception.status,503)
        self.assertEqual(len(requests),2)
        self.assertEqual(requests[0][1]['x-api-key'],'test')
        self.assertIsNone(requests[0][1].get('Idempotency-Key'))
        self.assertEqual(requests[1][1]['Idempotency-Key'],'once')

    def test_redirect_does_not_send_key_to_other_host(self):
        leaked=[]
        with server(lambda h,_:(leaked.append(h.headers.get('x-api-key')),h.reply({}))) as target:
            with server(lambda h,_:h.reply(b'',302,headers={'Location':target})) as url, Client(url,'test') as client:
                with self.assertRaises(ApiException): client.models.list_models()
        self.assertEqual(leaked,[])

    def test_paging_and_cursor_loop(self):
        def handle(h,_):
            cursor=parse_qs(urlsplit(h.path).query).get('page')
            h.reply({'data':[dict(EVENT,id='2' if cursor else '1')],'next_page':'p' if not cursor else None})
        with server(handle) as url, Client(url,'test') as c:
            self.assertEqual([x.actual_instance.id for x in c.pages('listEvents',id='s')],['1','2'])
            with self.assertRaises(ValueError): list(c.pages('getTurn'))
        with server(lambda h,_:h.reply({'data':[],'next_page':'same'})) as url, Client(url,'test') as c:
            with self.assertRaises(CursorLoop): list(c.pages('listEvents',id='s'))

    def test_paging_from_an_offset_sends_it_once(self):
        # The server refuses offset together with the cursor (after_id for files, page elsewhere), as the API does.
        rows=['a','b','c','d','e']
        def item(op,i):
            if op=='listFiles':
                return dict(id=i,type='file',filename=i,mime_type='text/plain',size_bytes=1,sha256='h',own_key=True,session_id=None,
                            origin='upload',input_event_id=None,downloadable=True,created_by='u',created_at='2030-01-01T00:00:00Z',expires_at=None)
            return dict(id=i,display_title=i,name=None,description=None,source_type='custom',latest_version='1',protection_enabled=False,
                        publication_count=0,updated_at='2030-01-01T00:00:00Z')
        for op,path,cursor in (('listFiles','/v1/files','after_id'),('listSkills','/v1/skills','page')):
            seen=[]
            def handle(h,_,path=path,cursor=cursor,op=op):
                q={k:v[0] for k,v in parse_qs(urlsplit(h.path).query).items()}; seen.append(q)
                if urlsplit(h.path).path!=path: return h.reply({'error':{'type':'not_found','message':'x'}},404)
                if 'offset' in q and cursor in q: return h.reply({'error':{'type':'invalid_request_error','message':'offset and cursor'}},400)
                start=int(q['offset']) if 'offset' in q else rows.index(q[cursor])+1 if cursor in q else 0
                part=rows[start:start+int(q['limit'])]; more=start+len(part)<len(rows)
                body={'data':[item(op,i) for i in part]}
                if cursor=='after_id': body.update(has_more=more,first_id=part[0] if part else None,last_id=part[-1] if part else None,total_count=len(rows))
                else: body.update(next_page=part[-1] if more else None,total_count=len(rows))
                h.reply(body)
            with server(handle) as url, Client(url,'test') as c:
                got=[x.id for x in c.pages(op,offset=1,limit=2,order='desc',q='r')]
            self.assertEqual(got,['b','c','d','e'],op)
            self.assertEqual([q.get('offset') for q in seen],['1',None],op)
            self.assertEqual([q.get(cursor) for q in seen],[None,'c'],op)
            self.assertTrue(all(q.get('order')=='desc' and q.get('q')=='r' and q.get('limit')=='2' for q in seen),(op,seen))

    def test_follow_stream_first_merge_update_and_reconnect(self):
        order=[]; streams=0
        def handle(h,_):
            nonlocal streams
            if '/stream' in h.path:
                streams+=1; order.append('stream')
                h.reply(frame(EVENT)+frame(dict(EVENT,processed_at='2026-11-30T00:00:00Z')),mime='text/event-stream')
            else:
                order.append('history'); h.reply({'data':[EVENT],'next_page':None})
        with server(handle) as url, Client(url,'test') as c:
            events=[]
            with self.assertRaises(StreamDisconnected):
                for event in c.follow('s',reconnects=1): events.append(event.to_dict())
            self.assertEqual(len(events),2); self.assertIsNone(events[0]['processed_at']); self.assertTrue(events[1]['processed_at'])
        self.assertEqual(order,['stream','history','stream','history']); self.assertEqual(streams,2)

    def test_upload_download_and_turn_states(self):
        parts=[]; writes=[]; part_data=b'0123456789'; input_event=dict(EVENT,type='user.message',id='in_1')
        upload={'id':'up','type':'upload','filename':'file.bin','mime_type':'application/octet-stream',
                'size_bytes':10,'sha256':hashlib.sha256(part_data).hexdigest(),'part_size':4,'part_count':3,'state':'pending','parts':[],'created_at':'2026-11-30T00:00:00Z','expires_at':'2026-12-01T00:00:00Z'}
        result={'id':'f','type':'file','filename':'file.bin','mime_type':'application/octet-stream','size_bytes':10,
                'sha256':upload['sha256'],'created_at':'2026-11-30T00:00:00Z','scope_id':None,'input_event_id':None,'state':'ready','own_key':True,'origin':'upload','downloadable':True,'created_by':'u'}
        def handle(h,raw):
            path=urlsplit(h.path).path
            if path=='/v1/uploads':
                body=json.loads(raw); self.assertEqual(body['sha256'],upload['sha256']); h.reply(upload)
            elif '/parts/' in path:
                self.assertEqual(h.headers.get('x-part-sha256'),hashlib.sha256(raw).hexdigest()); parts.append(raw)
                h.reply({'part_number':len(parts),'size_bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()})
            elif path.endswith('/complete'): h.reply(result)
            elif path.endswith('/content'): h.reply(part_data,mime='application/octet-stream')
            elif path.endswith('/events'):
                writes.append(json.loads(raw)); h.reply({'data':[input_event]})
            elif '/turns/' in path: h.reply({'input_event_id':'in_1','status':'requires_action','answer':None,'response_event_id':None,'error':None,'pending_actions':[]})
            else: h.reply(result)
        with server(handle) as url, Client(url,'test') as c, tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'file.bin'; path.write_bytes(part_data)
            self.assertEqual(c.upload_file(path).id,'f'); self.assertEqual(b''.join(parts),part_data)
            destination=io.BytesIO(); c.download_file('f',destination); self.assertEqual(destination.getvalue(),part_data)
            turn=c.start_turn('s','hello',idempotency_key='once'); self.assertEqual(turn.wait().status,'requires_action')
            turn.confirm('call','allow'); turn.submit_function_result('call','ok'); turn.interrupt()
            self.assertEqual([x['events'][0]['type'] for x in writes],['user.message','user.tool_confirmation','user.custom_tool_result','user.interrupt'])
            with self.assertRaises(ValueError): turn.confirm('call','auto')
            with self.assertRaises(TimeoutError): turn.wait(timeout=0)

def assert_copies(test, error):
    """Errors cross process boundaries (multiprocessing, task queues) with their attributes."""
    copy=pickle.loads(pickle.dumps(error))
    test.assertEqual((type(copy),str(copy),vars(copy)),(type(error),str(error),vars(error)))

class OfflineHistory(Client):
    """Real follow/pages over in-memory pages: 10,000+ events without HTTP or model parsing."""
    def __init__(self, count):
        super().__init__('http://127.0.0.1:1','test'); self.count=count
    def invoke(self, operation, **kwargs):
        if operation=='streamEvents': return stream(b'')
        start=int(kwargs.get('page') or 0); end=min(self.count,start+kwargs['limit'])
        page=SimpleNamespace(data=[{'id':f'e{i}','processed_at':None} for i in range(start,end)])
        page.to_dict=lambda:{'next_page':str(end) if end<self.count else None}
        return page

class FollowLimit(unittest.TestCase):
    def collect(self, events):
        """Return the delivered events and the exception that ended the iteration."""
        seen=[]
        try:
            for event in events: seen.append(event if isinstance(event,dict) else event.to_dict())
        except Exception as error: return seen,error
        return seen,None

    @contextmanager
    def session(self, history, live):
        """Serve `history` two events per page and `live` on the stream."""
        def handle(h,_):
            url=urlsplit(h.path)
            if url.path.endswith('/stream'): return h.reply(b''.join(map(frame,live)),mime='text/event-stream')
            start=int(parse_qs(url.query).get('page',['0'])[0]); end=start+2
            h.reply({'data':history[start:end],'next_page':str(end) if end<len(history) else None})
        with server(handle) as url, Client(url,'test') as c: yield c

    def test_default_limit_reads_a_long_session(self):
        seen,error=self.collect(OfflineHistory(10001).follow('s'))
        self.assertEqual(len(seen),10001); self.assertIsInstance(error,StreamDisconnected)

    def test_explicit_limit_boundary(self):
        for count in (9999,10000):
            seen,error=self.collect(OfflineHistory(count).follow('s',max_seen=10000))
            self.assertEqual(len(seen),count); self.assertIsInstance(error,StreamDisconnected)
        seen,error=self.collect(OfflineHistory(10001).follow('s',max_seen=10000))
        self.assertEqual([x['id'] for x in seen],[f'e{i}' for i in range(10000)])
        self.assertIsInstance(error,BufferError)
        self.assertIn('max_seen',str(error)); self.assertIn('10000',str(error))
        self.assertIsInstance(error,sdk.EventMergeLimitExceeded)
        self.assertEqual((error.max_seen,error.session_id,error.last_event_id),(10000,'s','e9999')); assert_copies(self,error)

    def test_limit_in_history_and_live_stream_then_recovery(self):
        events=[dict(EVENT,id=f'e{i}') for i in range(5)]
        done=dict(events[1],processed_at='2026-11-30T00:00:00Z')
        cases=((events,[]),                                          # reached while reading history
               (events[:2],[events[1],done,events[0],*events[2:]]))  # reached on the live stream, after repeats
        for history,live in cases:
            with self.subTest(history=len(history)), self.session(history,live) as c:
                # reconnects must not retry a local limit.
                seen,error=self.collect(c.follow('s',max_seen=4,reconnects=3))
                self.assertEqual([x['id'] for x in seen if not x['processed_at']],['e0','e1','e2','e3'])
                self.assertEqual([x['id'] for x in seen if x['processed_at']],['e1'] if live else [])
                self.assertIsInstance(error,BufferError); self.assertNotIsInstance(error,(StreamDisconnected,OSError))
                self.assertIn('max_seen',str(error))
                self.assertIsInstance(error,sdk.EventMergeLimitExceeded); self.assertEqual(error.last_event_id,'e3')
                # README recovery: follow again with a larger limit and skip handled (ID, processed) pairs.
                handled={(x['id'],bool(x['processed_at'])) for x in seen}
                again,error=self.collect(c.follow('s',max_seen=100))
                self.assertIsInstance(error,StreamDisconnected)
                rest=[x for x in again if (x['id'],bool(x['processed_at'])) not in handled]
                self.assertEqual([x['id'] for x in rest],['e4'])

    def test_repeated_ids_and_updates_do_not_use_the_limit(self):
        done=dict(EVENT,processed_at='2026-11-30T00:00:00Z')
        with self.session([EVENT,EVENT],[EVENT,done,done,EVENT]) as c:
            seen,error=self.collect(c.follow('s',max_seen=1))
            self.assertEqual([bool(x['processed_at']) for x in seen],[False,True])
            self.assertIsInstance(error,StreamDisconnected)

class ApiKey(unittest.TestCase):
    def test_unusable_key_is_rejected_before_any_request_without_leaking(self):
        requests=[]
        with server(lambda h,_:(requests.append(h.path),h.reply({'data':[]}))) as url:
            for bad in ('\u2028','中文','é','\n','\r\n','\t','\x00','\x7f','\udc80'):
                key=f'Zq7Xw9{bad}Jk4Vp8'
                for source in ('argument','environment'):
                    with self.subTest(bad=ascii(bad),source=source):
                        env={'MANAGED_AGENTS_API_KEY':key if source=='environment' else 'unused'}
                        # os.environ itself cannot hold NUL.
                        with mock.patch('os.environ',{**os.environ,**env}), self.assertRaises(ValueError) as caught:
                            Client(url,key if source=='argument' else None).models.list_models()
                        error=caught.exception
                        self.assertNotIsInstance(error,UnicodeError)
                        self.assertIsNone(error.__cause__); self.assertIsNone(error.__context__)
                        text=' '.join((str(error),repr(error),repr(error.args),repr(vars(error))))
                        for part in [key[i:i+3] for i in range(len(key)-2)]+[bad,ascii(bad)[1:-1]]: self.assertNotIn(part,text)
                        self.assertIn('ASCII',str(error))
                        self.assertEqual('MANAGED_AGENTS_API_KEY' in str(error),source=='environment')
                        self.assertIsInstance(error,sdk.InvalidApiKey)
        self.assertEqual(requests,[])

    def test_sdk_frames_do_not_hold_a_rejected_key(self):
        package=str(Path(sdk.__file__).parent); text='Zq7Xw9\u2028Jk4Vp8'
        parts=[half[i:i+3] for half in ('Zq7Xw9','Jk4Vp8') for i in range(4)]
        for argument in (text,text.encode(),None):  # None: read from the environment
            with self.subTest(argument=type(argument).__name__):
                # Not assertRaises: it clears the frames' locals, which error monitoring would record.
                try:
                    with mock.patch('os.environ',{**os.environ,'MANAGED_AGENTS_API_KEY':text}): Client('http://127.0.0.1:1',argument)
                except ValueError as error: report=traceback.TracebackException.from_exception(error,capture_locals=True)
                else: self.fail('key accepted')
                frames=[x for x in report.stack if x.filename.startswith(package)]
                self.assertTrue(frames)
                shown=' '.join(f'{x.name} {x.line} {x.locals}' for x in frames)
                for part in [*parts,'\u2028','u2028','xe2']: self.assertNotIn(part,shown)

    def test_ascii_key_is_sent_unchanged(self):
        sent=[]; key=''.join(map(chr,range(0x21,0x7f)))+' end'
        with server(lambda h,_:(sent.append(h.headers.get_all('x-api-key')),h.reply({'data':[],'next_page':None}))) as url:
            for value in (key,key.encode()):
                with Client(url,value) as c: c.invoke('listEvents',id='s')
            with mock.patch.dict(os.environ,MANAGED_AGENTS_API_KEY=key), Client(url) as c: c.invoke('listEvents',id='s')
        self.assertEqual(sent,[[key]]*3)

class TurnWait(unittest.TestCase):
    RUNNING={'input_event_id':'in_1','status':'running','answer':None,'response_event_id':None,'error':None,'pending_actions':[]}
    ACTION={'id':'call_1','type':'approval','name':'bash','input':{}}

    def expire(self, answers, timeout=.4):
        """Answer the first polls at once, then never answer again."""
        answers=list(answers); requests=[]; release=threading.Event()
        def handle(h,_):
            requests.append(h.command)
            if answers: return h.reply(answers.pop(0))
            release.wait(10)
            try: h.reply(self.RUNNING)
            except OSError: pass
        with server(handle) as url, Client(url,'test') as c:
            try:
                with self.assertRaises(TimeoutError) as caught: Turn(c,'s','in_1').wait(timeout=timeout)
            finally: release.set()
        self.assertEqual(set(requests),{'GET'} if timeout else set())
        error=caught.exception
        self.assertIn('local Turn wait expired; server task remains active',str(error))
        self.assertIsInstance(error,sdk.TurnWaitTimeout)
        self.assertEqual((error.session_id,error.input_event_id),('s','in_1')); assert_copies(self,error)
        return error

    def test_still_running(self):
        error=self.expire([self.RUNNING])
        self.assertEqual((error.last_status,error.last_pending_actions),('running',[]))
        self.assertEqual(error.last_result.to_dict(),self.RUNNING); self.assertIn('running',str(error))

    def test_pending_actions_come_from_the_latest_poll(self):
        error=self.expire([self.RUNNING,dict(self.RUNNING,pending_actions=[self.ACTION])])
        self.assertEqual(error.last_status,'running')
        self.assertEqual([x.to_dict() for x in error.last_pending_actions],[self.ACTION])

    def test_no_successful_poll(self):
        for timeout in (.2,0):
            with self.subTest(timeout=timeout):
                error=self.expire([],timeout)
                self.assertEqual((error.last_result,error.last_status,error.last_pending_actions),(None,None,None))

    def simulate(self, timeout, lag=0, answer=None, *, honor_wait=True, connect=0, body=0):
        """Run wait() on a fake clock and return its outcome, every wait_ms and the elapsed time.

        Only the connection pool is replaced, so the SDK and urllib3 compute the real limits. A poll takes `connect`,
        then wait_ms plus `lag` for the response headers, then `body` seconds.
        """
        now=0.; waits=[]; errors=urllib3.exceptions
        def advance(seconds):
            nonlocal now
            now+=seconds
        def step(seconds, limit, error):
            advance(min(seconds,limit))
            if seconds>=limit: raise error
        class Response:
            status=200; reason='OK'; headers={'Content-Type':'application/json'}
            @property
            def data(_): advance(body); return json.dumps(answer or self.RUNNING).encode()
        def request(method, url, *, timeout, **_):
            self.assertEqual(method,'GET'); self.assertLess(len(waits),1000,'busy polling')
            waits.append(int(parse_qs(urlsplit(url).query)['wait_ms'][0]))
            limits=timeout.clone(); limits.start_connect()
            step(connect,limits.connect_timeout,errors.ConnectTimeoutError('connect'))
            step(lag+(waits[-1]/1000 if honor_wait else 0),limits.read_timeout,errors.ReadTimeoutError(None,'/','read'))
            return Response()
        clock=SimpleNamespace(monotonic=lambda:now,sleep=advance,get_clock_info=time.get_clock_info)
        client=Client('http://127.0.0.1:1','test'); client._api.rest_client.pool_manager=SimpleNamespace(request=request)
        with mock.patch('ucloud_managed_agents.lifecycle.time',clock), mock.patch('urllib3.util.timeout.time',clock):
            try: outcome=Turn(client,'s','in_1').wait(timeout=timeout)
            except Exception as error: outcome=error
        return outcome,waits,now

    def expire_simulated(self, timeout, *args, **kwargs):
        """simulate() a wait that must end with a local timeout exactly at the deadline."""
        error,waits,elapsed=self.simulate(timeout,*args,**kwargs)
        self.assertIsInstance(error,TimeoutError); self.assertAlmostEqual(elapsed,timeout)
        return error,waits

    def test_connecting_and_reading_share_the_deadline(self):
        for timeout,connect in ((1,.9),(3,2),(7,4.9)):
            with self.subTest(timeout=timeout):
                error,waits=self.expire_simulated(timeout,3600,connect=connect)
                self.assertIsNone(error.last_status); self.assertEqual(len(waits),1)

    def test_connecting_takes_at_most_five_seconds(self):
        for timeout in (5.5,60):
            error,_,elapsed=self.simulate(timeout,connect=3600)
            self.assertIsInstance(error,urllib3.exceptions.ConnectTimeoutError); self.assertAlmostEqual(elapsed,5)
        self.expire_simulated(3,connect=3600)

    def test_final_state_received_just_after_the_deadline_is_returned(self):
        result,_,elapsed=self.simulate(1,.05,dict(self.RUNNING,status='completed'),body=.6)
        self.assertEqual(result.status,'completed'); self.assertGreater(elapsed,1)

    def test_other_callers_keep_the_request_timeout_meaning(self):
        seen=[]
        def request(*_, timeout, **__):
            seen.append((timeout and (timeout.total,timeout.connect_timeout))); raise urllib3.exceptions.ProtocolError('stop')
        client=Client('http://127.0.0.1:1','test'); client._api.rest_client.pool_manager=SimpleNamespace(request=request)
        def call(limit):
            with self.assertRaises(urllib3.exceptions.ProtocolError): client.models.list_models(_request_timeout=limit)
        with self.assertRaises(urllib3.exceptions.ProtocolError): Turn(client,'s','in_1').wait(timeout=60)
        seen.clear()  # what wait() used must not affect later calls
        for limit in (30.,(7.,9.),None): call(limit)
        self.assertEqual(seen,[(30.,30.),(None,7.),None])

    def test_slow_connection_then_silence_over_a_socket(self):
        connect=urllib3.util.connection.create_connection
        def slow(*args, **kwargs): time.sleep(.4); return connect(*args,**kwargs)
        with socket.create_server(('127.0.0.1',0)) as silent, mock.patch('urllib3.util.connection.create_connection',slow):
            with Client(f'http://127.0.0.1:{silent.getsockname()[1]}','test') as c:
                started=time.monotonic()
                with self.assertRaises(TimeoutError): Turn(c,'s','in_1').wait(timeout=.5)
                elapsed=time.monotonic()-started
        self.assertGreaterEqual(elapsed,.49); self.assertLess(elapsed,.75)

    def test_polls_leave_time_for_the_answer(self):
        pending=dict(self.RUNNING,pending_actions=[self.ACTION])
        for timeout,limit in ((.1,1),(1,3),(3,4),(60,15)):
            for answer in (self.RUNNING,pending):
                with self.subTest(timeout=timeout,pending=answer is pending):
                    error,waits=self.expire_simulated(timeout,.05 if timeout>=1 else .02,answer)
                    self.assertEqual(error.last_status,'running')
                    self.assertEqual([x.to_dict() for x in error.last_pending_actions],answer['pending_actions'])
                    self.assertLessEqual(len(waits),limit)
                    if timeout==60: self.assertEqual(waits[:10],[5000]*10)
        # A slow link still leaves one observation.
        self.assertEqual(self.expire_simulated(1,.4)[0].last_status,'running')

    def test_polling_is_bounded_when_the_server_ignores_wait_ms(self):
        error,waits=self.expire_simulated(3,.001,honor_wait=False)
        self.assertEqual(error.last_status,'running'); self.assertLessEqual(len(waits),30)

    def test_silent_server_uses_one_poll_until_the_deadline(self):
        for timeout in (1,3):
            error,waits=self.expire_simulated(timeout,3600)
            self.assertIsNone(error.last_result); self.assertIsNone(error.last_status); self.assertIsNone(error.last_pending_actions)
            self.assertEqual(len(waits),1)

    def test_short_wait_over_http_reports_the_last_state(self):
        answer=dict(self.RUNNING,pending_actions=[self.ACTION])
        def check(timeout):
            polls=[]
            def handle(h,_):
                polls.append(h.command); time.sleep(int(parse_qs(urlsplit(h.path).query)['wait_ms'][0])/1000+.05)
                try: h.reply(answer)
                except OSError: pass
            with server(handle) as url, Client(url,'test') as c:
                started=time.monotonic()
                try: outcome=Turn(c,'s','in_1').wait(timeout=timeout)
                except Exception as error: outcome=error
                return outcome,polls,time.monotonic()-started
        # Side by side, so the suite waits for the longest one only.
        with ThreadPoolExecutor() as pool: results=list(pool.map(check,(1,3)))
        for timeout,limit,(error,polls,elapsed) in zip((1,3),(3,4),results):
            with self.subTest(timeout=timeout):
                self.assertIsInstance(error,TimeoutError); self.assertEqual(error.last_status,'running')
                self.assertEqual(error.last_result.to_dict(),answer)
                self.assertGreaterEqual(elapsed,timeout-.01); self.assertLess(elapsed,timeout+.3)
                self.assertLessEqual(len(polls),limit); self.assertEqual(set(polls),{'GET'})

    def test_failures_before_the_deadline_are_not_rewritten(self):
        with socket.socket() as free:
            free.bind(('127.0.0.1',0)); url=f'http://127.0.0.1:{free.getsockname()[1]}'
            with Client(url,'test') as c, self.assertRaises(urllib3.exceptions.NewConnectionError): Turn(c,'s','in_1').wait(timeout=30)
        body={'type':'error','error':{'type':'api_error','code':'SERVICE_UNAVAILABLE','message':'retry later'}}
        with server(lambda h,_:h.reply(body,503)) as url, Client(url,'test') as c:
            with self.assertRaises(ApiException) as caught: Turn(c,'s','in_1').wait(timeout=30)
            self.assertEqual(caught.exception.status,503)

    def test_type_and_deadline_decide_which_transport_errors_are_the_local_timeout(self):
        errors=urllib3.exceptions
        read=errors.ReadTimeoutError(None,'/','read'); connect=errors.ConnectTimeoutError('connect')
        refused=errors.NewConnectionError(None,'refused')
        def wait(error,late):
            def invoke(*_,**__):
                if late: time.sleep(.03)
                raise error
            try: Turn(SimpleNamespace(invoke=invoke),'s','in_1').wait(timeout=.02 if late else 30)
            except Exception as raised: return raised
        for error in (read,connect,errors.ProxyError('proxy',connect)):
            self.assertIs(wait(error,late=False),error)
            self.assertIsInstance(wait(error,late=True),TimeoutError)
        for error in (refused,errors.ProxyError('proxy',refused),errors.ProtocolError('reset')):
            self.assertIs(wait(error,late=True),error)

class Operations(unittest.TestCase):
    def test_unknown_operation_is_explained_and_sends_nothing(self):
        class Hostile:
            __hash__=None
            def __repr__(self): raise RuntimeError('repr')
        requests=[]
        with server(lambda h,_:(requests.append(h.path),h.reply({}))) as url, Client(url,'test') as c:
            calls=(lambda x:c.invoke(x),lambda x:c.submit(x,{}),lambda x:list(c.pages(x)))
            for call in calls:
                for name in ('send_event','SendEvent','SEND_EVENT'):
                    with self.assertRaises(KeyError) as caught: call(name)
                    error=caught.exception
                    self.assertIn("'sendEvent'",str(error)); self.assertIn('Client.operations()',str(error))
                    self.assertFalse(str(error).startswith(('"',"'")))
                    self.assertIsInstance(error,sdk.UnknownOperation)
                    self.assertEqual((error.operation,error.suggestions,error.args),(name,('sendEvent',),(name,))); assert_copies(self,error)
                with self.assertRaises(KeyError) as caught: call('listSesions')
                self.assertEqual(caught.exception.suggestions[0],'listSessions'); self.assertLessEqual(len(caught.exception.suggestions),3)
                for name in ('frobnicate','','中文',None,3,[],Hostile()):
                    with self.assertRaises(KeyError) as caught: call(name)
                    self.assertEqual(caught.exception.suggestions,()); self.assertIs(caught.exception.operation,name)
                    self.assertNotIn('did you mean',str(caught.exception))
        self.assertEqual(requests,[])

    def test_listed_operations_dispatch(self):
        names=Client.operations()
        self.assertIsInstance(names,tuple); self.assertEqual(list(names),sorted(names)); self.assertIn('sendEvent',names)
        sent=[]
        def handle(h,raw): sent.append((h.command,json.loads(raw))); h.reply({'data':[]})
        body={'events':[{'type':'user.message','content':[{'type':'text','text':'hello'}]}]}
        with server(handle) as url, Client(url,'test') as c: c.submit('sendEvent',body,id='s')
        self.assertEqual(sent,[('POST',body)])

if __name__=='__main__': unittest.main()
