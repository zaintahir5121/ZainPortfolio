import { createHash, timingSafeEqual } from 'node:crypto';
import { getStore } from '@netlify/blobs';
import { page, login } from '../lib/insights.mjs';

const hash = s => createHash('sha256').update(s).digest();
const HEAD = { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store', 'x-robots-tag': 'noindex', 'content-security-policy': "default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; form-action 'self'; frame-ancestors 'none'; base-uri 'none'" };

export default async req => {
  const key = Netlify.env.get('INSIGHTS_KEY');
  if (!key || key.length < 16) return new Response('Set INSIGHTS_KEY first', { status: 503 });
  if (req.method !== 'POST') return new Response(login(false), { headers: HEAD });
  const given = String((await req.formData()).get('key') || '');
  if (!timingSafeEqual(hash(given), hash(key))) return new Response(login(true), { status: 401, headers: HEAD });

  const store = getStore({ name: 'visits', consistency: 'strong' });
  const { blobs } = await store.list();
  const keys = blobs.map(b => b.key).sort().reverse().slice(0, 400);
  const all = [];
  for (let i = 0; i < keys.length; i += 40) all.push(...await Promise.all(keys.slice(i, i + 40).map(k => store.get(k, { type: 'json' }))));
  return new Response(page(all.filter(Boolean).sort((a, b) => b.last.localeCompare(a.last)), new Date()), { headers: HEAD });
};

export const config = { path: '/insights', rateLimit: { windowLimit: 10, windowSize: 60, aggregateBy: ['ip', 'domain'] } };
