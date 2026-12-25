// v1872 — ouvrir le Morpher sans réseau. Copié par outils/publier.py à côté de index.html (racine = stable, essai/ = essai) ; chacun a sa réserve.
// Règle : avec du réseau, c'est TOUJOURS la version en ligne qui s'ouvre. La copie du téléphone ne sert que sans réseau, ou s'il met plus de 8 s.
const BASE = self.registration.scope, PAGE = "gmm-page:" + BASE, SONS = "gmm-sons:" + BASE, ATTENTE = 8000;
const LIB = "https://cdnjs.cloudflare.com/ajax/libs/jspdf/";
self.addEventListener("install", e => { self.skipWaiting(); e.waitUntil(caches.open(PAGE).then(c => Promise.all(["", "manifest.webmanifest", "icon-192.png"].map(u => garder(c, BASE + u).catch(() => {}))))); });
self.addEventListener("activate", e => e.waitUntil(self.clients.claim()));
async function garder(c, url) { const r = await fetch(url, { cache: "no-cache" }); if (!r.ok) throw new Error(r.status); const corps = await r.blob(); await c.put(url, new Response(corps, { headers: r.headers })); return new Response(corps, { headers: r.headers }); }   // le corps entier d'abord : une page coupée en route n'est ni montrée ni gardée
async function page() { const c = await caches.open(PAGE), net = garder(c, BASE), la = await c.match(BASE); if (!la) return net; net.catch(() => {}); return Promise.race([net.catch(() => la), new Promise(r => setTimeout(() => r(la), ATTENTE))]); }
async function son(req) { const c = await caches.open(SONS), la = await c.match(req.url); if (la) return la; const r = await fetch(req); if (r.ok) c.put(req.url, r.clone()).catch(() => {}); return r; }
async function autre(req) { const c = await caches.open(PAGE); try { return await garder(c, req.url); } catch (x) { const la = await c.match(req.url); if (la) return la; throw x; } }
self.addEventListener("fetch", e => {
  const q = e.request, u = new URL(q.url); if (q.method !== "GET" || q.headers.has("range")) return;
  if (q.url.startsWith(LIB)) { e.respondWith(son(q)); return; }
  if (!q.url.startsWith(BASE)) return; const p = u.origin + u.pathname, reste = p.slice(BASE.length);
  if (reste === "" || reste === "index.html") { if (q.mode === "navigate") { const r = page(); e.respondWith(r); } return; }
  if (/^sons\/[A-Z_]+\.js$/.test(reste)) e.respondWith(son(q));
  else if (reste === "manifest.webmanifest" || /^icon-\d+\.png$/.test(reste)) e.respondWith(autre(q));
});   // le reste (complet.html, l'autre version, tout ce qui n'est pas à nous) passe sans qu'on y touche
