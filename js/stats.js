/* ==========================================================================
   NOVA CORPORATE — audience measurement (GoatCounter)
   No cookies, no personal data, no cross-site tracking.
   To switch it on: create a free account on https://www.goatcounter.com,
   pick a code (for example "novacorporate"), and write it below.
   Visits to each page are counted, and clicks on any element carrying
   data-goatcounter-click (venture cards, "Open Auralys", "Play now"...).
   ========================================================================== */
(function () {
  'use strict';
  var CODE = 'alvnwk'; // GoatCounter site: https://alvnwk.goatcounter.com

  if (!CODE) return;
  if (/^(localhost|127\.0\.0\.1|\[::1\])$/.test(location.hostname)) return; // never count local tests
  var s = document.createElement('script');
  s.async = true;
  s.src = 'https://gc.zgo.at/count.js';
  s.setAttribute('data-goatcounter', 'https://' + CODE + '.goatcounter.com/count');
  document.head.appendChild(s);
})();
