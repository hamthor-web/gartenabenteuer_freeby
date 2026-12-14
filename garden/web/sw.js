// Keep a fallback only for resources requested by this game.
const cacheName='garten-hauptspiel-v1';
self.addEventListener('install',event=>event.waitUntil(self.skipWaiting()));
self.addEventListener('activate',event=>event.waitUntil(self.clients.claim()));
self.addEventListener('fetch',event=>{
 const r=event.request,u=new URL(r.url);
 if(r.method!=='GET'||u.origin!==location.origin||r.headers.has('range'))return;
 const root=new URL('./',location.href);
 if(u.href.startsWith(new URL('ruecknavigation/',root).href))return;
 if(!u.href.startsWith(root.href)&&!['../prototypen/2026-12-12-spielende/','../garden/fonts/'].some(p=>u.href.startsWith(new URL(p,root).href)))return;
 const key=u.pathname===root.pathname?root.href:r;
 const result=fetch(r,{cache:'no-cache'}).then(response=>{
   if(response.ok){
     const copy=response.clone();
     return {response,write:caches.open(cacheName).then(c=>c.put(key,copy)).catch(()=>{})}
   }
   return {response}
 }).catch(async()=>({response:await caches.match(key,{cacheName})||Response.error()}));
 event.waitUntil(result.then(x=>x.write));
 event.respondWith(result.then(x=>x.response))
});
