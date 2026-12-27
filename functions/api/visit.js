import { alerts, alertText, clean, isBot, merge, place } from '../../server/visit.mjs';
import { push, sameSite } from '../../server/notify.mjs';

const DAILY_LIMIT = 3000; // a flood cannot fill the database

export async function onRequestPost({ request, env, waitUntil }) {
  const ok = () => new Response(null, { status: 204 });
  if (isBot(request.headers.get('user-agent')) || !sameSite(request)) return ok();
  const body = await request.text();
  if (body.length > 4000) return ok();
  let raw; try { raw = JSON.parse(body); } catch { return ok(); }
  const v = clean(raw);
  if (!v) return ok();

  const now = new Date().toISOString(), day = now.slice(0, 10), id = `${day}/${v.sid}`;
  const old = await env.DB.prepare('SELECT data FROM visits WHERE id = ?').bind(id).first('data');
  if (!old) {
    const n = await env.DB.prepare('SELECT COUNT(*) AS n FROM visits WHERE day = ?').bind(day).first('n');
    if (n >= DAILY_LIMIT) return ok();
    /* the privacy page promises 90 days */
    waitUntil(env.DB.prepare('DELETE FROM visits WHERE day < ?').bind(new Date(Date.now() - 90 * 864e5).toISOString().slice(0, 10)).run());
  }
  const code = request.cf?.country || '';
  let name = code; try { name = new Intl.DisplayNames(['en'], { type: 'region' }).of(code); } catch { /* unknown code */ }
  const visit = merge(old && JSON.parse(old), v, place({ country: { code, name }, city: request.cf?.city }), now);
  const list = alerts(visit, v);
  visit.alerted.push(...list.map(a => a[0]));
  await env.DB.prepare('INSERT INTO visits (id, day, last, data) VALUES (?, ?, ?, ?) ON CONFLICT (id) DO UPDATE SET last = excluded.last, data = excluded.data').bind(id, day, now, JSON.stringify(visit)).run();
  if (list.length) {
    const big = list.some(a => a[0] !== 'new');
    waitUntil(push(env.NTFY_TOPIC, big ? 'Interested visitor on your website' : 'New visitor on your website', alertText(visit, list), big));
  }
  return ok();
}
