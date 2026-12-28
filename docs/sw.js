'use strict';
// Bump CACHE_VERSION on deploys that change cached assets.
const CACHE_VERSION = 'v104';
const OURS = 'meal-planner-'; // the other apps on this web address keep their offline copies in the same list
const CACHE_NAME = OURS + CACHE_VERSION;
const WAIT_MS = 1500; // how long opening the app waits for the network before the kept one opens
const SHELL = [
  './',
  './index.html',
  './manifest.webmanifest',
  './icons/icon-192.png',
  './icons/icon-512.png',
  './icons/maskable-512.png',
];

// 'reload': past the browser's own cache, where GitHub's ten minutes (max-age=600) may still hold the page
// from before this update; it renews that copy too, which is what the next opening asks.
self.addEventListener('install', e => {
  const files = SHELL.map(u => new Request(u, { cache: 'reload' }));
  e.waitUntil(caches.open(CACHE_NAME).then(c => c.addAll(files)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(k => k.startsWith(OURS) && k !== CACHE_NAME).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== location.origin) return;

  // Navigations: network-first so app updates land on next reload; cache fallback for offline, and
  // for a network slower than WAIT_MS: what it still brings is kept, and opens the next time.
  // The fallback is the app, so another page of this site must not take its place in the cache,
  // nor GitHub's error page: with the site down, the app opens from the cache as it does offline.
  // The network has answered once the whole page is here: with a weak signal it can stall or break off halfway.
  if (req.mode === 'navigate') {
    const page = req.url.split(/[?#]/)[0], app = self.registration.scope;
    const isApp = page === app || page === app + 'index.html';
    const kept = () => caches.match('./index.html');
    const net = fetch(req)
      .then(async res => {
        if (!isApp) return res;
        if (res.status >= 400) return kept().then(k => k || res);
        if (res.ok) {
          const copy = res.clone();
          await res.clone().blob();
          e.waitUntil(caches.open(CACHE_NAME).then(c => c.put('./index.html', copy)).catch(() => {}));
        }
        return res;
      })
      .catch(kept);
    const slow = () => new Promise(done => setTimeout(done, WAIT_MS)).then(kept).then(k => k || net);
    e.waitUntil(net); // the page may be open already when the update arrives
    e.respondWith(isApp ? Promise.race([net, slow()]) : net);
    return;
  }

  // Everything else: stale-while-revalidate.
  e.respondWith(
    caches.match(req).then(cached => {
      const fresh = fetch(req).then(res => {
        if (res.ok) {
          const copy = res.clone(); // now: once the page reads it, it can no longer be copied
          caches.open(CACHE_NAME).then(c => c.put(req, copy));
        }
        return res;
      }).catch(() => cached);
      return cached || fresh;
    })
  );
});
