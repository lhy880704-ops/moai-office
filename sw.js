/* 모아이 스튜디오 — PWA 서비스 워커
 *
 * 목적: Android Chrome 이 "앱 설치"를 제공할 수 있게 하는 최소 구성.
 * 원칙:
 *  - Firebase 실시간 DB(firebaseio.com, firebaseapp.com, googleapis.com 등) 요청은
 *    절대 가로채지 않는다 → 실시간 동기화에 영향 없음.
 *  - HTML 문서는 네트워크 우선(network-first). 온라인일 때는 항상 새 index.html 을
 *    받아오므로 배포 직후 갱신이 막히지 않고, 오프라인일 때만 마지막 사본을 보여준다.
 *  - 아이콘/manifest 같은 정적 자산만 캐시 우선으로 빠르게 응답한다.
 */
const CACHE = 'moai-studio-v1';
const CORE = ['./', './index.html', './manifest.json', './icon-192.png', './icon-512.png'];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches
      .open(CACHE)
      .then((cache) =>
        // 하나가 실패해도 설치 자체는 계속 진행되도록 개별 처리
        Promise.all(CORE.map((url) => cache.add(url).catch(() => null)))
      )
      .then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches
      .keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (event) => {
  const req = event.request;

  // GET 이외(쓰기/전송)는 손대지 않는다.
  if (req.method !== 'GET') return;

  let url;
  try {
    url = new URL(req.url);
  } catch (e) {
    return;
  }

  // 다른 출처(Firebase 실시간 DB·CDN·폰트 등)는 브라우저 기본 동작에 그대로 맡긴다.
  if (url.origin !== self.location.origin) return;

  // 범위(scope) 밖 경로도 그대로 통과.
  if (!url.pathname.startsWith('/moai-office/')) return;

  // 문서(HTML) 요청: 네트워크 우선, 실패 시에만 캐시된 마지막 사본.
  if (req.mode === 'navigate' || (req.headers.get('accept') || '').includes('text/html')) {
    event.respondWith(
      fetch(req, { cache: 'no-store' })
        .then((res) => {
          const copy = res.clone();
          caches.open(CACHE).then((cache) => cache.put('./index.html', copy)).catch(() => {});
          return res;
        })
        .catch(() => caches.match('./index.html').then((hit) => hit || caches.match('./')))
    );
    return;
  }

  // 정적 자산: 캐시 우선 + 백그라운드 갱신.
  event.respondWith(
    caches.match(req).then((hit) => {
      const net = fetch(req)
        .then((res) => {
          if (res && res.ok) {
            const copy = res.clone();
            caches.open(CACHE).then((cache) => cache.put(req, copy)).catch(() => {});
          }
          return res;
        })
        .catch(() => hit);
      return hit || net;
    })
  );
});
