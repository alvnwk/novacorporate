/* Beta tester application form (team page). Table: beta_applications (insert only). */
(() => {
  const form = document.getElementById('beta-form');
  if (!form) return;
  const URL = 'https://xshaiasakylgyzqqhqmk.supabase.co/rest/v1/beta_applications';
  const KEY = 'sb_publishable_OuxUyaXxQEuNl9UyX8o_iA_Dil0eEQe'; // public key
  const status = form.querySelector('.b-status');
  const button = form.querySelector('button');
  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const data = Object.fromEntries(new FormData(form));
    if (data.website) return; // honeypot
    delete data.website;
    data.lang = document.documentElement.lang === 'fr' ? 'fr' : 'en';
    button.disabled = true;
    status.textContent = '';
    try {
      const res = await fetch(URL, {
        method: 'POST',
        headers: { apikey: KEY, 'Content-Type': 'application/json', Prefer: 'return=minimal' },
        body: JSON.stringify(data),
      });
      if (!res.ok) throw new Error(res.status);
      form.reset();
      status.textContent = form.dataset.ok;
    } catch {
      status.textContent = form.dataset.error;
    }
    button.disabled = false;
  });
})();
