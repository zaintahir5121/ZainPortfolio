import { getStore } from '@netlify/blobs';

// Every night: delete visit records older than 90 days, as the privacy page says.
export default async () => {
  const store = getStore('visits'), limit = new Date(Date.now() - 90 * 864e5).toISOString().slice(0, 10);
  const { blobs } = await store.list();
  for (const b of blobs) if (b.key.slice(0, 10) < limit) await store.delete(b.key);
};
export const config = { schedule: '@daily' };
