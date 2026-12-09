// Serve the Arabic home page at /ar with a 200 instead of Cloudflare's 308 redirect to /ar/.
export async function onRequest(context) {
  const url = new URL(context.request.url);
  url.pathname = '/ar/';
  return context.env.ASSETS.fetch(new Request(url.toString(), context.request));
}
