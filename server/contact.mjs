const REASONS = { project: 'a project', hiring: 'a role', speaking: 'speaking or media', other: 'something else' };
const cut = (v, max) => (typeof v === 'string' ? v : '').replace(/\r/g, '').trim().slice(0, max);

/** Checks the contact form. Returns null if something needed is missing. */
export function readMessage(get) {
  const m = { reason: REASONS[get('reason')] || REASONS.other, name: cut(get('name'), 120), email: cut(get('email'), 200), message: cut(get('message'), 6000), source: cut(get('source'), 60), page: cut(get('page'), 80) };
  return m.name && m.message && /^[^\s@<>"]+@[^\s@<>"]+\.[^\s@<>"]+$/.test(m.email) ? m : null;
}
