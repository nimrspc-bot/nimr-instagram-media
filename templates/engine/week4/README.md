# Week 4 engine (13–19 Dec 2026)
- `props.js`: realistic three.js prop library (desk woods/marble, invoices, stamp, phone, calculator, Omani coffee + dates, folders, coins, gold bar, key, Omani silver tray with eight-point-star engraving, mandoos chest).
- `stills.js` + `mkbg.py`: 12 still scenes rendered as clean backgrounds (1080x1350 posts, 1080x1920 stories); `week4.py` / `stories4.py` compose the HTML overlays; `shot.js` screenshots (`node shot.js jobs.json`).
- Reels: `r09.js` (silver-tray VAT challenge), `r10.js` (mandoos – bad debts mistake), `r11.js` (invoices over Sharqiyah dunes → bar chart). Build with `python3 build_rNN.py`, render `node rec.js rNN.html <secs> out.mp4 30`, then mux the generated wav.
- Paths assume /home/claude/w4 working dir, /home/claude/fonts/node_modules (three, puppeteer-core, @fontsource cairo+montserrat) and /home/claude/w1/assets.
