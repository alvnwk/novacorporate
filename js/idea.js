/* Idea form (ventures page): opens the visitor's own mail app with the message ready. Nothing is stored. */
(() => {
  const form = document.getElementById('idea-form');
  if (!form) return;
  const status = form.querySelector('.idea-status');
  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const name = form.elements.name.value.trim();
    const idea = form.elements.idea.value.trim();
    const subject = `${form.dataset.subject} — ${name}`;
    const body = `${idea}\n\n${name}`.replace(/\r?\n/g, '\r\n');
    location.href = `mailto:contact@novacorporate.eu?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
    status.hidden = false;
  });
})();
