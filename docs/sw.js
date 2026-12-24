'use strict';
// Bump CACHE_VERSION on deploys that change cached assets.
const CACHE_VERSION = 'v47';
const CACHE_NAME = 'meal-planner-' + CACHE_VERSION;
const SHELL = [
  './',
  './index.html',
  './manifest.webmanifest',
  './icons/icon-192.png',
  './icons/icon-512.png',
  './icons/maskable-512.png',
];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE_NAME).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(k => k !== CACHE_NAME).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== location.origin) return;

  // Navigations: network-first so app updates land on next reload; cache fallback for offline.
  // The fallback is the app, so another page of this site must not take its place in the cache,
  // nor GitHub's error page: with the site down, the app opens from the cache as it does offline.
  if (req.mode === 'navigate') {
    const page = req.url.split(/[?#]/)[0], app = self.registration.scope;
    e.respondWith(
      fetch(req)
        .then(res => {
          if (page !== app && page !== app + 'index.html') return res;
          if (res.status >= 400) return caches.match('./index.html').then(kept => kept || res);
          if (res.ok) {
            const copy = res.clone();
            caches.open(CACHE_NAME).then(c => c.put('./index.html', copy));
          }
          return res;
        })
        .catch(() => caches.match('./index.html'))
    );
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
