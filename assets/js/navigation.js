document.addEventListener('DOMContentLoaded', () => {
  const script = document.querySelector('script[src$="/assets/js/navigation.js"]');
  const root = new URL('../../', script.src);

  // Keep the source links usable on GitHub and in Obsidian; Pages serves HTML.
  document.querySelectorAll('a[href]').forEach(link => {
    const url = new URL(link.getAttribute('href'), document.baseURI);
    if (url.origin === root.origin && url.pathname.startsWith(root.pathname) &&
        url.pathname.endsWith('.md')) {
      url.pathname = url.pathname.endsWith('/README.md')
        ? url.pathname.slice(0, -9)
        : url.pathname.slice(0, -3) + '.html';
      link.href = url.href;
    }
  });

  const nav = document.createElement('nav');
  nav.setAttribute('aria-label', 'Navigazione delle dispense');
  nav.style.cssText = 'display:flex;flex-wrap:wrap;gap:8px 18px;padding:12px 0;margin-bottom:20px;border-bottom:1px solid #ddd';
  const destinations = [
    ['Tutte le classi', ''],
    ['1CI', '1CI - Informatica/'],
    ['3EI', '3EI - Sistemi e Reti/'],
    ['4CI', '4CI - Informatica/'],
    ['4DI', '4DI - Sistemi e Reti/']
  ];
  destinations.forEach(([label, path]) => {
    const link = document.createElement('a');
    link.textContent = label;
    link.href = new URL(path, root).href;
    nav.append(link);
  });
  const content = document.querySelector('main') || document.querySelector('.container') || document.body;
  content.prepend(nav);
});
