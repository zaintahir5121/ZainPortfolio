/** A push alert through ntfy.sh. It never contains a name, an email or the text of a message. */
export const push = (topic, title, body, high) => topic ? fetch('https://ntfy.sh/' + encodeURIComponent(topic), {
  method: 'POST', body, headers: { Title: title, Priority: high ? 'high' : 'default' }, signal: AbortSignal.timeout(5000),
}).catch(e => console.log('alert failed', e.message)) : Promise.resolve();

export const sameSite = req => { try { return new URL(req.headers.get('origin')).host === new URL(req.url).host; } catch { return false; } };
