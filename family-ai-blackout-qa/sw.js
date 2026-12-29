/* family-qa service worker */
const CACHE='family-qa-v6';
const ASSETS=['./','./en/','./zh/','./ja/','./worksheet.html','./en/worksheet.html','./zh/worksheet.html','./ja/worksheet.html','./quick.html','./scenario.html','./en/scenario.html','./zh/scenario.html','./ja/scenario.html','./daily.html','./en/daily.html','./zh/daily.html','./ja/daily.html','./badges.html','./en/badges.html','./zh/badges.html','./ja/badges.html','./manifest.webmanifest','./icons/icon-192.png','./icons/icon-512.png'];
self.addEventListener('install',function(e){e.waitUntil(caches.open(CACHE).then(function(c){return c.addAll(ASSETS);}).then(function(){return self.skipWaiting();}));});
self.addEventListener('activate',function(e){e.waitUntil(caches.keys().then(function(ks){return Promise.all(ks.filter(function(k){return k!==CACHE;}).map(function(k){return caches.delete(k);}));}).then(function(){return self.clients.claim();}));});
self.addEventListener('fetch',function(e){
  var req=e.request;
  if(req.method!=='GET') return;
  var url=new URL(req.url);
  if(url.origin!==self.location.origin) return;
  if(url.pathname.indexOf('/admin/')>=0) return;
  if(req.mode==='navigate'){
    e.respondWith(fetch(req).then(function(r){var cp=r.clone();caches.open(CACHE).then(function(c){c.put(req,cp);});return r;}).catch(function(){return caches.match(req).then(function(m){return m||caches.match('./');});}));
    return;
  }
  e.respondWith(caches.match(req).then(function(m){return m||fetch(req).then(function(r){var cp=r.clone();caches.open(CACHE).then(function(c){c.put(req,cp);});return r;});}));
});
