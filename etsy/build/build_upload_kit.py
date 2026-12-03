"""Build the Etsy Upload Kit page from the repo's listing.json files."""
import base64, html, io, json
from pathlib import Path
from PIL import Image

REPO = Path("/home/user/gymzup-media/etsy/products")
OUT = Path("/tmp/claude-0/-home-user-gymzup-media/93209160-192d-5fc7-ba6f-c0c0cbe5da06/scratchpad/upload-kit.html")
ORDER = [
    ("host-command-center", "ready", "Concurrence 9lila w prix 3ali. Uploadih howa lwl."),
    ("str-cleaning-checklist", "ready", "Rkhis w kayjib awel mabi3at. Mzyan m3a spreadsheet."),
    ("coastal-welcome-book", "canva", "Design mtmyyez. Khasso Canva template link."),
    ("str-host-signs", "canva", "Khasso Canva template link."),
    ("vacation-rental-welcome-book", "canva", "Version neutre. Khassha Canva template link."),
    ("host-starter-bundle", "canva", "Uploadih mlli ykounou liens dyal welcome book w signs wajdin."),
]


def thumb(p):
    im = Image.open(p).convert("RGB")
    im.thumbnail((520, 390))
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=78)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


cards = []
for i, (slug, status, note) in enumerate(ORDER, start=1):
    d = json.loads((REPO / slug / "listing.json").read_text())
    img = thumb(REPO / slug / d["images"][0])
    tags = ", ".join(d["tags"])
    files = "".join(f"<li><code>{html.escape(f)}</code>{' <span class=\"todo\">ba9i</span>' if 'Canva-Template' in f else ''}</li>" for f in d["files"])
    chip = '<span class="chip ok">Wajed l l-upload</span>' if status == "ready" else '<span class="chip wait">Khasso Canva link</span>'
    cards.append(f"""
<article class="card" id="p{i}">
  <div class="top">
    <img src="{img}" alt="" width="260" height="195">
    <div class="meta">
      <div class="row"><span class="step">{i}</span>{chip}</div>
      <h2>{html.escape(slug.replace('-', ' ').title())}</h2>
      <p class="note">{html.escape(note)}</p>
      <div class="price">${d['price']:.2f}</div>
      <label class="done"><input type="checkbox" id="done-{slug}" data-key="{slug}"> Uploaditou</label>
    </div>
  </div>
  <div class="field"><div class="lbl">Title <span class="n">{len(d['title'])}/140</span></div>
    <div class="box"><span class="txt">{html.escape(d['title'])}</span><button type="button" class="copy">Copy</button></div></div>
  <div class="field"><div class="lbl">Tags <span class="n">13/13</span></div>
    <div class="box"><span class="txt">{html.escape(tags)}</span><button type="button" class="copy">Copy</button></div>
    <p class="hint">F Etsy, lsse9hom w cliqui Add. Etsy kat9semhom b l-virgule.</p></div>
  <details class="field"><summary class="lbl">Description</summary>
    <div class="box tall"><pre class="txt">{html.escape(d['description'])}</pre><button type="button" class="copy">Copy</button></div></details>
  <div class="field"><div class="lbl">Fichiers (f dossier <code>etsy/products/{slug}/</code>)</div><ul class="files">{files}</ul>
    <p class="hint">Tsawer: dossier <code>listing/</code>, b tartib 01, 02, 03...</p></div>
</article>""")

