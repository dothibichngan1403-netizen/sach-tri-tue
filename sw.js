/* Sách Trí Tuệ — Service Worker v2: Network-First cho data/books_library.json, Cache-First cho giao diện */
const CACHE = "sach-tri-tue-v2";
const ASSETS = [
  "./",
  "./index.html",
  "./books-data.js",
  "./manifest.json",
  "./icon-192.png",
  "./icon-512.png",
  "./apple-touch-icon.png",
  "./lib/pdf.min.js",
  "./lib/pdf.worker.min.js"
];

self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(ASSETS)).then(() => self.skipWaiting()));
});

self.addEventListener("activate", (e) => {
  e.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (e) => {
  if (e.request.method !== "GET") return;
  const url = new URL(e.request.url);

  // Tệp tủ sách dùng chung luôn ưu tiên tải mới nhất từ mạng (chống cache cũ)
  if (url.pathname.endsWith("/data/books_library.json")) {
    e.respondWith(
      fetch(e.request, { cache: "no-store" })
        .then((res) => {
          if (res && res.ok) {
            const copy = res.clone();
            caches.open(CACHE).then((c) => c.put("./data/books_library.json", copy));
          }
          return res;
        })
        .catch(() => caches.match("./data/books_library.json"))
    );
    return;
  }

  // Các tệp giao diện mở tức thì từ cache và tự cập nhật ngầm
  e.respondWith(
    caches.match(e.request, { ignoreSearch: true }).then((cached) => {
      const network = fetch(e.request)
        .then((res) => {
          if (res && res.ok && url.origin === self.location.origin) {
            const copy = res.clone();
            caches.open(CACHE).then((c) => c.put(e.request, copy));
          }
          return res;
        })
        .catch(() => cached || caches.match("./index.html"));
      return cached || network;
    })
  );
});
