// PromptUp - Service Worker (cache per uso offline)
const CACHE_NAME = 'promptup-v2';
const ASSETS = [
    '/',
    '/index.html',
    '/manifest.json',
    '/assets/icon-48x48.png',
    '/assets/icon-64x64.png',
    '/assets/icon-128x128.png',
    '/assets/icon-256x256.png',
    '/assets/icon-512x512.png'
];

// Installazione: precache delle risorse principali
self.addEventListener('install', event => {
    event.waitUntil(
        caches.open(CACHE_NAME).then(cache => cache.addAll(ASSETS))
    );
    self.skipWaiting();
});

// Attivazione: pulizia delle vecchie cache
self.addEventListener('activate', event => {
    event.waitUntil(
        caches.keys().then(keys =>
            Promise.all(
                keys.filter(key => key !== CACHE_NAME).map(key => caches.delete(key))
            )
        )
    );
    self.clients.claim();
});

// Fetch: prima la cache, poi la rete (e salva la risposta per il futuro)
self.addEventListener('fetch', event => {
    if (event.request.method !== 'GET') return;
    event.respondWith(
        caches.match(event.request).then(cached => {
            if (cached) return cached;
            return fetch(event.request).then(response => {
                // Cache solo risposte valide dello stesso sito
                if (response && response.status === 200 && response.type === 'basic') {
                    const clone = response.clone();
                    caches.open(CACHE_NAME).then(cache => cache.put(event.request, clone));
                }
                return response;
            }).catch(() => caches.match('/index.html'));
        })
    );
});