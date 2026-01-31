const CACHE_NAME = 'roll-cache-v1';
const urlsToCache = [
  '/',
  '/static/images/iron-machine.png',
  '/manifest.json',
  '/static/js/serviceworker.js'
];

self.addEventListener('install', event => {
  event.waitUntil(
    caches.open(CACHE_NAME).then(cache => {
      return cache.addAll(urlsToCache);
    })
  );
  self.skipWaiting();
});

self.addEventListener('activate', event => {
  event.waitUntil(
    caches.keys().then(cacheNames => {
      return Promise.all(
        cacheNames.filter(name => name !== CACHE_NAME)
          .map(name => caches.delete(name))
      );
    })
  );
  self.clients.claim();
});

self.addEventListener('fetch', event => {
  event.respondWith(
    fetch(event.request).catch(() => caches.match(event.request))
  );
});



// const CACHE_NAME = 'roll-cache-v2';
// const urlsToCache = [
//   '/',
//   '/static/images/iron-machine.png',
//   '/manifest.json',
//   '/static/js/serviceworker.js'
// ];

// self.addEventListener('install', event => {
//   event.waitUntil(
//     caches.open(CACHE_NAME).then(cache => cache.addAll(urlsToCache))
//   );
//   self.skipWaiting();
// });

// self.addEventListener('activate', event => {
//   event.waitUntil(
//     caches.keys().then(cacheNames =>
//       Promise.all(
//         cacheNames.filter(name => name !== CACHE_NAME)
//                   .map(name => caches.delete(name))
//       )
//     )
//   );
//   self.clients.claim();
// });

// self.addEventListener('fetch', event => {
//   event.respondWith(
//     caches.open(CACHE_NAME).then(cache => {
//       return fetch(event.request)
//         .then(response => {
//           cache.put(event.request, response.clone());
//           return response;
//         })
//         .catch(() => cache.match(event.request));
//     })
//   );
// });


