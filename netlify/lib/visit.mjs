// Pure functions, so they can be tested without Netlify.
export const EUROPE = new Set('AT BE BG HR CY CZ DK EE FI FR DE GR HU IE IT LV LT LU MT NL PL PT RO SK SI ES SE IS LI NO GB CH'.split(' '));
const BOT = /bot|crawl|spider|slurp|preview|headless|lighthouse|pingdom|uptime|curl|wget|python|scrapy/i;
export const isBot = ua => !ua || BOT.test(ua);

const text = (v, max) => (typeof v === 'string' ? v : '').replace(/[^\p{L}\p{N} ._\-/:]/gu, '').slice(0, max);

/** Checks what the browser sent. Returns null if it is not a real visit record. */
export function clean(raw) {
  if (!raw || typeof raw !== 'object') return null;
  if (!/^[0-9a-f]{8}-[0-9a-f-]{27}$/.test(raw.sid || '')) return null;
  const page = text(raw.page, 80);
  if (!page.startsWith('/')) return null;
  return {
    sid: raw.sid, page, source: text(raw.source, 60) || 'direct', phone: raw.phone === true,
    looking: raw.looking === 'hire' ? 'hire' : 'work',
    seconds: Math.min(7200, Math.max(0, Math.round(Number(raw.seconds) || 0))),
    events: (Array.isArray(raw.events) ? raw.events : []).slice(0, 30).map(e => text(e, 50)).filter(Boolean),
  };
}

/** City is kept only outside Europe. */
export function place(geo) {
  const code = geo?.country?.code || '';
  return { country: geo?.country?.name || code || 'Unknown country', city: EUROPE.has(code) ? '' : text(geo?.city, 60) };
}

export function merge(old, v, where, now) {
  const steps = [...(old?.steps || [])];
  for (const e of v.events) steps.push({ at: now, what: e === 'page' ? 'Opened ' + v.page : e });
  return {
    first: old?.first || now, last: now, ...where, source: old?.source || v.source, phone: v.phone, looking: v.looking,
    seconds: v.seconds, alerted: old?.alerted || [], steps: steps.slice(-80),
  };
}

const WORDS = [
  [/^cv-/, 'cv', 'downloaded your CV'], [/^book-call|^survey-book-call/, 'call', 'opened your calendar to book a call'],
  [/^message-sent/, 'message', 'sent you a message'], [/^whatsapp|^message-whatsapp/, 'whatsapp', 'opened WhatsApp to write to you'],
  [/^survey-finished/, 'survey', 'finished the survey'], [/^for-hire|^employer-/, 'hiring', 'is hiring for a role'],
];

/** What is worth an alert, each thing once per visit. */
export function alerts(visit, v) {
  const out = [];
  if (!visit.alerted.includes('new')) out.push(['new', 'is on ' + v.page]);
  for (const e of v.events) for (const [re, key, words] of WORDS)
    if (re.test(e) && !visit.alerted.includes(key) && !out.some(o => o[0] === key)) out.push([key, words]);
  return out;
}

export const SURVEY = {
  'survey-role-ceo': 'CEO or owner', 'survey-role-cto': 'CTO or head of IT', 'survey-role-director': 'Director or manager',
  'survey-problem-cost': 'wants to control AI cost', 'survey-problem-pilot': 'has a stuck AI pilot',
  'survey-problem-manual': 'has too much manual work', 'survey-problem-old': 'has an old system',
};
export const wants = visit => visit.steps.map(s => SURVEY[s.what]).filter(Boolean);

export function alertText(visit, list) {
  const from = [visit.city, visit.country].filter(Boolean).join(', ');
  const lines = [`Someone from ${from} ${list.map(a => a[1]).join(', and ')}.`, `Came from: ${visit.source}. ${visit.phone ? 'Phone' : 'Computer'}.`];
  const w = wants(visit);
  if (w.length) lines.push('Survey: ' + w.join(', ') + '.');
  return lines.join('\n');
}
