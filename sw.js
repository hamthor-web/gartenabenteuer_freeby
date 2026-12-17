const nameOfCache='garten-hauptspiel-2537c7760e195d70';
const files=["garten.html", "icon-192.png", "icon-512.png", "index.html", "install.js", "manifest.webmanifest", "medien/00.webp", "medien/01-d888f3026167.webp", "medien/02.webp", "medien/03.webp", "medien/04.webp", "medien/05.webp", "medien/06.webp", "medien/07.webp", "medien/08.webp", "medien/09.webp", "medien/10.webp", "medien/11.webp", "medien/12.mp4", "medien/13.webm", "medien/14.webp", "medien/15.webp", "medien/16-dd32154ea823.webp", "medien/17.webp", "medien/18.png", "medien/19.png", "medien/20.png", "medien/21.png", "medien/22.png", "medien/23.png", "medien/24.png", "medien/25.png", "medien/26.png", "medien/27.png", "medien/28.png", "medien/Andika-Bold.ttf", "medien/Andika-Regular.ttf", "medien/Buecherwand.mp4", "medien/Buecherwand.webp", "medien/KoshiIntro.m4a", "medien/jemand-echo-frage-f36f7502c018.mp3"];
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
