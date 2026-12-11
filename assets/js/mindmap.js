(() => {
  'use strict';

  const MARKMAP_URL = 'https://cdn.jsdelivr.net/npm/@markmap/view@1.1.2/+esm';

  function headingLabel(element) {
    const copy = element.cloneNode(true);
    copy.querySelectorAll('.anchorjs-link').forEach(anchor => anchor.remove());
    return copy.textContent.trim();
  }

  function buildOutline(elements) {
    const roots = [];
    const stack = [];
    let current = null;
    let index = 0;
    for (const element of elements) {
      const match = /^H([1-6])$/.exec(element.tagName);
      if (match) {
        const level = Number(match[1]);
        const label = headingLabel(element);
        current = {
          id: `section-${index++}`,
          type: 'heading',
          content: [{ type: 'text', value: label }],
          notes: [],
          data: {},
          children: [],
          heading: element,
          blocks: []
        };
        while (stack.length && stack[stack.length - 1].level >= level) stack.pop();
        if (stack.length) stack[stack.length - 1].node.children.push(current);
        else roots.push(current);
        stack.push({ level, node: current });
      } else if (current) {
        current.blocks.push(element);
      }
    }
    return roots;
  }

  function cloneBlocks(blocks) {
    return blocks.map(block => {
      const copy = block.cloneNode(true);
      copy.classList.remove('mindmap-source-hidden');
      return copy;
    });
  }

  function start() {
    let filename;
    try {
      filename = decodeURIComponent(location.pathname.split('/').pop());
    } catch (error) {
      console.error('Mappa mentale: indirizzo della pagina non valido.', error);
      return;
    }
    if (!/^\(STU\).*\.html$/i.test(filename)) return;

    const container = document.querySelector('main') || document.querySelector('.markdown-body');
    if (!container) return;
    const children = [...container.children];
    const first = children.findIndex(element => element.tagName === 'H1' && element.id);
    if (first < 0) return;
    const footer = children.findIndex((element, index) =>
      index > first && element.classList.contains('footer'));
    const source = children.slice(first, footer < 0 ? undefined : footer);
    const roots = buildOutline(source);
    if (!roots.length) return;

    const nodes = new Map();
    function register(node) {
      nodes.set(node.id, node);
      node.children.forEach(register);
    }
    roots.forEach(register);
    const tree = roots.length === 1 ? roots[0] : {
      id: 'document-root',
      type: 'heading',
      content: [{ type: 'text', value: document.title }],
      notes: [],
      data: {},
      children: roots
    };

    const control = document.createElement('div');
    control.className = 'mindmap-switch';
    const switchButton = document.createElement('button');
    switchButton.type = 'button';
    switchButton.textContent = '🧠 Mappa mentale';
    switchButton.setAttribute('aria-expanded', 'false');
    switchButton.setAttribute('aria-controls', 'mindmap-view');
    const status = document.createElement('span');
    status.setAttribute('role', 'status');
    control.append(switchButton, status);
    source[0].before(control);

    const view = document.createElement('section');
    view.id = 'mindmap-view';
    view.className = 'mindmap-view';
    view.hidden = true;
    view.innerHTML = `
      <div class="mindmap-stage">
        <p class="mindmap-help">Sposta la mappa trascinandola, usa i pulsanti per lo zoom e il pallino per aprire i rami. Seleziona un titolo per leggere la sezione.</p>
        <div class="mindmap-toolbar" aria-label="Controlli della mappa"></div>
        <svg class="mindmap-canvas" role="img" aria-label="Mappa mentale della dispensa"></svg>
      </div>
      <details class="mindmap-outline"><summary>📋 Naviga i titoli con la tastiera</summary><div></div></details>
      <section class="mindmap-reader" hidden aria-labelledby="mindmap-reader-title">
        <h2 id="mindmap-reader-title"></h2>
        <div class="mindmap-content"></div>
        <button type="button" class="mindmap-original">Vai a questa sezione nella dispensa</button>
      </section>`;
    control.after(view);

    const svg = view.querySelector('svg');
    const toolbar = view.querySelector('.mindmap-toolbar');
    const outline = view.querySelector('.mindmap-outline > div');
    const reader = view.querySelector('.mindmap-reader');
    const readerTitle = view.querySelector('#mindmap-reader-title');
    const readerContent = view.querySelector('.mindmap-content');
    const originalButton = view.querySelector('.mindmap-original');
    let selected = null;
    let map = null;
    let loading = false;

    function showText(heading) {
      source.forEach(element => element.classList.remove('mindmap-source-hidden'));
      view.hidden = true;
      control.prepend(switchButton);
      switchButton.textContent = '🧠 Mappa mentale';
      switchButton.setAttribute('aria-expanded', 'false');
      if (heading) {
        heading.scrollIntoView({ block: 'start' });
        const hadTabindex = heading.hasAttribute('tabindex');
        if (!hadTabindex) heading.setAttribute('tabindex', '-1');
        heading.focus({ preventScroll: true });
        if (!hadTabindex) heading.addEventListener('blur', () => heading.removeAttribute('tabindex'), { once: true });
      } else {
        switchButton.focus();
      }
    }

    function readSection(node) {
      selected = node;
      readerTitle.textContent = node.content[0].value;
      readerContent.replaceChildren(...cloneBlocks(node.blocks));
      // Avoid duplicate IDs while keeping fragment links inside the copy usable.
      const ids = new Map();
      readerContent.querySelectorAll('[id]').forEach((element, index) => {
        const old = element.id;
        const replacement = `mindmap-copy-${index}`;
        if (!ids.has(old)) ids.set(old, replacement);
        element.id = replacement;
      });
      readerContent.querySelectorAll('[href^="#"]').forEach(link => {
        const target = link.getAttribute('href').slice(1);
        if (ids.has(target)) link.setAttribute('href', `#${ids.get(target)}`);
      });
      readerContent.querySelectorAll('[for], [aria-labelledby], [aria-describedby], [aria-controls]').forEach(element => {
        for (const name of ['for', 'aria-labelledby', 'aria-describedby', 'aria-controls']) {
          if (element.hasAttribute(name)) {
            element.setAttribute(name, element.getAttribute(name).split(/\s+/).map(id => ids.get(id) || id).join(' '));
          }
        }
      });
      if (!node.blocks.some(block => block.textContent.trim() || block.querySelector('img, iframe, video, audio, input'))) {
        const empty = document.createElement('p');
        empty.textContent = 'Questa sezione non ha testo proprio: apri i suoi sottotitoli.';
        readerContent.append(empty);
      }
      reader.hidden = false;
      reader.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
    originalButton.addEventListener('click', () => showText(selected.heading));
    readerContent.addEventListener('click', event => {
      const link = event.target.closest('a[href]');
      if (!link || event.defaultPrevented || event.button !== 0 ||
          event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      const url = new URL(link.href, location.href);
      if (url.origin !== location.origin || url.pathname !== location.pathname || !url.hash) return;
      let id;
      try {
        id = decodeURIComponent(url.hash.slice(1));
      } catch {
        return;
      }
      const target = document.getElementById(id);
      if (target && !readerContent.contains(target)) {
        event.preventDefault();
        showText(target);
      }
    });

    function addOutline(parent, items) {
      const list = document.createElement('ul');
      for (const node of items) {
        const item = document.createElement('li');
        const button = document.createElement('button');
        button.type = 'button';
        button.textContent = node.content[0].value;
        button.addEventListener('click', () => {
          map.focusNode(node.id);
          readSection(node);
        });
        item.append(button);
        if (node.children.length) {
          const nested = document.createElement('details');
          const summary = document.createElement('summary');
          summary.textContent = `Sottosezioni di ${node.content[0].value}`;
          nested.append(summary);
          addOutline(nested, node.children);
          item.append(nested);
        }
        list.append(item);
      }
      parent.append(list);
    }
    addOutline(outline, roots);

    function addControl(label, action) {
      const button = document.createElement('button');
      button.type = 'button';
      button.textContent = label;
      button.addEventListener('click', () => action(map));
      toolbar.append(button);
    }
    addControl('＋ Zoom', current => current.zoomIn());
    addControl('− Zoom', current => current.zoomOut());
    addControl('🎯 Centra', current => current.fit());
    addControl('Apri tutto', current => current.expandAll());
    addControl('Chiudi i rami', current => current.foldToLevel(1));

    let pointerStart;
    svg.addEventListener('pointerdown', event => { pointerStart = [event.clientX, event.clientY]; });
    svg.addEventListener('click', event => {
      if (!map || !pointerStart || Math.hypot(event.clientX - pointerStart[0], event.clientY - pointerStart[1]) > 5) return;
      const hit = map.hitAt(...map.layoutPoint(event.clientX, event.clientY));
      if (hit && hit.kind === 'node' && nodes.has(hit.nodeId)) readSection(nodes.get(hit.nodeId));
    });

    switchButton.addEventListener('click', async () => {
      if (!view.hidden) {
        showText();
        return;
      }
      if (loading) return;
      if (!map) {
        loading = true;
        switchButton.disabled = true;
        status.textContent = 'Caricamento della mappa…';
        try {
          const { Markmap, resolveViewOptions } = await import(MARKMAP_URL);
          view.hidden = false;
          const { options } = resolveViewOptions({}, {
            theme: 'cards', layout: 'two-sided', wrapWidth: 240,
            foldLevel: 1, duration: 200, color: ['#557d9c', '#668767', '#a27455', '#806e9b', '#a18443']
          });
          map = Markmap.create(svg, tree, options);
        } catch (error) {
          view.hidden = true;
          status.textContent = 'Non riesco a caricare la mappa. La dispensa resta disponibile; controlla la connessione e ricarica la pagina.';
          console.error('Mappa mentale: caricamento non riuscito.', error);
          return;
        } finally {
          loading = false;
          switchButton.disabled = false;
        }
      }
      source.forEach(element => element.classList.add('mindmap-source-hidden'));
      view.hidden = false;
      toolbar.prepend(switchButton);
      switchButton.textContent = '📖 Torna alla dispensa';
      switchButton.setAttribute('aria-expanded', 'true');
      status.textContent = '';
      view.scrollTop = 0;
      map.fit();
    });

    window.addEventListener('resize', () => {
      if (map && !view.hidden) map.fit();
    });
  }

  if (typeof module !== 'undefined' && module.exports) module.exports = { buildOutline, cloneBlocks };
  if (typeof document !== 'undefined') {
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
    else start();
  }
})();
