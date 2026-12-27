import { getStore } from '@netlify/blobs';
import { alerts, alertText, clean, isBot, merge, place } from '../lib/visit.mjs';

export default async (req, context) => {
  const ok = new Response(null, { status: 204 });
  if (req.method !== 'POST') return new Response('Not allowed', { status: 405 });
  if (isBot(req.headers.get('user-agent'))) return ok;
  const origin = req.headers.get('origin');
  if (!origin || new URL(origin).host !== new URL(req.url).host) return ok;
  const body = await req.text();
  if (body.length > 4000) return ok;
  let raw; try { raw = JSON.parse(body); } catch { return ok; }
  const v = clean(raw);
  if (!v) return ok;

  const store = getStore({ name: 'visits', consistency: 'strong' });
  const now = new Date().toISOString(), key = `${now.slice(0, 10)}/${v.sid}`;
  const visit = merge(await store.get(key, { type: 'json' }), v, place(context.geo), now);
  const list = alerts(visit, v);
  visit.alerted.push(...list.map(a => a[0]));
  await store.setJSON(key, visit);

  const topic = Netlify.env.get('NTFY_TOPIC');
  if (topic && list.length) {
    const big = list.some(a => a[0] !== 'new');
    context.waitUntil(fetch('https://ntfy.sh/' + encodeURIComponent(topic), {
      method: 'POST', body: alertText(visit, list),
      headers: { Title: big ? 'Interested visitor on your website' : 'New visitor on your website', Priority: big ? 'high' : 'default' },
      signal: AbortSignal.timeout(5000),
    }).catch(e => console.log('alert failed', e.message)));
  }
  return ok;
};

export const config = { path: '/api/visit', rateLimit: { windowLimit: 40, windowSize: 60, aggregateBy: ['ip', 'domain'] } };
