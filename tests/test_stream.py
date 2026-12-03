"""真实 loopback 服务验证首事件不等待 EOF。"""
import json
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from ucloud_managed_agents import ApiClient, Configuration
from ucloud_managed_agents.api.sessions_api import SessionsApi

EVENT={"id":"evt_1","type":"agent.message","processed_at":None,"input_event_id":"in_1","content":[{"type":"text","text":"你好"}]}
class Streaming(unittest.TestCase):
    def test_first_event_before_eof(self):
        release=threading.Event()
        class Handler(BaseHTTPRequestHandler):
            def log_message(self,*args):pass
            def do_GET(self):
                self.send_response(200);self.send_header('Content-Type','text/event-stream');self.end_headers()
                try:
                    self.wfile.write(('data: '+json.dumps(EVENT)+'\n\n').encode());self.wfile.flush();release.wait(2)
                except (BrokenPipeError,ConnectionResetError):pass
        server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
        thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
        try:
            with ApiClient(Configuration(host=f'http://127.0.0.1:{server.server_port}')) as api:
                stream=SessionsApi(api).stream_events(id='session',_request_timeout=(1,.3))
                self.assertEqual(next(stream).actual_instance.id,'evt_1')
                self.assertFalse(release.is_set());stream.close()
        finally:release.set();server.shutdown();server.server_close();thread.join()
if __name__=='__main__':unittest.main()
