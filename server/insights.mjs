import { wants } from './visit.mjs';
const esc = s => String(s).replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`);
const CSS = `*{box-sizing:border-box}body{margin:0;font:17px/1.5 system-ui,sans-serif;color:#0d1430;background:#fff}main{width:min(1000px,100% - 32px);margin:auto;padding:32px 0 80px}
h1{font-size:34px;line-height:1.1;margin:0 0 20px}h2{font-size:22px;margin:32px 0 8px}form{display:grid;gap:12px;max-width:340px}input,button{font:inherit;min-height:48px;padding:8px 14px;border-radius:6px;border:2px solid #8793bd}button{background:#1240e0;border-color:#1240e0;color:#fff;font-weight:700}
.sum{display:flex;flex-wrap:wrap;gap:8px 40px;margin:0 0 8px}.sum b{font-size:30px;display:block;line-height:1.1}
.top{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:8px 40px}.top ol{margin:0;padding:0;list-style:none}.top li{display:flex;justify-content:space-between;gap:12px;padding:6px 0;border-top:1px solid #cdd8f7}
details{border-top:1px solid #cdd8f7}summary{padding:14px 0;cursor:pointer}summary b{margin-right:8px}summary span{color:#4a5375}.hot{background:#ffd23f;border-radius:4px;padding:1px 8px;color:#0d1430!important;font-weight:600}details ol{margin:0 0 16px}.msg{white-space:pre-wrap;overflow-wrap:anywhere}`;
const shell = b => `<!DOCTYPE html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Website visitors</title><style>${CSS}</style><main>${b}</main></html>`;

export const login = bad => shell(`<h1>Website visitors</h1>${bad ? '<p>That key is not right.</p>' : ''}<form method="post"><label for="k">Your private key</label><input id="k" name="key" type="password" autocomplete="current-password" required><button>Show visitors</button></form>`);

const top = (rows, f) => { const m = new Map(); for (const r of rows) for (const k of [f(r)].flat()) if (k) m.set(k, (m.get(k) || 0) + 1); return [...m].sort((a, b) => b[1] - a[1]).slice(0, 6); };
const list = (t, rows) => `<section><h2>${t}</h2><ol>${rows.map(([k, n]) => `<li><span>${esc(k)}</span><b>${n}</b></li>`).join('') || '<li>Nothing yet</li>'}</ol></section>`;
const when = s => new Date(s).toLocaleString('en-GB', { timeZone: 'Asia/Kuala_Lumpur', day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' });
const NAMES = { cv: 'CV', call: 'Calendar', message: 'Message', whatsapp: 'WhatsApp', survey: 'Survey', hiring: 'Hiring' };

export function page(all, now, messages = []) {
  const mail = messages.map(m => `<details><summary><b>${esc(m.name)}</b><span>${when(m.at)}, about ${esc(m.reason)}</span></summary><p><a href="mailto:${esc(encodeURI(m.email))}">${esc(m.email)}</a></p><p class="msg">${esc(m.message)}</p><p>From ${esc(m.source)}, page ${esc(m.page)}</p></details>`).join('');
  const week = all.filter(v => now - new Date(v.last) < 7 * 864e5), hot = v => v.alerted.filter(a => a !== 'new');
  const rows = all.slice(0, 100).map(v => `<details><summary><b>${esc([v.city, v.country].filter(Boolean).join(', '))}</b><span>${when(v.last)}, from ${esc(v.source)}, ${v.phone ? 'phone' : 'computer'}</span> ${hot(v).map(a => `<span class="hot">${esc(NAMES[a] || a)}</span>`).join(' ')}</summary>${wants(v).length ? `<p><b>Survey:</b> ${esc(wants(v).join(', '))}</p>` : ''}<ol>${v.steps.map(s => `<li>${esc(s.what)}</li>`).join('')}</ol></details>`).join('');
  return shell(`<h1>Website visitors</h1><p class="sum"><span><b>${week.length}</b>visits in 7 days</span><span><b>${week.filter(v => hot(v).length).length}</b>showed interest</span><span><b>${week.filter(v => v.looking === 'hire').length}</b>are hiring</span></p>
<div class="top">${list('Where they are', top(week, v => v.country))}${list('Where they came from', top(week, v => v.source))}${list('Pages', top(week, v => [...new Set(v.steps.filter(s => s.what.startsWith('Opened ')).map(s => s.what.slice(7)))]))}</div>
<h2>Messages</h2>${mail || '<p>No messages yet.</p>'}
<h2>Latest visits</h2>${rows || '<p>No visits yet.</p>'}<p>Times are in Kuala Lumpur. Your own visits from this browser are no longer counted.</p>
<script>try{localStorage.setItem('zain-own-visit','1')}catch(e){}</script>`);
}
