const SHURA_CROP = (() => {
  const css = (el, s) => { el.setAttribute('style', s); return el; };
  const mk = (tag, s, txt) => { const e = document.createElement(tag); if (s) css(e, s); if (txt) e.textContent = txt; return e; };
  const rr = (c, x, y, w, h, r) => { c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r); c.arcTo(x + w, y + h, x, y + h, r); c.arcTo(x, y + h, x, y, r); c.arcTo(x, y, x + w, y, r); c.closePath(); };
  return {
    // Portrait 3:4 crop, the shape of the therapist cards on the website. Returns a 600 x 800 JPEG data URL, or null if cancelled.
    open: (src, opts) => new Promise((resolve) => {
      opts = opts || {}; const R = opts.ratio || (4 / 3); const OW = opts.width || 600; const OH = Math.round(OW * R);
      const VW = Math.max(180, Math.min(270, window.innerWidth - 90)); const VH = Math.round(VW * R);
      const im = new Image();
      im.onerror = () => resolve(null);
      im.onload = () => {
        let rot = 0, zoom = 1, ox = 0, oy = 0, pic = im;
        const back = document.activeElement;
        const wrap = mk('div', 'position:fixed;inset:0;z-index:2147483000;background:rgba(0,22,78,.6);display:flex;align-items:center;justify-content:center;padding:16px;font-family:\'Instrument Sans\',system-ui,sans-serif;overflow:auto');
        wrap.setAttribute('data-shura-ui', '1');
        const card = mk('div', 'width:' + (VW + 310) + 'px;max-width:100%;background:#FFFFFF;color:#181C20;border-radius:28px;padding:24px;display:flex;flex-wrap:wrap;gap:20px;box-shadow:0 20px 60px rgba(0,22,78,.35)');
        card.setAttribute('role', 'dialog'); card.setAttribute('aria-modal', 'true'); card.setAttribute('aria-labelledby', 'shura-crop-t');
        const left = mk('div', 'display:flex;flex-direction:column;gap:10px;align-items:center');
        const cv = mk('canvas', 'width:' + VW + 'px;height:' + VH + 'px;border-radius:16px;background:#F1F4F9;cursor:grab;touch-action:none');
        const dpr = window.devicePixelRatio || 1; cv.width = Math.round(VW * dpr); cv.height = Math.round(VH * dpr); cv.tabIndex = 0; cv.setAttribute('role', 'img'); cv.setAttribute('aria-label', 'Crop area, portrait 3 by 4. Use arrow keys to move and plus or minus to zoom.');
        const size = mk('span', 'font-size:12px;color:#444652', 'Portrait 3:4 · saved at ' + OW + ' × ' + OH);
        left.append(cv, size);
        const right = mk('div', 'flex:1 1 170px;min-width:170px;display:flex;flex-direction:column;gap:12px');
        const h = mk('h2', 'margin:0;font-family:\'Wix Madefor Display\',system-ui,sans-serif;font-size:22px;line-height:1.25;font-weight:700', opts.title || 'Crop the photo'); h.id = 'shura-crop-t';
        const p = mk('p', 'margin:0;font-size:14px;line-height:1.55;color:#444652', 'This is the shape of the therapist cards on the website. Drag to place the face in the upper third, and zoom so the head and shoulders fill the frame.');
        const zl = mk('label', 'display:flex;flex-direction:column;gap:6px;font-size:13px;font-weight:600', 'Zoom');
        const zr = mk('input', 'width:100%;accent-color:#143C9E'); zr.type = 'range'; zr.min = '1'; zr.max = '4'; zr.step = '0.01'; zr.value = '1'; zl.appendChild(zr);
        const bR = mk('button', 'cursor:pointer;align-self:flex-start;padding:9px 16px;border-radius:9999px;border:1px solid #C4C5D4;background:#FFFFFF;color:#002677;font-size:14px;font-weight:600', 'Rotate ↻'); bR.type = 'button';
        const prevLab = mk('span', 'font-size:12px;font-weight:700;letter-spacing:.8px;text-transform:uppercase;color:#8F485C', 'Card preview');
        const prev = mk('canvas', 'width:72px;height:' + Math.round(72 * R) + 'px;border-radius:10px;border:1.5px dashed #8E95E8;padding:3px;background:#FFFFFF'); prev.width = 144; prev.height = Math.round(144 * R);
        const row = mk('div', 'display:flex;gap:8px;flex-wrap:wrap;margin-top:auto');
        const bC = mk('button', 'cursor:pointer;padding:10px 18px;border-radius:9999px;border:1px solid #C4C5D4;background:#FFFFFF;color:#002677;font-size:15px;font-weight:600', 'Cancel'); bC.type = 'button';
        const bS = mk('button', 'cursor:pointer;padding:10px 18px;border-radius:9999px;border:0;background:#002677;color:#FFFFFF;font-size:15px;font-weight:600', 'Save photo'); bS.type = 'button';
        row.append(bC, bS); right.append(h, p, zl, bR, prevLab, prev, row);
        card.append(left, right); wrap.appendChild(card); document.body.appendChild(wrap);
        const ctx = cv.getContext('2d'), pctx = prev.getContext('2d');
        const dims = () => { const w = pic.width, hh = pic.height; const base = Math.max(VW / w, VH / hh); return { w, h: hh, s: base * zoom }; };
        const clamp = () => { const d = dims(); const mx = Math.max(0, (d.w * d.s - VW) / 2), my = Math.max(0, (d.h * d.s - VH) / 2); ox = Math.max(-mx, Math.min(mx, ox)); oy = Math.max(-my, Math.min(my, oy)); };
        const paint = (c, cw, ch, guide) => { const d = dims(); const k = cw / VW; c.clearRect(0, 0, cw, ch); c.fillStyle = '#FFFFFF'; c.fillRect(0, 0, cw, ch); c.drawImage(pic, (VW / 2 - d.w * d.s / 2 + ox) * k, (VH / 2 - d.h * d.s / 2 + oy) * k, d.w * d.s * k, d.h * d.s * k);
          if (guide) { c.save(); c.strokeStyle = 'rgba(255,255,255,.75)'; c.lineWidth = 1 * dpr; c.setLineDash([4 * dpr, 4 * dpr]); for (let i = 1; i < 3; i++) { c.beginPath(); c.moveTo(cw * i / 3, 0); c.lineTo(cw * i / 3, ch); c.stroke(); c.beginPath(); c.moveTo(0, ch * i / 3); c.lineTo(cw, ch * i / 3); c.stroke(); } c.setLineDash([]); c.strokeStyle = '#FFFFFF'; c.lineWidth = 2 * dpr; c.beginPath(); rr(c, 1 * dpr, 1 * dpr, cw - 2 * dpr, ch - 2 * dpr, 14 * dpr); c.stroke(); c.restore(); } };
        const draw = () => { clamp(); paint(ctx, cv.width, cv.height, true); paint(pctx, prev.width, prev.height, false); };
        const rotate = () => { rot = (rot + 90) % 360; const c = document.createElement('canvas'); const w = im.width, hh = im.height; const side = rot % 180 !== 0; c.width = side ? hh : w; c.height = side ? w : hh; const x = c.getContext('2d'); x.translate(c.width / 2, c.height / 2); x.rotate(rot * Math.PI / 180); x.drawImage(im, -w / 2, -hh / 2); pic = c; ox = 0; oy = 0; draw(); };
        let drag = null;
        cv.addEventListener('pointerdown', (e) => { drag = { x: e.clientX, y: e.clientY, ox, oy }; cv.setPointerCapture(e.pointerId); cv.style.cursor = 'grabbing'; });
        cv.addEventListener('pointermove', (e) => { if (!drag) return; ox = drag.ox + (e.clientX - drag.x); oy = drag.oy + (e.clientY - drag.y); draw(); });
        const up = () => { drag = null; cv.style.cursor = 'grab'; };
        cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up);
        const setZoom = (z) => { zoom = Math.max(1, Math.min(4, z)); zr.value = String(zoom); draw(); };
        cv.addEventListener('wheel', (e) => { e.preventDefault(); setZoom(zoom * (e.deltaY < 0 ? 1.06 : 1 / 1.06)); }, { passive: false });
        zr.addEventListener('input', () => setZoom(parseFloat(zr.value)));
        const done = (val) => { document.removeEventListener('keydown', key, true); wrap.remove(); try { back && back.focus && back.focus(); } catch (e) {} resolve(val); };
        const key = (e) => {
          if (e.key === 'Escape') { e.preventDefault(); return done(null); }
          if (e.key === 'Tab') { const f = [cv, zr, bR, bC, bS]; const i = f.indexOf(document.activeElement); if (e.shiftKey && i <= 0) { e.preventDefault(); bS.focus(); } else if (!e.shiftKey && i === f.length - 1) { e.preventDefault(); cv.focus(); } return; }
          if (document.activeElement !== cv) return;
          const st = e.shiftKey ? 20 : 6;
          if (e.key === 'ArrowLeft') ox -= st; else if (e.key === 'ArrowRight') ox += st; else if (e.key === 'ArrowUp') oy -= st; else if (e.key === 'ArrowDown') oy += st; else if (e.key === '+' || e.key === '=') return setZoom(zoom * 1.08); else if (e.key === '-') return setZoom(zoom / 1.08); else return;
          e.preventDefault(); draw();
        };
        document.addEventListener('keydown', key, true);
        bR.addEventListener('click', rotate); bC.addEventListener('click', () => done(null));
        bS.addEventListener('click', () => { const c = document.createElement('canvas'); c.width = OW; c.height = OH; paint(c.getContext('2d'), OW, OH, false); done(c.toDataURL('image/jpeg', 0.86)); });
        wrap.addEventListener('click', (e) => { if (e.target === wrap) done(null); });
        draw(); cv.focus();
      };
      im.src = src;
    })
  };
})();

