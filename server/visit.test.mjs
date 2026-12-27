import test from 'node:test';
import assert from 'node:assert/strict';
import { alerts, alertText, clean, isBot, merge, place } from './visit.mjs';
import { page } from './insights.mjs';
import { readMessage } from './contact.mjs';
const raw = { sid: '11111111-2222-4333-8444-555555555555', page: '/hire/', source: 'linkedin', events: ['page', 'cv-download'], seconds: 30 };
const KL = { country: { code: 'MY', name: 'Malaysia' }, city: 'Kuala Lumpur' };

test('rejects bad records', () => {
  assert.equal(clean(null), null); assert.equal(clean({ ...raw, sid: 'x' }), null); assert.equal(clean({ ...raw, page: 'http://x' }), null);
});
test('bots', () => { assert.ok(isBot('Googlebot/2.1')); assert.ok(isBot('')); assert.ok(!isBot('Mozilla/5.0 (Windows NT 10.0) Chrome/140')); });
test('no city for Europe', () => { assert.equal(place({ country: { code: 'DE', name: 'Germany' }, city: 'Berlin' }).city, ''); assert.equal(place(KL).city, 'Kuala Lumpur'); });
test('each alert is sent once', () => {
  const v = clean(raw), a = merge(null, v, place(KL), '2026-12-27T10:00:00.000Z'), l = alerts(a, v);
  assert.deepEqual(l.map(x => x[0]), ['new', 'cv']);
  assert.match(alertText(a, l), /Kuala Lumpur, Malaysia is on \/hire\/, and downloaded your CV/);
  a.alerted.push('new', 'cv');
  assert.equal(alerts(merge(a, v, place(KL), '2026-12-27T10:01:00.000Z'), v).length, 0);
});
test('hostile text cannot become HTML', () => {
  const v = clean({ ...raw, source: '<script>alert(1)</script>', events: ['<img src=x>'] });
  assert.ok(!page([merge(null, v, { country: '<b>x', city: '' }, new Date().toISOString())], new Date()).includes('<b>x'));
  assert.ok(!v.source.includes('<'));
});
test('contact form', () => {
  const f = o => readMessage(k => ({ name: 'Ana', email: 'ana@example.com', message: 'Hello', reason: 'hiring', ...o })[k]);
  assert.equal(f({}).reason, 'a role'); assert.equal(f({ email: 'x' }), null); assert.equal(f({ message: ' ' }), null); assert.equal(f({ email: 'a"><b@x.com' }), null);
  const html = page([], new Date(), [{ at: new Date().toISOString(), ...f({ name: '<img src=x>', message: '<script>1</script>' }) }]);
  assert.ok(!html.includes('<img') && !html.includes('<script>1'));
});
