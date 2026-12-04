/* ==========================================================================
   NOVA CORPORATE — language (English / French)
   - The EN / FR switch in the menu remembers your choice.
   - With no choice yet, a browser set to French goes to the French page.
   - A French page is never redirected; a link with ?skip or ?intro is left alone.
   ========================================================================== */
(function () {
  'use strict';
  var KEY = 'nova-lang';
  var html = document.documentElement;
  var pref = null;
  try { pref = localStorage.getItem(KEY); } catch (e) {}

  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('[data-lang]');
    if (a) { try { localStorage.setItem(KEY, a.getAttribute('data-lang')); } catch (_) {} }
  });

  if (html.lang === 'fr') return;
  var wanted = pref || (/^fr\b/i.test((navigator.languages && navigator.languages[0]) || navigator.language || '') ? 'fr' : 'en');
  if (wanted !== 'fr' || /[?&](skip|intro|lang=en)\b/.test(location.search)) return;
  var alt = document.querySelector('link[rel="alternate"][hreflang="fr"]');
  if (!alt) return;
  var href = alt.getAttribute('href').replace(/^https:\/\/novacorporate\.eu/, location.origin);
  location.replace(href + location.hash);
})();
