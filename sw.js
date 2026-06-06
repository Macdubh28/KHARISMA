/* KHARISMA — Service Worker v1 · Ghost Ecosystem */
const CACHE = 'kharisma-v1';
const SHELL = [
  './',
  './index.html',
  './css/kharisma.css',
  './manifest.json',
  './pages/presence.html',
  './pages/puissance.html',
  './pages/chaleur.html',
  './pages/voix.html',
  './pages/congruence.html',
  './pages/ethique.html',
  './pages/pratique.html',
  './icons/icon-192.png',
  './icons/icon-512.png'
];

self.addEventListener('install', (e) => {
  e.waitUntil(
    caches.open(CACHE).then((c) => c.addAll(SHELL)).then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (e) => {
  e.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k)))
    ).then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (e) => {
  if (e.request.method !== 'GET') return;
  e.respondWith(
    caches.match(e.request).then((hit) =>
      hit || fetch(e.request).then((res) => {
        const copy = res.clone();
        caches.open(CACHE).then((c) => c.put(e.request, copy)).catch(() => {});
        return res;
      }).catch(() => caches.match('./index.html'))
    )
  );
});
