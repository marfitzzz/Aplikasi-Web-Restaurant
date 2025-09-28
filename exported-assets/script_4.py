# Create service worker for PWA functionality
sw_js = '''// Restaurant POS Service Worker
const CACHE_NAME = 'restaurant-pos-v1.0.0';
const STATIC_CACHE = 'static-cache-v1';
const DYNAMIC_CACHE = 'dynamic-cache-v1';
const DATA_CACHE = 'data-cache-v1';

// Files to cache for offline functionality
const STATIC_FILES = [
    '/',
    '/index.html',
    '/css/styles.css',
    '/js/app.js',
    '/js/pos.js',
    '/js/kitchen.js',
    '/js/inventory.js',
    '/js/reports.js',
    '/js/offline.js',
    '/manifest.json',
    '/icons/icon-192.png',
    '/icons/icon-512.png',
    'https://cdn.jsdelivr.net/npm/tailwindcss@2.2.19/dist/tailwind.min.css',
    'https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css',
    'https://cdn.jsdelivr.net/npm/chart.js'
];

// API endpoints to cache
const API_ENDPOINTS = [
    '/api/menu',
    '/api/tables',
    '/api/inventory',
    '/api/customers',
    '/api/orders'
];

// Install Service Worker
self.addEventListener('install', event => {
    console.log('Service Worker installing...');
    
    event.waitUntil(
        Promise.all([
            caches.open(STATIC_CACHE).then(cache => {
                console.log('Caching static files...');
                return cache.addAll(STATIC_FILES);
            }),
            caches.open(DATA_CACHE).then(cache => {
                console.log('Pre-caching API endpoints...');
                // Pre-cache some API endpoints if available
                return Promise.all(
                    API_ENDPOINTS.map(endpoint => {
                        return fetch(endpoint)
                            .then(response => {
                                if (response.ok) {
                                    return cache.put(endpoint, response);
                                }
                            })
                            .catch(err => {
                                console.log(`Failed to cache ${endpoint}:`, err);
                            });
                    })
                );
            })
        ]).then(() => {
            console.log('Service Worker installation complete');
            return self.skipWaiting();
        })
    );
});

// Activate Service Worker
self.addEventListener('activate', event => {
    console.log('Service Worker activating...');
    
    event.waitUntil(
        caches.keys().then(cacheNames => {
            return Promise.all(
                cacheNames.map(cacheName => {
                    // Delete old caches
                    if (cacheName !== STATIC_CACHE && 
                        cacheName !== DYNAMIC_CACHE && 
                        cacheName !== DATA_CACHE) {
                        console.log('Deleting old cache:', cacheName);
                        return caches.delete(cacheName);
                    }
                })
            );
        }).then(() => {
            console.log('Service Worker activated');
            return self.clients.claim();
        })
    );
});

// Fetch Event Handler
self.addEventListener('fetch', event => {
    const { request } = event;
    const url = new URL(request.url);

    // Skip non-GET requests
    if (request.method !== 'GET') {
        return;
    }

    // Handle different types of requests
    if (url.pathname.startsWith('/api/')) {
        // API requests - Network First with Cache Fallback
        event.respondWith(handleApiRequest(request));
    } else if (STATIC_FILES.some(file => url.pathname.endsWith(file) || url.href.includes(file))) {
        // Static files - Cache First
        event.respondWith(handleStaticRequest(request));
    } else {
        // Other requests - Network First with Cache Fallback
        event.respondWith(handleDynamicRequest(request));
    }
});

// Handle API requests with network-first strategy
async function handleApiRequest(request) {
    const cache = await caches.open(DATA_CACHE);
    
    try {
        // Try network first
        const response = await fetch(request);
        
        if (response.ok) {
            // Cache successful responses
            cache.put(request, response.clone());
            return response;
        } else {
            // If network fails, try cache
            const cachedResponse = await cache.match(request);
            return cachedResponse || new Response(JSON.stringify({
                error: 'No network connection and no cached data',
                offline: true
            }), {
                headers: { 'Content-Type': 'application/json' },
                status: 503
            });
        }
    } catch (error) {
        // Network failed, try cache
        const cachedResponse = await cache.match(request);
        
        if (cachedResponse) {
            return cachedResponse;
        }
        
        // Return offline response
        return new Response(JSON.stringify({
            error: 'Network error and no cached data available',
            offline: true,
            timestamp: Date.now()
        }), {
            headers: { 'Content-Type': 'application/json' },
            status: 503
        });
    }
}

// Handle static files with cache-first strategy
async function handleStaticRequest(request) {
    const cache = await caches.open(STATIC_CACHE);
    const cachedResponse = await cache.match(request);
    
    if (cachedResponse) {
        return cachedResponse;
    }
    
    try {
        const response = await fetch(request);
        if (response.ok) {
            cache.put(request, response.clone());
        }
        return response;
    } catch (error) {
        console.log('Failed to fetch static resource:', request.url);
        return new Response('Resource not available offline', { status: 503 });
    }
}

// Handle dynamic requests with network-first strategy
async function handleDynamicRequest(request) {
    const cache = await caches.open(DYNAMIC_CACHE);
    
    try {
        const response = await fetch(request);
        
        if (response.ok) {
            cache.put(request, response.clone());
        }
        
        return response;
    } catch (error) {
        const cachedResponse = await cache.match(request);
        return cachedResponse || new Response('Content not available offline', { status: 503 });
    }
}

// Background Sync for offline orders
self.addEventListener('sync', event => {
    console.log('Background sync triggered:', event.tag);
    
    if (event.tag === 'sync-orders') {
        event.waitUntil(syncOfflineOrders());
    }
    
    if (event.tag === 'sync-inventory') {
        event.waitUntil(syncInventoryUpdates());
    }
});

// Sync offline orders when back online
async function syncOfflineOrders() {
    console.log('Syncing offline orders...');
    
    try {
        // Get offline orders from IndexedDB
        const db = await openDB();
        const transaction = db.transaction(['offlineOrders'], 'readonly');
        const store = transaction.objectStore('offlineOrders');
        const orders = await getAllFromStore(store);
        
        // Send each order to server
        for (const order of orders) {
            try {
                const response = await fetch('/api/orders', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify(order.data)
                });
                
                if (response.ok) {
                    // Remove successfully synced order
                    const deleteTransaction = db.transaction(['offlineOrders'], 'readwrite');
                    const deleteStore = deleteTransaction.objectStore('offlineOrders');
                    await deleteStore.delete(order.id);
                    console.log('Order synced and removed:', order.id);
                }
            } catch (error) {
                console.error('Failed to sync order:', order.id, error);
            }
        }
        
        // Notify main thread about sync completion
        const clients = await self.clients.matchAll();
        clients.forEach(client => {
            client.postMessage({
                type: 'orders-synced',
                count: orders.length
            });
        });
        
    } catch (error) {
        console.error('Error syncing offline orders:', error);
    }
}

// Sync inventory updates
async function syncInventoryUpdates() {
    console.log('Syncing inventory updates...');
    
    try {
        const db = await openDB();
        const transaction = db.transaction(['inventoryUpdates'], 'readonly');
        const store = transaction.objectStore('inventoryUpdates');
        const updates = await getAllFromStore(store);
        
        for (const update of updates) {
            try {
                const response = await fetch('/api/inventory/update', {
                    method: 'PUT',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify(update.data)
                });
                
                if (response.ok) {
                    const deleteTransaction = db.transaction(['inventoryUpdates'], 'readwrite');
                    const deleteStore = deleteTransaction.objectStore('inventoryUpdates');
                    await deleteStore.delete(update.id);
                }
            } catch (error) {
                console.error('Failed to sync inventory update:', update.id, error);
            }
        }
    } catch (error) {
        console.error('Error syncing inventory updates:', error);
    }
}

// Push notifications for new orders (Kitchen Display)
self.addEventListener('push', event => {
    console.log('Push notification received');
    
    let data = {};
    if (event.data) {
        data = event.data.json();
    }
    
    const options = {
        body: data.body || 'New order received',
        icon: '/icons/icon-192.png',
        badge: '/icons/icon-192.png',
        tag: 'order-notification',
        requireInteraction: true,
        actions: [
            {
                action: 'view',
                title: 'View Order'
            },
            {
                action: 'dismiss',
                title: 'Dismiss'
            }
        ]
    };
    
    event.waitUntil(
        self.registration.showNotification(data.title || 'Restaurant POS', options)
    );
});

// Handle notification clicks
self.addEventListener('notificationclick', event => {
    event.notification.close();
    
    if (event.action === 'view') {
        // Open the kitchen tab
        event.waitUntil(
            clients.openWindow('/?tab=kitchen')
        );
    }
});

// Message handler for communication with main thread
self.addEventListener('message', event => {
    console.log('Service Worker received message:', event.data);
    
    if (event.data && event.data.type === 'SKIP_WAITING') {
        self.skipWaiting();
    }
    
    if (event.data && event.data.type === 'CACHE_UPDATE') {
        // Force cache update
        event.waitUntil(updateCaches());
    }
});

// Utility functions for IndexedDB operations
function openDB() {
    return new Promise((resolve, reject) => {
        const request = indexedDB.open('RestaurantPOSDB', 1);
        
        request.onerror = () => reject(request.error);
        request.onsuccess = () => resolve(request.result);
        
        request.onupgradeneeded = () => {
            const db = request.result;
            
            // Create object stores
            if (!db.objectStoreNames.contains('offlineOrders')) {
                const orderStore = db.createObjectStore('offlineOrders', { keyPath: 'id', autoIncrement: true });
                orderStore.createIndex('timestamp', 'timestamp', { unique: false });
            }
            
            if (!db.objectStoreNames.contains('inventoryUpdates')) {
                const inventoryStore = db.createObjectStore('inventoryUpdates', { keyPath: 'id', autoIncrement: true });
                inventoryStore.createIndex('timestamp', 'timestamp', { unique: false });
            }
        };
    });
}

function getAllFromStore(store) {
    return new Promise((resolve, reject) => {
        const request = store.getAll();
        request.onerror = () => reject(request.error);
        request.onsuccess = () => resolve(request.result);
    });
}

// Update caches manually
async function updateCaches() {
    console.log('Updating caches...');
    
    const cacheNames = await caches.keys();
    await Promise.all(cacheNames.map(name => caches.delete(name)));
    
    const cache = await caches.open(STATIC_CACHE);
    await cache.addAll(STATIC_FILES);
    
    console.log('Caches updated');
}

console.log('Service Worker script loaded');'''

with open('restaurant-pos-app/sw.js', 'w', encoding='utf-8') as f:
    f.write(sw_js)

print("Created service worker with offline capabilities and background sync")