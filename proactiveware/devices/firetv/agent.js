// Fire TV Toshiba sensor (Node, no python on Fire OS) — heartbeat + port watch
const net = require('net'), http = require('http'), os = require('os');
const HUB = process.env.NEXUS_HUB || 'http://192.168.1.228:8891';
const WATCH = [554,1935,8008,8060,32400,8096,7000,8554,3478,49152,5555,8022,8877];
let prev = new Set();
function post(path, obj){ try{ const u=new URL(HUB+path); const body=JSON.stringify(obj);
  const req=http.request({hostname:u.hostname,port:u.port,path:u.pathname,method:'POST',
    headers:{'Content-Type':'application/json','Content-Length':Buffer.byteLength(body)}},
    r=>r.resume()); req.on('error',()=>{}); req.end(body);}catch(e){} }
function probe(port){ return new Promise(res=>{ const s=net.connect(port,'127.0.0.1');
  s.setTimeout(800); s.on('connect',()=>{s.destroy();res(true);});
  s.on('error',()=>res(false)); s.on('timeout',()=>{s.destroy();res(false);}); }); }
async function tick(){ const open=new Set();
  for(const p of WATCH){ if(await probe(p)) open.add(p); }
  for(const p of open){ if(!prev.has(p)) post('/api/alert',{ts:new Date().toISOString(),
    device:'firetv-toshiba',kind:'port-open',detail:'port '+p}); }
  prev=open;
  post('/api/heartbeat',{device:'firetv-toshiba',ts:new Date().toISOString(),
    state:{listening:[...open],host:os.hostname()}}); }
console.log('firetv agent running, hub',HUB); tick(); setInterval(tick,15000);
