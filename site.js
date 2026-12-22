const $ = id => document.getElementById(id);
const { patterns } = await (await fetch('catalog.json')).json();
const traditions = [...new Set(patterns.map(p => p.tradition))];
const fields = ['width', 'height', 'tile', 'bar', 'frame', 'thickness'];
let tradition = '', current = null;

const el = (tag, props = {}, ...kids) => { const n = Object.assign(document.createElement(tag), props); n.append(...kids); return n; };

function drawGrid() {
  const words = $('search').value.toLowerCase().split(/\s+/).filter(Boolean);
  const text = p => [p.id, p.name, p.tradition, p.about, ...p.tags].join(' ').toLowerCase();
  let shown = patterns.filter(p => (!tradition || p.tradition === tradition) && (!$('style').value || p.tags.includes($('style').value)) && words.every(w => text(p).includes(w)));
  const by = k => (a, b) => a.measured[k] - b.measured[k], down = k => (a, b) => by(k)(b, a);
  const order = {
    open: down('open_percent'), closed: by('open_percent'), ball: by('largest_ball_mm'), wide: down('largest_ball_mm'),
    name: (a, b) => a.name.localeCompare(b.name),
  }[$('sort').value];
  if (order) shown.sort(order);
  $('count').textContent = shown.length ? `${shown.length} pattern${shown.length === 1 ? '' : 's'}` : 'No patterns match. Try a broader word, another style, or choose All.';
  $('grid').replaceChildren(...shown.map(p => {
    const thumb = el('span', { className: 'thumb' });
    thumb.style.setProperty('--src', `url("patterns/${p.id}/sample.svg")`);
    const card = el('button', { className: 'card', type: 'button', onclick: () => { location.hash = p.id; } },
      thumb, el('strong', { textContent: p.name }), el('small', { textContent: `${p.tradition}, ${p.measured.open_percent}% open, gaps to ${Math.round(p.measured.largest_ball_mm)} mm` }));
    return el('li', {}, card);
  }));
}

function drawTraditions() {
  $('traditions').replaceChildren(...['', ...traditions].map(t => {
    const b = el('button', { type: 'button', textContent: `${t || 'All'} ${patterns.filter(p => !t || p.tradition === t).length}`, onclick: () => { tradition = t; drawTraditions(); drawGrid(); } });
    b.setAttribute('aria-pressed', t === tradition);
    return b;
  }));
}

// The same fitting rule as fitted() in openwork.py.
function fitted([px, py], tile, iw, ih, wholeRows) {
  let best = null;
  for (let nx = 1; nx <= Math.floor(iw / (px * tile) * 1.4) + 1; nx++) {
    const sx = iw / (nx * px);
    if (Math.abs(sx / tile - 1) > .25 && best) continue;
    const sy = ih / (Math.max(1, Math.round(ih / (py * sx))) * py);
    const cost = 4 * Math.abs(sy / sx - 1) + Math.abs(sx / tile - 1);
    if (!best || cost < best.cost) best = { cost, sx, sy };
  }
  const { sx, sy } = best;
  return wholeRows || Math.abs(sy / sx - 1) <= .04 ? [sx, sy, 0] : [sx, sx, (ih % (py * sx)) / 2];
}

function drawPreview() {
  const v = Object.fromEntries(fields.map(f => [f, $('controls')[f].valueAsNumber]));
  const iw = v.width - 2 * v.frame, ih = v.height - 2 * v.frame;
  if (!$('controls').checkValidity() || !(iw > 0 && ih > 0)) return;
  const p = current, [px, py] = p.period, [sx, sy, up] = fitted(p.period, v.tile, iw, ih, p.whole_rows);
  const path = [];
  for (let i = -1; i <= iw / (px * sx) + 1; i++) for (let j = -1; j <= ih / (py * sy) + 1; j++)
    for (const s of p.strokes || p.holes)
      path.push('M' + s.map(([x, y]) => `${(v.frame + (x + i * px) * sx).toFixed(2)} ${(v.height - v.frame - up - (y + j * py) * sy).toFixed(2)}`).join('L') + (p.holes ? 'Z' : ''));
  const d = path.join(''), room = `x="${v.frame}" y="${v.frame}" width="${iw}" height="${ih}"`;
  const extra = Math.max(0, v.bar - p.bar_mm * sx / p.tile_mm);
  const body = p.holes
    ? `<rect ${room} fill="currentColor"/><path clip-path="url(#room)" d="${d}" fill="var(--bg)" stroke="currentColor" stroke-width="${extra}"/>`
    : `<path clip-path="url(#room)" d="${d}" fill="none" stroke="currentColor" stroke-width="${v.bar}" stroke-linejoin="round" stroke-linecap="round"/>`;
  $('preview').setAttribute('viewBox', `0 0 ${v.width} ${v.height}`);
  $('preview').innerHTML = `<clipPath id="room"><rect ${room}/></clipPath>${body}<path fill="currentColor" fill-rule="evenodd" d="M0 0H${v.width}V${v.height}H0ZM${v.frame} ${v.frame}V${v.height - v.frame}H${v.width - v.frame}V${v.frame}Z"/>`;
}

