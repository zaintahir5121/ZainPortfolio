/** A push alert through ntfy.sh. It never contains a name, an email or the text of a message.
 *  The service is sometimes slow, so it gets 12 seconds and a second chance. */
export async function push(topic, title, body, high) {
  if (!topic) return;
  for (let i = 0; i < 2; i++) {
    try {
      const r = await fetch('https://ntfy.sh/' + encodeURIComponent(topic), { method: 'POST', body, headers: { Title: title, Priority: high ? 'high' : 'default' }, signal: AbortSignal.timeout(12000) });
      if (r.ok) return;
      console.log('alert refused', r.status);
    } catch (e) { console.log('alert failed', e.message); }
  }
}

export const sameSite = req => { try { return new URL(req.headers.get('origin')).host === new URL(req.url).host; } catch { return false; } };
