"""
JavaScript Extraction Probes
============================================================================
Self-contained JavaScript functions evaluated inside the chart document. They
walk light and shadow roots and return raw chart dictionaries.

Features
--------
- Shadow-DOM-aware row extractor with video-link pairing.
- Two-pass row extraction: video anchors first, chart rows second.
- Shadow text collector used for chart detection and diagnostics.
- ES5-compatible code that avoids page globals.

Dependencies
------------
- Internal: none.
- External: none (plain JavaScript evaluated by Playwright).
- Downstream: extraction.dom.

Requirements
------------
- Python 3.10+
- A Chromium-based browser.

Notes
-----
- Keep the probes dependency-free: they are evaluated as function bodies, so
  they cannot import helpers from the Python package.
- The extractors return raw dictionaries; normalization happens later at the
  persistence boundary.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from __future__ import annotations


JS_EXTRACT_DOM = r"""
() => {
  const rows = [];
  const seen = new Set();
  const SKIP = new Set(['STYLE','SCRIPT','NOSCRIPT','TEMPLATE','LINK','META','HEAD']);
  const BLOCK_TITLES = new Set(['release date','release dates','last week','weekly views','weekly top songs','weekly top artists','top songs','top artists','views','rank','artist','track name','new','same','chart']);
  const DATE_RE = /^(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)\s+\d{1,2},\s*\d{4}$/i;
  const DATE_RE2 = /^\d{1,2}\/\d{1,2}\/\d{4}$/;
  function getText(el) {
    try {
      let s = el.innerText || '';
      if (s && s.trim()) return s.trim();
      let parts = [];
      for (const n of el.childNodes || []) {
        if (n.nodeType === 3) { const v = (n.nodeValue||'').trim(); if (v) parts.push(v); }
        else if (n.nodeType === 1 && !SKIP.has(n.tagName)) { const v = getText(n); if (v) parts.push(v); }
      }
      return parts.join('\n').trim();
    } catch(e) { return ''; }
  }
  function collectAll(root, out, depth) {
    if (!root || depth > 8) return;
    const els = root.querySelectorAll ? root.querySelectorAll('*') : [];
    for (const el of els) {
      out.push(el);
      if (el.shadowRoot) collectAll(el.shadowRoot, out, depth+1);
    }
  }
  function findVideoIdIn(el) {
    // Look for a video id on the element itself and on its descendants.
    try {
      const html = el.outerHTML || '';
      let m = html.match(/v=([A-Za-z0-9_-]{11})/) || html.match(/youtu\.be\/([A-Za-z0-9_-]{11})/) || html.match(/\/vi\/([A-Za-z0-9_-]{11})\//) || html.match(/videoId["'\s:=]+([A-Za-z0-9_-]{11})/) || html.match(/data-video-id=["']([A-Za-z0-9_-]{11})/) || html.match(/watch\/([A-Za-z0-9_-]{11})/);
      if (m) return m[1];
      // Inspect anchors and thumbnails, light and shadow.
      const stack = [el];
      let guard = 0;
      while (stack.length && guard < 200) {
        guard++;
        const cur = stack.pop();
        if (!cur) continue;
        if (cur.tagName === 'A') {
          const h = cur.getAttribute('href') || '';
          let mm = h.match(/v=([A-Za-z0-9_-]{11})/) || h.match(/youtu\.be\/([A-Za-z0-9_-]{11})/);
          if (mm) return mm[1];
        }
        if (cur.tagName === 'IMG') {
          const s = cur.getAttribute('src') || cur.getAttribute('data-src') || '';
          let mm = s.match(/\/vi\/([A-Za-z0-9_-]{11})\//);
          if (mm) return mm[1];
        }
        if (cur.shadowRoot) stack.push(cur.shadowRoot);
        if (cur.querySelectorAll) {
          for (const c of cur.querySelectorAll('a, img')) stack.push(c);
          for (const c of cur.querySelectorAll('*')) { if (c.shadowRoot) stack.push(c.shadowRoot); }
        }
      }
    } catch(e) {}
    return '';
  }
  function isViewsLine(l, rankVal) {
    const s = l.trim();
    // "12,345,678", "12.3M", "850K", "1.1B", "45.2M views".
    if (/^[\d]{1,3}(,[\d]{3})+$/.test(s)) return true;
    if (/^[\d]+(\.[\d]+)?\s*[KMB]\s*views?$/i.test(s)) return true;
    if (/^[\d,.]+\s*[KMB]?\s*views$/i.test(s)) return true;
    // Large bare integer: not a rank, not a year.
    if (/^\d{4,}$/.test(s)) {
      const n = parseInt(s, 10);
      if (n > 1000 && n < 1000000000 && String(n) !== String(rankVal)) return true;
    }
    return false;
  }
  function parseRowLines(rawLines, rankHint) {
    // Drop metadata lines: "Release date" plus its value, bare dates, headers.
    let lines = [];
    for (let i=0;i<rawLines.length;i++) {
      let l = rawLines[i].trim();
      if (!l) continue;
      const ll = l.toLowerCase();
      if (ll === 'release date' || ll === 'release dates') {
        // Skip the value line that follows the label.
        if (i+1 < rawLines.length && (DATE_RE.test(rawLines[i+1].trim()) || DATE_RE2.test(rawLines[i+1].trim()))) i++;
        continue;
      }
      if (DATE_RE.test(l) || DATE_RE2.test(l)) continue;
      if (ll === 'weekly top songs' || ll === 'weekly top artists' || ll === 'weekly views' || ll === 'top songs') continue;
      lines.push(l);
    }
    if (lines.length < 3) return null;
    // Rank: first standalone integer in 1..100.
    let rank = rankHint || '';
    for (const l of lines) { if (/^\d{1,3}$/.test(l)) { const n = parseInt(l,10); if (n>=1 && n<=100) { rank = n; break; } } }
    // Views: the first line that parses as a view count.
    let viewsRaw = '';
    for (const l of lines) { if (isViewsLine(l, rank)) { viewsRaw = l; break; } }
    // Movement: NEW, arrows, "Same", "Up 2", "Down 1".
    let growth = '';
    for (const l of lines) {
      const ll = l.toLowerCase();
      if (/^new$/i.test(l) || /^[↑▲▼↓]\s*\d+/.test(l) || /^(up|down)\s*\d+/i.test(l) || /^same$/i.test(l) || /^[+-]\d+$/.test(l)) { growth = l; break; }
    }
    // Periods: "3 weeks", "1 week", "12 weeks on chart".
    let periods = '';
    for (const l of lines) { const m = l.match(/^(\d+)\s*(weeks?|periods?)/i); if (m) { periods = m[1]; break; } }
    // Previous rank: "Last week 5", "Prev 5", "Last 5".
    let prevRank = '';
    for (const l of lines) { const m = l.match(/(?:last week|prev(?:ious)?(?: rank)?|last)\s*:?\s*(\d{1,3})/i); if (m) { prevRank = m[1]; break; } }
    // Title and artist: everything that is not a metric or a movement label.
    let cands = lines.filter(l => l !== String(rank) && l !== viewsRaw && l !== growth && l !== prevRank && !/^(\d+)\s*(weeks?|periods?)/i.test(l) && !/(?:last week|prev)/i.test(l) && !/^\d{1,3}$/.test(l));
    cands = cands.filter(l => l.length > 1);
    if (cands.length < 2) return null;
    let title = cands[0] || '';
    let artist = cands[1] || '';
    // Reject rows whose "title" is really a header or a date.
    if (BLOCK_TITLES.has(title.toLowerCase().trim())) return null;
    if (DATE_RE.test(title) || DATE_RE.test(artist)) return null;
    if (/^\d+$/.test(artist) && artist.length <= 3) return null;
    return {Rank: rank, 'Track Name': title, 'Artist Names': artist, Views: viewsRaw, 'Views Raw': viewsRaw, Growth: growth, 'Previous Rank': prevRank, 'Periods on Chart': periods};
  }
  const allEls = [];
  collectAll(document, allEls, 0);
  // Pass 1: anchors carrying a video id, resolved through the nearest container.
  for (const el of allEls) {
    if (el.tagName !== 'A') continue;
    const href = el.getAttribute('href') || '';
    let m = href.match(/v=([A-Za-z0-9_-]{11})/) || href.match(/youtu\.be\/([A-Za-z0-9_-]{11})/);
    let vid = m ? m[1] : '';
    if (!vid) {
      // The anchor may be href-less; the thumbnail in its container still holds the id.
      let container = el;
      for (let i=0;i<4;i++) { let p = container.parentNode; if (!p || p === document) break; if (p.nodeType===11) { container = p.host || container; continue; } container = p; }
      vid = findVideoIdIn(container);
    }
    if (!vid) continue;
    if (seen.has(vid)) continue;
    seen.add(vid);
    let container = el;
    for (let i=0;i<6;i++) {
      let p = container.parentNode;
      if (!p || p === document) break;
      if (p.nodeType === 11) { container = p.host || container; continue; }
      container = p;
      const txt = getText(container);
      if (txt && txt.split('\n').length >= 2 && txt.length > 20) break;
    }
    let text = getText(container) || getText(el);
    if (text.length > 1200) { text = getText(el); }
    let lines = text.split('\n').map(s=>s.trim()).filter(Boolean);
    let parsed = parseRowLines(lines, '');
    if (!parsed) continue;
    // aria-label is usually "Title - Artist" and beats the text heuristic.
    let aria = (el.getAttribute('aria-label') || '').trim();
    if (aria && aria.length > 2 && !BLOCK_TITLES.has(aria.toLowerCase())) {
      let parts = aria.split(' - ');
      if (parts.length >= 2) { parsed['Track Name'] = parts[0].trim(); parsed['Artist Names'] = parts.slice(1).join(' - ').trim(); }
      else if (parsed['Track Name'] === 'Release date') parsed['Track Name'] = aria;
    }
    parsed['YouTube URL'] = 'https://www.youtube.com/watch?v=' + vid;
    parsed['videoId'] = vid;
    rows.push(parsed);
  }
  // NOTE: an earlier revision returned early once pass 1 produced >= 20 rows,
  // which skipped pass 2 entirely. Pass 1 only sees anchors that expose a video
  // id, while Charts renders most rows as ytmc-chart-row containers that only
  // pass 2 parses. Both passes now always run and are merged below.
  // Pass 2: Polymer row containers, innermost only.
  for (const el of allEls) {
    const tag = (el.tagName||'').toLowerCase();
    const cls = (el.className||'').toString().toLowerCase();
    const isRow = tag === 'ytmc-chart-row' || tag === 'ytmc-v2-chart-row' || tag === 'ytmc-chart-item' || tag.includes('chart-row') || (tag.includes('chart') && tag.includes('row')) || el.getAttribute('role')==='row' || (cls.includes('chart-row'));
    if (!isRow) continue;
    // Skip parents that contain another row: each row must be counted once.
    let hasRowChild = false;
    try {
      for (const c of el.querySelectorAll('*')) {
        const ct = (c.tagName||'').toLowerCase();
        if (ct === 'ytmc-chart-row' || ct === 'ytmc-v2-chart-row' || ct.includes('chart-row')) { hasRowChild = true; break; }
        if (c.shadowRoot) {
          for (const sc of c.shadowRoot.querySelectorAll('*')) { const sct=(sc.tagName||'').toLowerCase(); if (sct.includes('chart-row')) { hasRowChild=true; break; } }
          if (hasRowChild) break;
        }
      }
    } catch(e) {}
    if (hasRowChild) continue;
    // Rows inside a detail/expand panel are metadata, not chart positions.
    let anc = el.parentNode;
    let inDetail = false;
    for (let i=0;i<5 && anc;i++) {
      const ac = ((anc.className||'').toString().toLowerCase() || '') + ' ' + ((anc.tagName||'').toLowerCase() || '');
      if (ac.includes('detail') || ac.includes('expand') || ac.includes('info-panel')) { inDetail = true; break; }
      anc = anc.parentNode; if (anc && anc.nodeType===11) anc = anc.host;
    }
    if (inDetail) continue;
    const txt = getText(el);
    if (!txt || txt.length < 15 || txt.length > 1200) continue;
    const lines = txt.split('\n').map(s=>s.trim()).filter(Boolean);
    if (lines.length < 3) continue;
    let parsed = parseRowLines(lines, '');
    if (!parsed) continue;
    // Resolve the video id from inside the row.
    let vid = findVideoIdIn(el);
    if (vid) { parsed['YouTube URL'] = 'https://www.youtube.com/watch?v=' + vid; parsed['videoId'] = vid; }
    const key = (parsed['Track Name']||'').toLowerCase() + '|' + (parsed['Artist Names']||'').toLowerCase();
    if (seen.has(key)) continue;
    seen.add(key);
    rows.push(parsed);
  }
  // Merge both passes. Rows with a video id win over label-only duplicates.
  const dedAll = new Map();
  for (const r of rows) {
    const vid = r['videoId'] || '';
    const k = vid ? ('vid:' + vid) : (('t:' + (r['Track Name']||'').toLowerCase()) + '|a:' + (r['Artist Names']||'').toLowerCase());
    if (!dedAll.has(k)) {
      dedAll.set(k, r);
    } else {
      const existing = dedAll.get(k);
      if (!existing['videoId'] && vid) {
        dedAll.set(k, r);
      }
    }
  }
  let finalOut = Array.from(dedAll.values());
  finalOut.sort((a,b)=> (a.Rank||999)-(b.Rank||999));
  return finalOut;
}
"""

JS_SHADOW_TEXT = """() => {
    let out = [];
    const SKIP = new Set(['STYLE','SCRIPT','NOSCRIPT','TEMPLATE','LINK','META','HEAD']);
    function walk(root) {
        if (!root) return;
        try {
            const iter = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
                acceptNode: (n) => {
                    const p = n.parentElement;
                    if (!p) return NodeFilter.FILTER_REJECT;
                    if (SKIP.has(p.tagName)) return NodeFilter.FILTER_REJECT;
                    return NodeFilter.FILTER_ACCEPT;
                }
            }, false);
            let n;
            while (n = iter.nextNode()) {
                const v = (n.nodeValue || '').trim();
                if (v && v.length < 500) out.push(v);
            }
        } catch(e) {}
        const els = root.querySelectorAll ? root.querySelectorAll('*') : [];
        for (const el of els) {
            if (el.shadowRoot) walk(el.shadowRoot);
        }
        if (root === document && document.documentElement && document.documentElement.shadowRoot) {
            walk(document.documentElement.shadowRoot);
        }
    }
    walk(document);
    return out.join('\\n');
}"""