function request() {
  const v = Object.fromEntries(fields.map(f => [f, $('controls')[f].value]));
  const base = new URL('.', location.href).href.split('#')[0];
  return `Use the openwork pattern "${current.id}" (${current.name}).
Recipe: ${base}patterns/${current.id}/recipe.json
How to read it: ${base}AGENTS.md
Make a panel ${v.width} x ${v.height} mm and ${v.thickness} mm thick, with a ${v.frame} mm frame, bars ${v.bar} mm wide and a tile of about ${v.tile} mm. Check that it is one connected piece.`;
}

function open(id) {
  current = patterns.find(p => p.id === id);
  if (!current) { $('detail').close(); return; }
  const p = current, m = p.measured, dir = `patterns/${p.id}/`;
  $('d-name').textContent = p.name; $('d-tradition').textContent = p.tradition; $('d-id').textContent = p.id;
  $('d-about').textContent = p.about; $('d-drawn').textContent = p.drawn;
  $('d-adapted').textContent = p.adapted ? `Adapted for openwork. ${p.adapted}` : ''; $('d-adapted').hidden = !p.adapted;
  $('stl').href = dir + 'sample.stl'; $('stl').download = p.id + '.stl';
  $('svg').href = dir + 'sample.svg'; $('svg').download = p.id + '.svg'; $('recipe').href = dir + 'recipe.json';
  $('copied').textContent = '';
  const facts = [['Open area (sample)', `${m.open_percent}% inside the frame`], ['Largest gap (sample)', `lets a ${m.largest_ball_mm} mm ball through`], ['Pieces (sample)', 'one, checked']];
  $('facts').replaceChildren(...facts.flatMap(([a, b]) => [el('dt', { textContent: a }), el('dd', { textContent: b })]));
  $('d-sources').replaceChildren(...p.sources.map(s => el('li', {}, el('a', { href: s.url, textContent: s.title }))));
  $('s-head').hidden = !p.sources.length;
  const start = { width: 100, height: 100, tile: p.tile_mm, bar: p.bar_mm, frame: 4, thickness: 3 };
  for (const f of fields) $('controls')[f].value = start[f];
  drawPreview();
  if (!$('detail').open) $('detail').showModal();
  $('detail').scrollTop = 0;
}

$('search').oninput = drawGrid;
$('sort').onchange = $('style').onchange = drawGrid;
const uses = {};
for (const t of patterns.flatMap(p => p.tags)) uses[t] = (uses[t] || 0) + 1;
$('style').append(...Object.keys(uses).filter(t => uses[t] >= 4).sort().map(t => el('option', { value: t, textContent: `${t[0].toUpperCase()}${t.slice(1)} (${uses[t]})` })));
$('controls').oninput = drawPreview;
$('controls').onsubmit = e => e.preventDefault();
$('close').onclick = () => $('detail').close();
$('detail').onclick = e => { if (e.target === $('detail')) $('detail').close(); };
$('detail').onclose = () => history.replaceState(null, '', location.pathname + location.search);
$('copy').onclick = async () => {
  try { await navigator.clipboard.writeText(request()); $('copied').textContent = 'Copied. Paste it to your agent.'; }
  catch { $('copied').textContent = `Could not copy. Ask your agent for the pattern "${current.id}".`; }
};
addEventListener('hashchange', () => open(location.hash.slice(1)));
drawTraditions(); drawGrid();
if (location.hash) open(location.hash.slice(1));
