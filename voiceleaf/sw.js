// 문서 탐색 응답에만 스레드 격리 헤더를 추가합니다.
self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", ev => ev.waitUntil(self.clients.claim()));
self.addEventListener("fetch", ev => {
  const r = ev.request;
  if (r.mode !== "navigate" || new URL(r.url).origin !== self.location.origin) return;
  ev.respondWith(fetch(r).then(res => {
    if (res.status === 0) return res;  // opaque: as it is
    const h = new Headers(res.headers);
    h.set("Cross-Origin-Opener-Policy", "same-origin");
    h.set("Cross-Origin-Embedder-Policy", "require-corp");
    h.set("Cross-Origin-Resource-Policy", "cross-origin");
    return new Response(res.body, { status: res.status, statusText: res.statusText, headers: h });
  }));
});
