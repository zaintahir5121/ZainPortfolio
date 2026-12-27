import { login, page } from '../server/insights.mjs';

const HEAD = { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store', 'x-robots-tag': 'noindex', 'referrer-policy': 'no-referrer', 'x-content-type-options': 'nosniff', 'content-security-policy': "default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; form-action 'self'; frame-ancestors 'none'; base-uri 'none'" };
const hash = async s => new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)));

export const onRequestGet = () => new Response(login(false), { headers: HEAD });

export async function onRequestPost({ request, env }) {
  if (!env.INSIGHTS_KEY || env.INSIGHTS_KEY.length < 16) return new Response('Set INSIGHTS_KEY first', { status: 503 });
  let given = ''; try { given = String((await request.formData()).get('key') || ''); } catch { /* empty */ }
  const a = await hash(given), b = await hash(env.INSIGHTS_KEY);
  let diff = 0; for (let i = 0; i < a.length; i++) diff |= a[i] ^ b[i];
  if (diff) return new Response(login(true), { status: 401, headers: HEAD });
  const [v, m] = await env.DB.batch([
    env.DB.prepare('SELECT data FROM visits ORDER BY last DESC LIMIT 1000'),
    env.DB.prepare('SELECT at, data FROM messages ORDER BY id DESC LIMIT 100'),
  ]);
  return new Response(page(v.results.map(r => JSON.parse(r.data)), new Date(), m.results.map(r => ({ at: r.at, ...JSON.parse(r.data) }))), { headers: HEAD });
}
