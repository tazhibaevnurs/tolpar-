// Tolpar service worker: приложение открывается без интернета.
const CACHE='tolpar-v1';
const FILES=["./", "index.html", "manifest.webmanifest", "icons/icon.svg", "icons/icon-192.png", "icons/icon-512.png", "flags/ae.svg", "flags/am.svg", "flags/ar.svg", "flags/au.svg", "flags/az.svg", "flags/bg.svg", "flags/br.svg", "flags/by.svg", "flags/ca.svg", "flags/ch.svg", "flags/cl.svg", "flags/cn.svg", "flags/cz.svg", "flags/de.svg", "flags/dk.svg", "flags/eg.svg", "flags/es.svg", "flags/eu.svg", "flags/fr.svg", "flags/gb.svg", "flags/ge.svg", "flags/hk.svg", "flags/hu.svg", "flags/id.svg", "flags/il.svg", "flags/in.svg", "flags/jp.svg", "flags/kg.svg", "flags/kr.svg", "flags/kw.svg", "flags/kz.svg", "flags/mn.svg", "flags/mx.svg", "flags/my.svg", "flags/no.svg", "flags/nz.svg", "flags/ph.svg", "flags/pk.svg", "flags/pl.svg", "flags/pt.svg", "flags/qa.svg", "flags/ro.svg", "flags/ru.svg", "flags/sa.svg", "flags/se.svg", "flags/sg.svg", "flags/th.svg", "flags/tj.svg", "flags/tm.svg", "flags/tr.svg", "flags/ua.svg", "flags/us.svg", "flags/uz.svg", "flags/vn.svg", "flags/za.svg"];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{
  const u=new URL(e.request.url);
  if(e.request.method!=='GET')return;
  // Курсы всегда из сети (в самом приложении есть запасной вариант без сети)
  if(u.hostname==='open.er-api.com')return;
  // Свои файлы и шрифты: сначала кэш, в фоне обновляем
  e.respondWith(caches.match(e.request).then(hit=>{
    const net=fetch(e.request).then(r=>{if(r.ok&&(u.origin===location.origin||u.hostname.endsWith('gstatic.com')||u.hostname.endsWith('googleapis.com'))){const cp=r.clone();caches.open(CACHE).then(c=>c.put(e.request,cp))}return r}).catch(()=>hit);
    return hit||net;
  }));
});
