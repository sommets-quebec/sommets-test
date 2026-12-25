// Service worker : le site et les sommets déjà ouverts restent disponibles sans réseau.
const V='test-sommets-app-v97',D='test-sommets-data-v1';
const CORE=['./','index.html',/*URGENCE*/'urgence.html',/*FIN URGENCE*/'manifest.json','icon-192.png','icon-512.png','firebase-config.js','data/tiles/manifest.json','data/trails.json','vendor/three/three.min.js','vendor/three/controls/OrbitControls.js','vendor/three/lines/LineSegmentsGeometry.js','vendor/three/lines/LineGeometry.js','vendor/three/lines/LineMaterial.js','vendor/three/lines/LineSegments2.js','vendor/three/lines/Line2.js'];
// fiches corrigées : seules les copies hors ligne plus vieilles que la correction sont effacées, les autres restent disponibles sans réseau
const OLD=[[Date.UTC(2026,11,22),/\/data\/(m|x|sat)\/(cygnes|acropole|massif|tremblant|gosford|sthilaire|grandfonds|hibou|dome|elie|grandmorne|shefford|valin|royal|roan|raoul|palissades|albert|andante|champlain|chauve|dominant|empeche|epaule|ernestlaforce|eternite|grosbras|jcartier|megantic|orford|richardson|stbruno|steanneperce|table|xalibu)(_r)?\.(json|jpg)$/],
  [Date.UTC(2026,11,24,12),/\/data\/(m|sat)\/diberville\.(json|jpg)$/],
 [Date.UTC(2026,11,25,6),/\/data\/(climb|m\/(septcotes|acropole|pinacle|montmorency)_r)\.json$/],
 [Date.UTC(2026,11,25,8),/\/data\/climb\.json$/],
 [Date.UTC(2026,11,25,6),/\/data\/m\/(algonquin|averypeak|belair|bellevue|bigelow|borestone|brome|cannon|capebreton|caprouge|carleton|cascade|champlain|chauve|corbeau|corbeaux|craig|crocker|cygnes|desrochers|deuxtetes|dial|dome|empeche|escarpement|flume|grandfather|grandfonds|grandpic|grosbras|haystack|hereford|hibou|kaaikop|killington|lafayette|liberty|lincoln|littlebigelow|loupgarou|marcy|massif|mitchell|monadnock|montblanc|montmorency|morissette|northkinsman|orford|owlshead|picours|redington|rougemont|roundtop|royal|saintpierre|sautauriski|shefford|skylight|sourire|southcrocker|southkinsman|stalban|stbruno|steanne|sthilaire|stjoseph|stsebastien|sugarloaf|sugarloafnb|sutton|tourbillon|tremblant|wright)_r\.json$/]];   // à repousser après l'heure de publication sur le vrai site
const perime=(r,h)=>OLD.some(([d,x])=>x.test(r.url)&&!(Date.parse(h&&h.headers.get('date'))>=d));
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(V).then(c=>c.addAll(CORE)).catch(()=>{}))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('test-')&&k!==V&&k!==D).map(k=>caches.delete(k)))).then(()=>caches.open(D)).then(c=>c.keys().then(q=>Promise.all(q.filter(r=>OLD.some(o=>o[1].test(r.url))).map(r=>c.match(r).then(h=>perime(r,h)&&c.delete(r)))))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);
/*URGENCE*/  if(u.origin===self.location.origin&&u.pathname.endsWith('/urgence.html')){ // page d'urgence : copie gardée tout de suite (réseau faible ou absent), mise à jour en arrière-plan
    e.respondWith(caches.open(V).then(async c=>{const hit=await c.match('urgence.html');const net=fetch(r).then(res=>{if(res.ok)return c.put('urgence.html',res.clone()).then(()=>res);return res});if(hit){e.waitUntil(net.catch(()=>{}));return hit}return net}));return}
/*FIN URGENCE*/  const cdn=/(^|\.)cdnjs\.cloudflare\.com$|(^|\.)cdn\.jsdelivr\.net$|^fonts\.(googleapis|gstatic)\.com$/.test(u.hostname);
  const data=u.origin===self.location.origin&&u.pathname.includes('/data/');
  if(data&&/\/data\/(trails|meta|traces)\.json$/.test(u.pathname)){ // index des sentiers : réseau d'abord, pour voir les nouveaux sommets
    e.respondWith(caches.open(D).then(c=>fetch(r).then(res=>{if(res.ok)c.put(r,res.clone());return res}).catch(()=>c.match(r))));return}
  if(cdn||data){ // réponse du cache tout de suite, mise à jour en arrière-plan
    e.respondWith(caches.open(D).then(async c=>{const hit=await c.match(r);const net=fetch(r).then(res=>{if(res.ok||res.type==='opaque')c.put(r,res.clone());return res}).catch(()=>hit);return hit||net}));return}
  if(u.origin!==self.location.origin)return; // Firebase et autres : jamais en cache
  e.respondWith(fetch(r).then(res=>{if(res.ok){const cl=res.clone();caches.open(V).then(c=>c.put(r,cl))}return res}).catch(()=>caches.match(r).then(h=>h||(r.mode==='navigate'&&new URL('./',self.registration.scope).pathname!==u.pathname&&!u.pathname.endsWith('/index.html')?Response.redirect(self.registration.scope):caches.match('index.html')))))});   // page jamais ouverte et pas de réseau : retour à la carte
