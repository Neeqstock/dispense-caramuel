const test = require('node:test');
const assert = require('node:assert/strict');
const { buildOutline, cloneBlocks } = require('../assets/js/mindmap.js');

function element(tagName, textContent) {
  return {
    tagName,
    textContent,
    cloneNode() {
      return { textContent, querySelectorAll: () => [] };
    }
  };
}

test('preserves heading order and attaches each block to its own heading', () => {
  const intro = element('P', 'Introduzione');
  const parentText = element('P', 'Testo del ramo');
  const code = element('PRE', '# non è un titolo');
  const leafText = element('DETAILS', 'Flashcard');
  const secondText = element('P', 'Altro testo');
  const roots = buildOutline([
    element('H1', 'Dispensa'), intro,
    element('H2', 'Argomento'), parentText,
    element('H4', 'Titolo ripetuto'), code, leafText,
    element('H2', 'Titolo ripetuto'), secondText
  ]);
  assert.equal(roots.length, 1);
  assert.deepEqual(roots[0].blocks, [intro]);
  assert.deepEqual(roots[0].children.map(node => node.content[0].value), ['Argomento', 'Titolo ripetuto']);
  const parent = roots[0].children[0];
  assert.deepEqual(parent.blocks, [parentText]);
  assert.deepEqual(parent.children[0].blocks, [code, leafText]);
  assert.deepEqual(roots[0].children[1].blocks, [secondText]);
  assert.notEqual(parent.children[0].id, roots[0].children[1].id);
});

test('handles multiple top-level sections and documents without headings', () => {
  const roots = buildOutline([element('H2', 'Uno'), element('H2', 'Due')]);
  assert.equal(roots.length, 2);
  assert.deepEqual(buildOutline([element('P', 'Nessun titolo')]), []);
});

test('makes copied content visible without altering the hidden original', () => {
  const classes = new Set(['mindmap-source-hidden', 'example']);
  const original = {
    cloneNode() {
      const copyClasses = new Set(classes);
      return { classList: { remove: name => copyClasses.delete(name), contains: name => copyClasses.has(name) } };
    }
  };
  const [copy] = cloneBlocks([original]);
  assert.equal(copy.classList.contains('mindmap-source-hidden'), false);
  assert.equal(copy.classList.contains('example'), true);
  assert.equal(classes.has('mindmap-source-hidden'), true);
});
