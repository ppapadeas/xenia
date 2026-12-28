// Σερβίρει το xenia.papadeas.gr από το KV και δέχεται νέες εκδόσεις μόνο από
// τη ροή publish.yml του κλάδου main, με υπογεγραμμένη ταυτότητα του GitHub.
const HOST = 'https://xenia.papadeas.gr';
const ISS = 'https://token.actions.githubusercontent.com';
const CLAIMS = {
  iss: ISS,
  aud: HOST,
  repository_id: '1512962678',
  repository_owner_id: '498592',
  ref: 'refs/heads/main',
  workflow_ref: 'ppapadeas/xenia/.github/workflows/publish.yml@refs/heads/main',
};
const TYPES = {
  html: 'text/html; charset=utf-8', json: 'application/json; charset=utf-8',
  css: 'text/css; charset=utf-8', js: 'text/javascript; charset=utf-8',
  txt: 'text/plain; charset=utf-8', xml: 'application/xml; charset=utf-8',
  svg: 'image/svg+xml', jpg: 'image/jpeg', jpeg: 'image/jpeg', png: 'image/png',
  csv: 'text/csv; charset=utf-8', kml: 'application/vnd.google-earth.kml+xml', geojson: 'application/geo+json',
  webp: 'image/webp', avif: 'image/avif', ico: 'image/x-icon', woff2: 'font/woff2',
};
const HEADERS = {
  'x-content-type-options': 'nosniff',
  'referrer-policy': 'strict-origin-when-cross-origin',
  'strict-transport-security': 'max-age=31536000',
};

const bytes = s => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0));
const parse = s => JSON.parse(new TextDecoder().decode(bytes(s)));
const text = (s, status) => new Response(s, { status, headers: { ...HEADERS, 'content-type': 'text/plain; charset=utf-8', 'cache-control': 'no-store' } });

export async function trusted(request, now = Date.now() / 1000) {
  try {
    const [h, p, s, extra] = (request.headers.get('authorization') || '').replace(/^Bearer /, '').split('.');
    if (!s || extra !== undefined) return false;
    const head = parse(h), claims = parse(p);
    if (head.alg !== 'RS256') return false;
    for (const [k, v] of Object.entries(CLAIMS)) if (claims[k] !== v) return false;
    if (!['push', 'workflow_dispatch'].includes(claims.event_name)) return false;
    if (!(claims.exp > now) || !(claims.nbf <= now + 60)) return false;
    const { keys } = await (await fetch(`${ISS}/.well-known/jwks`)).json();
    const jwk = keys.find(k => k.kid === head.kid && k.kty === 'RSA');
    if (!jwk) return false;
    const alg = { name: 'RSASSA-PKCS1-v1_5', hash: 'SHA-256' };
    const key = await crypto.subtle.importKey('jwk', { kty: 'RSA', n: jwk.n, e: jwk.e }, alg, false, ['verify']);
    return await crypto.subtle.verify(alg.name, key, bytes(s), new TextEncoder().encode(`${h}.${p}`));
  } catch { return false; }
}

async function publish(request, path, kv) {
  if (!await trusted(request)) return text('Δεν επιτρέπεται.', 403);
  if (path === 'manifest' && request.method === 'GET') return Response.json(await kv.get('manifest', 'json') || {});
  if (path === 'manifest' && request.method === 'PUT') {
    const m = await request.json();
    if (!m['index.html'] || !Object.values(m).every(h => /^[0-9a-f]{64}$/.test(h))) return text('Λάθος κατάλογος.', 400);
    await kv.put('manifest', JSON.stringify(m));
    return text('ok', 200);
  }
  const hash = path.match(/^file\/([0-9a-f]{64})$/)?.[1];
  if (hash && request.method === 'PUT') {
    const body = await request.arrayBuffer();
    const sum = [...new Uint8Array(await crypto.subtle.digest('SHA-256', body))].map(b => b.toString(16).padStart(2, '0')).join('');
    if (sum !== hash) return text('Λάθος αρχείο.', 400);
    await kv.put('file:' + hash, body);
    return text('ok', 200);
  }
  return text('Δεν βρέθηκε.', 404);
}

let manifest = {}, seen;

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    if (url.pathname.startsWith('/_publish/')) return publish(request, url.pathname.slice(10), env.SITE);
    if (request.method !== 'GET' && request.method !== 'HEAD') return text('Δεν επιτρέπεται.', 405);
    let path;
    try { path = decodeURIComponent(url.pathname).slice(1); } catch { return text('Δεν βρέθηκε.', 404); }
    if (!path || path.endsWith('/')) path += 'index.html';
    if (!(Date.now() - seen < 30000)) { manifest = await env.SITE.get('manifest', { type: 'json', cacheTtl: 60 }) || {}; seen = Date.now(); }
    const hash = Object.hasOwn(manifest, path) && manifest[path];
    if (!hash && Object.hasOwn(manifest, path + '/index.html')) return new Response(null, { status: 301, headers: { ...HEADERS, location: `${HOST}/${path}/${url.search}`, 'cache-control': 'public, max-age=3600' } });
    if (!hash) return text('Δεν βρέθηκε.', 404);
    const headers = {
      ...HEADERS, etag: `"${hash}"`, 'cache-control': `public, max-age=${path.startsWith('photos/') ? 86400 : 60}`,
      'content-type': TYPES[path.split('.').pop().toLowerCase()] || 'application/octet-stream',
    };
    if (/\.(csv|kml|geojson)$/.test(path)) headers['access-control-allow-origin'] = '*'; // τα διαβάζουν και άλλοι χάρτες
    if ((request.headers.get('if-none-match') || '').includes(hash)) return new Response(null, { status: 304, headers });
    const key = `${HOST}/_file/${hash}`;
    let body = (await caches.default.match(key))?.body;
    if (!body) {
      const file = await env.SITE.get('file:' + hash, { type: 'arrayBuffer', cacheTtl: 86400 });
      if (!file) return text('Δοκίμασε ξανά σε λίγο.', 503);
      ctx.waitUntil(caches.default.put(key, new Response(file, { headers: { 'cache-control': 'public, max-age=604800' } })));
      body = file;
    }
    return new Response(request.method === 'HEAD' ? null : body, { headers });
  },
};
