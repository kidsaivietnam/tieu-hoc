/* ---------- Hình minh hoạ cho câu hỏi (vẽ SVG từ q.h) ---------- */
const HV = (() => {
  const C = {line: '#1f6fd6', fill: 'rgba(31,111,214,.10)', q: '#d9412f', dash: '#8e5ed6', ink: 'currentColor'};
  const n = s => { const m = String(s || '').match(/[\d,]+/); return m ? parseFloat(m[0].replace(',', '.')) : NaN; };
  const lab = (x, y, t, anchor = 'middle', col) => t === '' || t == null ? '' :
    `<text x="${x}" y="${y}" text-anchor="${anchor}" font-size="15" font-weight="700" stroke="var(--card,#fff)" stroke-width="4" paint-order="stroke" stroke-linejoin="round" fill="${t === '?' ? C.q : (col || C.ink)}">${String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;')}</text>`;
  const fit = (a, b, W, H, lo = .35) => { // tỉ lệ thật nhưng không quá dẹt
    if (!(a > 0) || !(b > 0)) return [W, H * .6];
    let r = b / a; r = Math.max(lo, Math.min(1.4, r)); let w = W, h = w * r; if (h > H) { h = H; w = h / r; } return [w, h]; };
  const sq = (x, y, s = 12) => `<path d="M${x} ${y - s}h${s}v${s}" fill="none" stroke="${C.ink}" stroke-width="1.5"/>`;
  const svg = (w, h, body, title) => `<svg class="hinh" viewBox="0 0 ${w} ${h}" role="img" aria-label="${title}" width="100%" style="max-width:${w}px">${body}</svg>`;
  const P = `fill="${C.fill}" stroke="${C.line}" stroke-width="2.5" stroke-linejoin="round"`;
  function hcn(h) {
    const [w, hh] = fit(n(h.dai), n(h.rong), 220, 120); const x = 40, y = 20;
    return svg(320, hh + 60, `<rect x="${x}" y="${y}" width="${w}" height="${hh}" ${P}/>${sq(x, y + hh)}` +
      lab(x + w / 2, y + hh + 22, h.dai) + lab(x + w + 8, y + hh / 2 + 5, h.rong, 'start'), 'Hình chữ nhật');
  }
  function vuong(h) { const s = 120, x = 90, y = 15;
    return svg(320, s + 55, `<rect x="${x}" y="${y}" width="${s}" height="${s}" ${P}/>${sq(x, y + s)}` + lab(x + s / 2, y + s + 22, h.canh) +
      (h.cv ? lab(x + s + 10, y + s / 2, 'Chu vi ' + h.cv, 'start') : ''), 'Hình vuông'); }
  function tg(h) {
    const [w, hh] = fit(n(h.day), n(h.cao), 200, 120, .45); const x = 50, y = 15 + 0, by = y + hh;
    const ax = h.vuong ? x : x + w * .62;
    let b = `<path d="M${x} ${by}L${x + w} ${by}L${ax} ${y}Z" ${P}/>`;
    if (h.vuong) b += sq(x, by);
    else b += `<line x1="${ax}" y1="${y}" x2="${ax}" y2="${by}" stroke="${C.dash}" stroke-width="2" stroke-dasharray="6 4"/>` + sq(ax, by, 10);
    b += lab(x + w / 2, by + 22, h.day) + lab(h.vuong ? x - 8 : ax + 8, y + hh / 2 + 5, h.cao, h.vuong ? 'end' : 'start', h.vuong ? null : C.dash);
    return svg(320, hh + 55, b, 'Hình tam giác');
  }
  function thang(h) {
    let a = n(h.a) || 10, bb = n(h.b) || 6, la = h.a, lb_ = h.b; if (bb > a) { [a, bb] = [bb, a]; [la, lb_] = [lb_, la]; } const [w, hh] = fit(a, n(h.cao) || 5, 220, 110, .35);
    const wb = Math.max(40, w * Math.min(.85, bb / a)); const x = 40, y = 25, by = y + hh, tx = x + (w - wb) * .35;
    let b = `<path d="M${x} ${by}L${x + w} ${by}L${tx + wb} ${y}L${tx} ${y}Z" ${P}/>`;
    b += `<line x1="${tx}" y1="${y}" x2="${tx}" y2="${by}" stroke="${C.dash}" stroke-width="2" stroke-dasharray="6 4"/>` + sq(tx, by, 10);
    b += lab(x + w / 2, by + 22, la) + lab(tx + wb / 2, y - 8, lb_) + lab(tx + 8, y + hh / 2 + 5, h.cao, 'start', C.dash);
    return svg(320, hh + 60, b, 'Hình thang');
  }
  function tron(h) { const R = 70, cx = 160, cy = 85; let b = `<circle cx="${cx}" cy="${cy}" r="${R}" ${P}/><circle cx="${cx}" cy="${cy}" r="3.5" fill="${C.ink}"/>`;
    if (h.d) b += `<line x1="${cx - R}" y1="${cy}" x2="${cx + R}" y2="${cy}" stroke="${C.dash}" stroke-width="2.5"/>` + lab(cx, cy - 10, 'd = ' + h.d, 'middle', C.dash);
    else b += `<line x1="${cx}" y1="${cy}" x2="${cx + R}" y2="${cy}" stroke="${C.dash}" stroke-width="2.5"/>` + lab(cx + R / 2, cy - 10, h.r === '?' ? 'r = ?' : 'r = ' + h.r, 'middle', h.r === '?' ? C.q : C.dash);
    if (h.c) b += lab(cx, cy + R + 24, 'Chu vi ' + h.c);
    return svg(320, h.c ? 200 : 175, b, 'Hình tròn'); }
  function hcn_vuong(h) { const a = n(h.dai), r = n(h.rong); const k = Math.min(190 / (a + r), 120 / r); const w = a * k, s = r * k, x = 60, y = 20;
    return svg(320, s + 60, `<rect x="${x}" y="${y}" width="${w}" height="${s}" ${P}/><rect x="${x + w}" y="${y}" width="${s}" height="${s}" fill="rgba(245,179,1,.18)" stroke="${C.line}" stroke-width="2.5"/>` +
      lab(x + w / 2, y + s + 22, h.dai) + lab(x + w + s / 2, y + s + 22, h.rong) + lab(x - 6, y + s / 2 + 5, h.rong, 'end'), 'Hình ghép'); }
  function hcn_tg(h) { const a = n(h.dai), r = n(h.rong), c = n(h.cao); const k = Math.min(230 / (a + c), 120 / r); const w = a * k, s = r * k, t = c * k, x = 20, y = 20;
    return svg(320, s + 60, `<rect x="${x}" y="${y}" width="${w}" height="${s}" ${P}/><path d="M${x + w} ${y}L${x + w + t} ${y + s / 2}L${x + w} ${y + s}Z" fill="rgba(245,179,1,.18)" stroke="${C.line}" stroke-width="2.5"/>` +
      `<line x1="${x + w}" y1="${y + s / 2}" x2="${x + w + t}" y2="${y + s / 2}" stroke="${C.dash}" stroke-width="2" stroke-dasharray="6 4"/>` +
      lab(x + w / 2, y + s + 22, h.dai) + lab(x + w / 2 - 20, y + s / 2 + 5, h.rong, 'end') + lab(x + w + t / 2, y + s / 2 - 8, h.cao, 'middle', C.dash), 'Hình ghép'); }
  function vuong_tron(h) { const s = 140, x = 90, y = 10;
    return svg(320, s + 45, `<rect x="${x}" y="${y}" width="${s}" height="${s}" fill="rgba(245,179,1,.30)" stroke="${C.line}" stroke-width="2.5"/><circle cx="${x + s / 2}" cy="${y + s / 2}" r="${s / 2}" fill="var(--card,#fff)" stroke="${C.line}" stroke-width="2.5"/>` +
      lab(x + s / 2, y + s + 22, h.canh), 'Hình vuông có hình tròn bên trong'); }
  function box(h, cube) { // hình hộp vẽ phối cảnh
    let a = cube ? 1 : n(h.dai), b = cube ? 1 : n(h.rong), c = cube ? 1 : n(h.cao);
    if (!(a > 0)) a = 3; if (!(b > 0)) b = 2; if (!(c > 0)) c = 2;
    const k = Math.min(150 / (a + b * .5), 110 / (c + b * .4)); let W = a * k, D = b * k * .5, Hh = c * k;
    if (cube) { W = 100; D = 46; Hh = 100; }
    const x = 70, y = 15 + D * .8, dx = D, dy = -D * .8;
    const f = `M${x} ${y}h${W}v${Hh}h${-W}Z`, top = `M${x} ${y}l${dx} ${dy}h${W}l${-dx} ${-dy}Z`, side = `M${x + W} ${y}l${dx} ${dy}v${Hh}l${-dx} ${-dy}Z`;
    let s = `<path d="${top}" fill="rgba(31,111,214,.18)" stroke="${C.line}" stroke-width="2.2"/><path d="${side}" fill="rgba(31,111,214,.26)" stroke="${C.line}" stroke-width="2.2"/><path d="${f}" ${P}/>`;
    s += `<path d="M${x} ${y + Hh}l${dx} ${dy}h${W}M${x + dx} ${y + Hh + dy}v${-Hh}" fill="none" stroke="${C.line}" stroke-width="1.5" stroke-dasharray="5 4"/>`;
    if (cube) s += lab(x + W / 2, y + Hh + 22, h.canh);
    else s += lab(x + W / 2, y + Hh + 22, h.dai) + lab(x + W + dx / 2 + 8, y + Hh + dy / 2 + 14, h.rong, 'start') + lab(x - 8, y + Hh / 2 + 5, h.cao, 'end');
    return svg(320, y + Hh + 40, s, cube ? 'Hình lập phương' : 'Hình hộp chữ nhật');
  }
  function khoiOne(A, ox, oy, s) { // A=[hàng, mỗi hàng, lớp]
    const [rows, cols, lay] = A, d = s * .5, out = [];
    for (let z = 0; z < lay; z++) for (let r = rows - 1; r >= 0; r--) for (let c = 0; c < cols; c++) {
      const x = ox + c * s + r * d, y = oy - z * s - r * d * .8;
      out.push(`<path d="M${x} ${y}l${d} ${-d * .8}h${s}l${-d} ${d * .8}Z" fill="#cfe0fb" stroke="${C.line}"/><path d="M${x + s} ${y}l${d} ${-d * .8}v${s}l${-d} ${d * .8}Z" fill="#9dbff2" stroke="${C.line}"/><rect x="${x}" y="${y}" width="${s}" height="${s}" fill="#e8f0fe" stroke="${C.line}"/>`); }
    return out.join(''); }
  function khoi(h) { const s = Math.min(26, 150 / (h.b + h.a * .5)); const oy = 30 + h.c * s + h.a * s * .4;
    return svg(320, oy + s + 10, khoiOne([h.a, h.b, h.c], 50, oy, s), 'Hình xếp bằng khối lập phương nhỏ'); }
  function khoi2(h) { const s = 18; const oy = 30 + 3 * s + 4 * s * .4;
    return svg(320, oy + s + 34, khoiOne(h.A, 10, oy, s) + khoiOne(h.B, 170, oy, s) + lab(60, oy + s + 26, 'Hình A') + lab(220, oy + s + 26, 'Hình B'), 'Hình A và hình B'); }
  function tru(h) { const cx = 160, rx = 60, ry = 18, top = 48, Hh = 110;
    return svg(320, top + Hh + ry + 40, `<path d="M${cx - rx} ${top}v${Hh}a${rx} ${ry} 0 0 0 ${2 * rx} 0v${-Hh}" ${P}/><ellipse cx="${cx}" cy="${top}" rx="${rx}" ry="${ry}" fill="rgba(31,111,214,.22)" stroke="${C.line}" stroke-width="2.5"/>` +
      `<line x1="${cx - rx}" y1="${top}" x2="${cx + rx}" y2="${top}" stroke="${C.dash}" stroke-width="2"/>` + lab(cx, top - ry - 4, 'd = ' + h.d, 'middle', C.dash) + lab(cx + rx + 8, top + Hh / 2, h.cao, 'start'), 'Hình trụ'); }
  function gap4(h) { const w = 200, hh = 140, x = 60, y = 15;
    return svg(320, hh + 55, `<rect x="${x}" y="${y}" width="${w}" height="${hh}" ${P}/><line x1="${x + w / 2}" y1="${y}" x2="${x + w / 2}" y2="${y + hh}" stroke="${C.dash}" stroke-width="2" stroke-dasharray="7 5"/><line x1="${x}" y1="${y + hh / 2}" x2="${x + w}" y2="${y + hh / 2}" stroke="${C.dash}" stroke-width="2" stroke-dasharray="7 5"/>` +
      lab(x + w / 2, y + hh + 22, h.dai) + lab(x + w + 8, y + hh / 2 + 5, h.rong, 'start') + lab(x + w / 4, y + hh / 4 + 5, 'gấp', 'middle', C.dash), 'Tấm bản đồ gấp đôi hai lần'); }
  const F = {hcn, vuong, tg, thang, tron, hcn_vuong, hcn_tg, vuong_tron, hop: h => box(h, false), lp: h => box(h, true), khoi, khoi2, tru, gap4};
  return h => { try { return F[h.k] ? `<figure class="hinhbox">${F[h.k](h)}<figcaption>Hình minh hoạ (không đúng tỉ lệ)</figcaption></figure>` : ''; } catch (e) { return ''; } };
})();
