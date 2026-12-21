import os,re,sys,subprocess,json,time,threading,random,csv
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
html=b"""<!doctype html><body><main></main><script>
const [mode,shape,size,count]=location.pathname.substring(1).split('/');
const root=document.querySelector('main');
const n=Number(size), reps=Number(count);
root.innerHTML='<ul>'+Array.from({length:n},(_,i)=>'<li'+(shape==='bare'?'':' data-i="'+i+'"')+'>'+(shape==='empty'?'':'demo')+'</li>').join('')+'</ul>';
const box=root.firstChild;
box.id='target';box.classList.add('ready');
if(mode==='dup'){const other=document.createElement('div');other.id='target';other.className='ready';box.append(other);}
const q={dup:'#target.ready',cls:'.absent',tag:'aside',attr:'[title]',all:'li',id:'#target.ready',miss:'#absent'}[mode];
function go(num){let total=0;for(let i=0;i<num;i++)total+=root.querySelectorAll(q).length;return total;}
go(50);
const start=performance.now();const total=go(reps);const us=(performance.now()-start)*1000/reps;
if(total!==reps*(mode==='dup'?2:mode==='all'?n:mode==='id'?1:0))throw Error('wrong');
document.body.innerHTML='<pre id="result">'+us+'</pre>';
</script>"""
class H(BaseHTTPRequestHandler):
 def do_GET(self):
  self.send_response(200);self.send_header('Content-type','text/html');self.end_headers();self.wfile.write(html)
 def log_message(self,*a):pass
server=ThreadingHTTPServer(('127.0.0.1',0),H)
threading.Thread(target=server.serve_forever,daemon=True).start()
def run(b,m,shape,n,count,sample=False):
 url=f'http://127.0.0.1:{server.server_port}/{m}/{shape}/{n}/{count}'
 cmd=[f'../{b}/zig-out/bin/lightpanda','fetch','--dump','html','--wait-selector','#result','--watchdog-ms','30000','--wait-ms','30000',url]
 p=subprocess.Popen(cmd,stdout=subprocess.PIPE,stderr=subprocess.PIPE,env={**os.environ,'LIGHTPANDA_DISABLE_TELEMETRY':'true'})
 if sample:
  time.sleep(.42)
  subprocess.run(['sample',str(p.pid),'3','1','-file',b+'-'+m+'.sample'],check=True)
 out,err=p.communicate(timeout=40)
 assert not p.returncode and b'id="result"' in out,(out[-200:],err[-300:])
 return float(re.search(b'id="result">([^<]+)',out)[1])
if __name__=='__main__':
 for m in ['dup','cls']:
  for b in ['unique','karl5310']:
   print(b,m,run(b,m,'normal',8000,100000,True),flush=True)
