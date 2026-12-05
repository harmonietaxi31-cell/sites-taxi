export default {
  fetch(request, env) {
    const url = new URL(request.url);
    const hostname = env.SITE_HOST;

    if (url.hostname !== hostname && url.hostname !== `www.${hostname}`) {
      return new Response('Introuvable', { status: 404 });
    }

    if (url.hostname !== hostname || url.protocol !== 'https:') {
      url.hostname = hostname;
      url.protocol = 'https:';
      return Response.redirect(url, 301);
    }

    return env.ASSETS.fetch(request);
  },
};
