/* Desliga o service worker do endereço antigo (/treineiros/, minúsculo). O site agora fica em /Treineiros/.
   Apaga só as cópias guardadas do endereço antigo (as do novo, no mesmo domínio, ficam), desregistra-se
   e leva as abas abertas para o endereço novo. O progresso fica no localStorage do domínio e não se perde. */
self.addEventListener("install", function () { self.skipWaiting(); });
self.addEventListener("activate", function (e) {
  e.waitUntil((async function () {
    var nomes = await caches.keys();
    for (var i = 0; i < nomes.length; i++) {
      var c = await caches.open(nomes[i]), reqs = await c.keys(), resto = 0;
      for (var j = 0; j < reqs.length; j++) {
        if (new URL(reqs[j].url).pathname.indexOf("/treineiros/") === 0) await c.delete(reqs[j]); else resto++;
      }
      if (!resto) await caches.delete(nomes[i]);
    }
    await self.registration.unregister();
    var abas = await self.clients.matchAll({ type: "window" });
    abas.forEach(function (a) {
      var u = new URL(a.url);
      if (u.pathname.indexOf("/treineiros/") === 0) a.navigate("/Treineiros/" + u.pathname.slice(12) + u.search + u.hash);
    });
  })());
});
