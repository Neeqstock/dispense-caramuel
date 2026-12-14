document.addEventListener('DOMContentLoaded', async () => {
  const examples = [...document.querySelectorAll('.language-markdown')]
    .map(container => ({ container, code: container.querySelector('pre code') }))
    .filter(({ code }) => code && /^#\s+\S/m.test(code.textContent));

  if (!examples.length) return;

  const previews = examples.map(({ container, code }, index) => {
    const section = document.createElement('section');
    section.className = 'markmap-tutorial-example';
    const label = document.createElement('p');
    label.textContent = `🧠 Mappa interattiva ${index + 1} — usa i pallini per aprire i rami e le note.`;
    const status = document.createElement('p');
    status.setAttribute('role', 'status');
    status.textContent = 'Caricamento della mappa…';
    section.append(label, status);
    container.after(section);
    return { section, status, markdown: code.textContent };
  });

  try {
    const [, { remarkMath, mathContent }, { defaultContentPlugins }] = await Promise.all([
      import('https://cdn.jsdelivr.net/npm/@markmap/element@1.1.2/+esm'),
      import('https://cdn.jsdelivr.net/npm/@markmap/plugin-math@1.1.2/+esm'),
      import('https://cdn.jsdelivr.net/npm/@markmap/render@1.1.2/+esm')
    ]);

    previews.forEach(({ section, status, markdown }, index) => {
      const map = document.createElement('markmap-view');
      map.setAttribute('toolbar', '');
      map.setAttribute('role', 'region');
      map.setAttribute('aria-label', `Mappa interattiva dell'esempio ${index + 1}`);
      map.parseOptions = { plugins: [remarkMath] };
      map.options = { plugins: [...defaultContentPlugins, mathContent] };
      map.markdown = markdown;
      map.addEventListener('render', () => { status.textContent = ''; }, { once: true });
      map.addEventListener('error', () => {
        status.textContent = 'La mappa non si è caricata. Puoi comunque copiare il testo qui sopra.';
      });
      section.append(map);
    });
  } catch (error) {
    previews.forEach(({ status }) => {
      status.textContent = 'Non riesco a caricare la mappa. Controlla la connessione: puoi comunque copiare il testo qui sopra.';
    });
    console.error('Tutorial Markmap: caricamento non riuscito.', error);
  }
});
