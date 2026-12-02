"""Protocol fixtures for generated support files; no provider credentials or network fees."""
import hashlib
import io
import json
import tempfile
import threading
import unittest
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from types import SimpleNamespace
from urllib.parse import urlsplit, parse_qs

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
    worker=threading.Thread(target=http.serve_forever,daemon=True); worker.start()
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

if __name__=='__main__': unittest.main()
