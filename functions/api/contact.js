import { readMessage } from '../../server/contact.mjs';
import { push, sameSite } from '../../server/notify.mjs';

const DAILY_LIMIT = 60;

export async function onRequestPost({ request, env, waitUntil }) {
  if (!sameSite(request)) return new Response('Not allowed', { status: 403 });
  if (Number(request.headers.get('content-length') || 0) > 40000) return new Response('Too long', { status: 413 });
  let form; try { form = await request.formData(); } catch { return new Response('Bad request', { status: 400 }); }
  const done = Response.redirect(new URL('/thanks/', request.url), 303);
  if (form.get('company-site')) return done; // only robots fill the hidden field
  const m = readMessage(k => form.get(k));
  if (!m) return new Response('Please fill in your name, email and message.', { status: 400 });

  const now = new Date().toISOString();
  const n = await env.DB.prepare('SELECT COUNT(*) AS n FROM messages WHERE at >= ?').bind(now.slice(0, 10)).first('n');
  if (n >= DAILY_LIMIT) return new Response('Too many messages today', { status: 429 });
  await env.DB.prepare('INSERT INTO messages (at, data) VALUES (?, ?)').bind(now, JSON.stringify(m)).run();
  waitUntil(push(env.NTFY_TOPIC, 'New message from your website', `About: ${m.reason}. Read it at ${new URL('/insights', request.url)}`, true));
  return done;
}
