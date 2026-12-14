const nameOfCache='garten-hauptspiel-@@version@@';
const files=/*files*/;
const root=new URL('./',location.href);
self.addEventListener('install',event=>event.waitUntil((async()=>{
 const cache=await caches.open(nameOfCache);
 for(const file of files){
  const res=await fetch(file,{cache:'reload'});
  if(!res.ok || !(await res.clone().blob()).size)throw Error(file);
  await cache.put(file,res);
 }
 await self.skipWaiting();
})()));
self.addEventListener('activate',event=>event.waitUntil((async()=>{
 for(const old of await caches.keys()){
  if(old.startsWith('garten-hauptspiel-')&&old!==nameOfCache)await caches.delete(old);
 }
 await clients.claim();
})()));
self.addEventListener('fetch',event=>{
 const req=event.request,url=new URL(req.url);
 if(req.method!=='GET'||!url.href.startsWith(root.href))return;
 const file=url.pathname.slice(root.pathname.length)||'index.html';
 if(!files.includes(file))return;
 event.respondWith((async()=>{
  if(req.mode==='navigate'){
   try{
    const fresh=await fetch('garten.html',{cache:'no-store',signal:AbortSignal.timeout(3000)});
    if(fresh.ok && (await fresh.clone().blob()).size)return fresh;
   }catch{}
  }
  const res=await (await caches.open(nameOfCache)).match(file);
  if(!res)return fetch(req);
  const range=req.headers.get('range');
  if(!range)return res;
  const m=/^bytes=(\d+)-(\d*)$/.exec(range);
  if(!m)return fetch(req);
  const blob=await res.blob(),start=+m[1],end=Math.min(blob.size-1,m[2]?+m[2]:Infinity);
  if(start>end)return new Response(null,{status:416});
  return new Response(blob.slice(start,end+1),{status:206,headers:{
   'Content-Type':blob.type,'Accept-Ranges':'bytes','Content-Length':end-start+1,
   'Content-Range':`bytes ${start}-${end}/${blob.size}`
  }});
 })());
});
