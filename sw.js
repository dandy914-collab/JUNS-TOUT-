/* 준스투어 JUN'S TOUR — 공식 홈페이지 서비스 워커
 * 앱 셸(홈 화면)만 캐시하고, 일정표 하위 페이지는 항상 네트워크를 먼저 읽어
 * 최신 내용을 보여 줍니다. 오프라인일 때만 캐시로 대체합니다.
 * 내용을 바꿀 때는 VERSION만 올리면 이전 캐시가 자동 삭제됩니다.
 */
const VERSION = 'v2';
const SHELL_CACHE = 'junstour-shell-' + VERSION;
const RUNTIME_CACHE = 'junstour-runtime-' + VERSION;

const SHELL = [
  './',
  './index.html',
  './manifest.webmanifest',
  './assets/icon-192.png',
  './assets/icon-512.png',
  './assets/apple-touch-icon.png',
  './assets/favicon-32.png',
  './assets/og-junstour.jpg',
  './assets/logo_navy.png',
  './assets/logo_white.png',
  './assets/logo_gold.png',
  './assets/img/hero.jpg',
  './assets/img/trip-laos.jpg',
  './assets/img/trip-sydney.jpg',
  './assets/img/trip-sapa.jpg',
  './assets/img/trip-taihangshan.jpg'
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(SHELL_CACHE)
      .then((cache) => cache.addAll(SHELL))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(
        keys
          .filter((key) => key.startsWith('junstour-') && key !== SHELL_CACHE && key !== RUNTIME_CACHE)
          .map((key) => caches.delete(key))
      ))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (event) => {
  const request = event.request;
  if (request.method !== 'GET') return;

  let url;
  try { url = new URL(request.url); } catch (e) { return; }
  if (url.origin !== self.location.origin) return; // 외부 폰트·CDN은 건드리지 않음

  // 1) 페이지(HTML) 이동: 네트워크 우선 → 성공하면 복사본 갱신 → 실패(오프라인) 시 캐시
  const accept = request.headers.get('accept') || '';
  if (request.mode === 'navigate' || accept.includes('text/html')) {
    event.respondWith(
      fetch(request)
        .then((response) => {
          if (response && response.ok) {
            const copy = response.clone();
            caches.open(RUNTIME_CACHE).then((cache) => cache.put(request, copy)).catch(() => {});
          }
          return response;
        })
        .catch(async () => {
          const cached = await caches.match(request);
          if (cached) return cached;
          const shell = await caches.match('./index.html');
          if (shell) return shell;
          return new Response('오프라인 상태입니다. 인터넷에 연결된 뒤 다시 열어 주세요.', {
            status: 503,
            headers: { 'Content-Type': 'text/plain; charset=utf-8' }
          });
        })
    );
    return;
  }

  // 2) 이미지·아이콘·매니페스트 등 정적 파일: 캐시 우선 → 없으면 네트워크 후 캐시에 저장
  event.respondWith(
    caches.match(request).then((cached) => {
      if (cached) return cached;
      return fetch(request).then((response) => {
        if (response && response.status === 200 && response.type === 'basic') {
          const copy = response.clone();
          caches.open(RUNTIME_CACHE).then((cache) => cache.put(request, copy)).catch(() => {});
        }
        return response;
      });
    })
  );
});