page = f"""<title>NESTLYHOST Upload Kit</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=DM+Sans:wght@400;500;700&display=swap">
<style>
/* Layout: one column of product cards in upload order, settings cheat-sheet up top; host-brand navy, coral and sea-glass */
:root {{
  --bg: #f7f2ea; --surface: #ffffff; --ink: #14324a; --muted: #5a6e7c; --line: #e4dccd;
  --coral: #d9583a; --sea: #2f8796; --ok: #2f7d5b; --ok-bg: #e2f2ea; --wait: #9a5b00; --wait-bg: #fbeed3; --code: #f1ebe0;
  --display: "Fraunces", Georgia, serif; --body: "DM Sans", system-ui, sans-serif;
}}
@media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]) {{
  --bg: #0f1d27; --surface: #172a37; --ink: #e8eef2; --muted: #9fb2bf; --line: #2a4152;
  --coral: #f08a6c; --sea: #6cc3cf; --ok: #7fd3a8; --ok-bg: #173a2c; --wait: #f2c46d; --wait-bg: #3a2c12; --code: #1f3545; color-scheme: dark; }} }}
:root[data-theme="dark"] {{
  --bg: #0f1d27; --surface: #172a37; --ink: #e8eef2; --muted: #9fb2bf; --line: #2a4152;
  --coral: #f08a6c; --sea: #6cc3cf; --ok: #7fd3a8; --ok-bg: #173a2c; --wait: #f2c46d; --wait-bg: #3a2c12; --code: #1f3545; color-scheme: dark; }}
body {{ background: var(--bg); color: var(--ink); font-family: var(--body); font-size: 15px; line-height: 1.55; }}
.wrap {{ max-width: 880px; margin: 0 auto; padding-block: 32px 64px; padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); display: grid; gap: 22px; }}
h1, h2 {{ font-family: var(--display); font-weight: 600; margin: 0; line-height: 1.1; text-wrap: balance; }}
h1 {{ font-size: clamp(1.8rem, 5vw, 2.5rem); }}
h2 {{ font-size: 1.35rem; }}
p {{ margin: 0; }}
code {{ background: var(--code); padding: 1px 6px; border-radius: 4px; font-size: .88em; }}
.lead {{ color: var(--muted); max-width: 62ch; }}
.progress {{ font-weight: 700; color: var(--sea); }}
.settings {{ background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 18px 20px; display: grid; gap: 10px; }}
.settings h3 {{ margin: 0; font-size: .8rem; letter-spacing: .14em; text-transform: uppercase; color: var(--coral); }}
.settings dl {{ display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 6px 16px; margin: 0; }}
.settings dt {{ color: var(--muted); }} .settings dd {{ margin: 0; font-weight: 700; }}
@media (max-width: 560px) {{ .settings dl {{ grid-template-columns: minmax(0, 1fr); }} .settings dd {{ margin-bottom: 6px; }} }}
.card {{ background: var(--surface); border: 1px solid var(--line); border-radius: 14px; padding: 18px; display: grid; gap: 14px; }}
.top {{ display: flex; gap: 18px; flex-wrap: wrap; }}
.top img {{ width: 260px; height: auto; border-radius: 8px; border: 1px solid var(--line); flex: none; max-width: 100%; }}
.meta {{ display: grid; gap: 6px; align-content: start; min-width: 0; flex: 1 1 240px; }}
.row {{ display: flex; gap: 10px; align-items: center; }}
.step {{ width: 28px; height: 28px; border-radius: 50%; background: var(--ink); color: var(--bg); display: grid; place-items: center; font-weight: 700; font-size: .85rem; }}
.chip {{ font-size: .78rem; font-weight: 700; padding: 3px 10px; border-radius: 99px; }}
.chip.ok {{ background: var(--ok-bg); color: var(--ok); }} .chip.wait {{ background: var(--wait-bg); color: var(--wait); }}
.note {{ color: var(--muted); }}
.price {{ font-family: var(--display); font-size: 1.5rem; color: var(--coral); font-variant-numeric: tabular-nums; }}
.done {{ display: inline-flex; gap: 8px; align-items: center; font-weight: 700; cursor: pointer; }}
.done input {{ width: 18px; height: 18px; accent-color: var(--sea); }}
.card.is-done {{ opacity: .6; }}
.field {{ display: grid; gap: 6px; min-width: 0; }}
.lbl {{ font-size: .78rem; letter-spacing: .12em; text-transform: uppercase; font-weight: 700; color: var(--muted); cursor: default; }}
summary.lbl {{ cursor: pointer; }}
.lbl .n {{ letter-spacing: 0; color: var(--sea); margin-left: 6px; font-variant-numeric: tabular-nums; }}
.box {{ display: flex; gap: 10px; align-items: flex-start; background: var(--bg); border: 1px solid var(--line); border-radius: 8px; padding: 10px 12px; min-width: 0; }}
.box .txt {{ flex: 1; min-width: 0; overflow-wrap: anywhere; }}
.box.tall pre {{ margin: 0; white-space: pre-wrap; font-family: var(--body); font-size: .9rem; max-height: 320px; overflow: auto; }}
.copy {{ flex: none; font: inherit; font-size: .85rem; font-weight: 700; background: var(--ink); color: var(--bg); border: 0; border-radius: 6px; padding: 6px 12px; cursor: pointer; }}
.copy.copied {{ background: var(--ok); }}
.copy:focus-visible, .done input:focus-visible, summary:focus-visible {{ outline: 2px solid var(--sea); outline-offset: 2px; }}
.hint {{ font-size: .85rem; color: var(--muted); }}
.files {{ margin: 0; padding-left: 1.2em; display: grid; gap: 4px; }}
.todo {{ font-size: .75rem; font-weight: 700; color: var(--wait); background: var(--wait-bg); padding: 1px 8px; border-radius: 99px; margin-left: 6px; }}
</style>
<div class="wrap">
  <header style="display:grid;gap:10px">
    <h1>NESTLYHOST Upload Kit</h1>
    <p class="lead">Kol produit b tartib dyal l-upload. Cliqui <b>Copy</b> w lsse9 f Etsy (Shop Manager → Listings → Add a listing). Ticki "Uploaditou" mlli tkemmel.</p>
    <p class="progress" id="progress">0 / {len(ORDER)} uploadin</p>
  </header>
  <section class="settings">
    <h3>Nfs l-paramètres l kol listing</h3>
    <dl>
      <dt>Type</dt><dd>Digital files</dd>
      <dt>Who made it?</dt><dd>I did</dd>
      <dt>What is it?</dt><dd>A finished product</dd>
      <dt>When was it made?</dt><dd>Made to order</dd>
      <dt>AI (Etsy kat-sewlek)</dt><dd>Ah: designed with the help of AI tools</dd>
      <dt>Category</dt><dd>Kteb "template" wla "planner" w khtar l-a9rab</dd>
      <dt>Quantity</dt><dd>999</dd>
      <dt>Renewal</dt><dd>Automatic</dd>
    </dl>
  </section>
  {''.join(cards)}
</div>
<script>
(function () {{
  document.querySelectorAll(".copy").forEach(function (b) {{
    b.addEventListener("click", function () {{
      var t = b.parentElement.querySelector(".txt");
      var text = t.textContent;
      var ok = function () {{ b.textContent = "Copied"; b.classList.add("copied"); setTimeout(function () {{ b.textContent = "Copy"; b.classList.remove("copied"); }}, 1500); }};
      var fallback = function () {{ var r = document.createRange(); r.selectNodeContents(t); var s = window.getSelection(); s.removeAllRanges(); s.addRange(r); b.textContent = "Selected, Ctrl+C"; }};
      try {{ navigator.clipboard.writeText(text).then(ok, fallback); }} catch (e) {{ fallback(); }}
    }});
  }});
  var KEY = "nestlyhost-upload-kit", saved = {{}};
  try {{ saved = JSON.parse(localStorage.getItem(KEY) || "{{}}") || {{}}; }} catch (e) {{}}
  var boxes = Array.prototype.slice.call(document.querySelectorAll(".done input"));
  function update() {{
    var n = 0;
    boxes.forEach(function (x) {{ x.closest(".card").classList.toggle("is-done", x.checked); if (x.checked) n++; }});
    document.getElementById("progress").textContent = n + " / " + boxes.length + " uploadin";
  }}
  boxes.forEach(function (x) {{
    x.checked = !!saved[x.dataset.key];
    x.addEventListener("change", function () {{ saved[x.dataset.key] = x.checked; try {{ localStorage.setItem(KEY, JSON.stringify(saved)); }} catch (e) {{}} update(); }});
  }});
  update();
}})();
</script>
"""
OUT.write_text(page)
print(OUT, len(page) // 1024, "KB")
