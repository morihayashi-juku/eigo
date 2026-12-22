/* 英語 教材棚 — 全ページ共通のドロワーメニュー（12/22）
   使い方：<script src="assets/drawer.js" data-base="" data-here="home" defer></script>
     data-base … サイトの一番上（index.html のある所）への相対パス。flash/ や timer/ からは "../"
     data-here … 今のページの id（下の ITEMS の id）。教材棚の中では drawerSetHere(id) で変える
   ページに [data-drawer-open] のボタンがあれば、それで開く（なければ左上に丸いボタンを出す）。 */
(function () {
  "use strict";
  const me = document.currentScript;
  const base = (me && me.dataset.base) || "";
  let here = (me && me.dataset.here) || "";

  const ICON = {
    home: '<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/>',
    ao: '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/>',
    chu3: '<rect x="3" y="5" width="14" height="16" rx="2"/><path d="M7 3h12a2 2 0 0 1 2 2v12"/>',
    flash: '<rect x="3" y="5" width="18" height="13" rx="2"/><path d="M8 21h8M10 9.5l4 2.5-4 2.5z"/>',
    timer: '<circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2M9 2h6"/>',
    card: '<rect x="3" y="6" width="18" height="12" rx="2"/><path d="M7 10h4M7 14h10"/>',
    old: '<path d="M4 19V5a1 1 0 0 1 1-1h5l2 2h7a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1z"/>',
    board: '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
  };
  const GROUPS = [
    {items: [{id: "home", label: "ホーム", href: "#home", icon: "home"}]},
    {title: "英単語（回転式）", items: [
      {id: "tango-ao", label: "青（中1・中2）のプリント", href: "#tango/ao", icon: "ao"},
      {id: "tango-chu3", label: "中3（青＋緑＋熟語）", href: "#tango/chu3", icon: "chu3"},
      {id: "card", label: "基本単語カード", href: "pdf/tango_ao_kihon_card.pdf", icon: "card", note: "途中から入った子に"},
    ]},
    {title: "授業で使う", items: [
      {id: "flash", label: "フラッシュ", href: "flash/", icon: "flash"},
      {id: "timer", label: "タイマー", href: "timer/", icon: "timer"},
    ]},
    {title: "これまでの中1の教材", items: [
      {id: "futari", label: "2人", href: "#futari", icon: "old"},
      {id: "hitori", label: "新しく入った子", href: "#hitori", icon: "old"},
      {id: "tangen", label: "単元別", href: "#tangen", icon: "old"},
    ]},
    {items: [{id: "board", label: "進度ボード", href: "https://morihayashi-juku.github.io/kiroku/shindo/", icon: "board", ext: true}]},
  ];
  // "#…" は教材棚（index.html）の画面。ほかのページからは base を付けて飛ぶ
  const url = it => it.ext ? it.href : it.href.startsWith("#") ? (base || "./") + it.href : base + it.href;

  const css = `
.dw-btn{display:inline-flex;align-items:center;gap:6px;border:1px solid rgba(255,255,255,.28);background:rgba(255,255,255,.08);color:#fff;
  border-radius:10px;padding:6px 12px;font:inherit;font-weight:700;font-size:.92rem;cursor:pointer;line-height:1.2}
.dw-btn svg{width:20px;height:20px}
.dw-btn.float{position:fixed;left:max(12px,env(safe-area-inset-left));top:max(12px,env(safe-area-inset-top));z-index:40;background:#18212d}
.dw-back{position:fixed;inset:0;background:rgba(8,12,18,.5);z-index:90;opacity:0;pointer-events:none;transition:opacity .2s}
.dw{position:fixed;top:0;bottom:0;left:0;width:min(320px,86vw);z-index:91;background:#18212d;color:#e7ecf2;
  transform:translateX(-102%);transition:transform .22s ease;display:flex;flex-direction:column;
  padding:max(14px,env(safe-area-inset-top)) 12px max(14px,env(safe-area-inset-bottom)) max(12px,env(safe-area-inset-left));
  font-family:"Zen Kaku Gothic New","Hiragino Sans","Yu Gothic",sans-serif;box-shadow:4px 0 24px rgba(0,0,0,.35);overflow-y:auto}
.dw.on{transform:none} .dw-back.on{opacity:1;pointer-events:auto}
.dw-head{display:flex;align-items:center;gap:8px;padding:2px 6px 12px;border-bottom:1px solid #2d3746;margin-bottom:6px}
.dw-head b{flex:1;font-family:"Zen Maru Gothic","Hiragino Maru Gothic ProN",sans-serif;font-weight:900;font-size:1.15rem}
.dw-x{border:0;background:none;color:#9aa6b5;font-size:1.4rem;line-height:1;padding:4px 8px;cursor:pointer;border-radius:8px}
.dw h3{font-size:.75rem;color:#8b97a8;font-weight:700;margin:14px 8px 4px;letter-spacing:.04em}
.dw a{display:flex;align-items:center;gap:12px;text-decoration:none;color:inherit;padding:10px 10px;border-radius:10px;font-weight:700;font-size:1rem}
.dw a:hover{background:#222b37}
.dw a[aria-current="page"]{background:#2a3a52;color:#fff;box-shadow:inset 3px 0 0 #f59e6b}
.dw a svg{width:22px;height:22px;flex:none;stroke:#9fb3cc}
.dw a small{display:block;font-weight:400;font-size:.75rem;color:#8b97a8}
.dw a .ex{margin-left:auto;font-size:.8rem;color:#8b97a8}
.dw hr{border:0;border-top:1px solid #2d3746;margin:10px 4px}
body.dw-lock{overflow:hidden}`;
  const st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);

  const svg = name => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${ICON[name]}</svg>`;
  const back = document.createElement("div"); back.className = "dw-back";
  const nav = document.createElement("nav"); nav.className = "dw"; nav.id = "dw"; nav.setAttribute("aria-label", "メニュー"); nav.setAttribute("aria-hidden", "true");
  nav.innerHTML = `<div class="dw-head"><b>英語 教材棚</b><button type="button" class="dw-x" aria-label="メニューを閉じる">✕</button></div>` +
    GROUPS.map((g, i) => `${g.title ? `<h3>${g.title}</h3>` : (i ? "<hr>" : "")}` + g.items.map(it =>
      `<a href="${url(it)}" data-id="${it.id}"${it.ext ? ' target="_blank" rel="noopener"' : ""}>${svg(it.icon)}<span>${it.label}${it.note ? `<small>${it.note}</small>` : ""}</span>${it.ext ? '<span class="ex">↗</span>' : ""}</a>`).join("")).join("");
  document.body.append(back, nav);

  let opener = null;
  function open() {
    opener = document.activeElement;
    nav.classList.add("on"); back.classList.add("on"); nav.setAttribute("aria-hidden", "false");
    document.body.classList.add("dw-lock");
    (nav.querySelector('a[aria-current="page"]') || nav.querySelector("a")).focus();
  }
  function close() {
    nav.classList.remove("on"); back.classList.remove("on"); nav.setAttribute("aria-hidden", "true");
    document.body.classList.remove("dw-lock");
    if (opener && opener.focus) opener.focus();
  }
  function mark() { nav.querySelectorAll("a").forEach(a => a.dataset.id === here ? a.setAttribute("aria-current", "page") : a.removeAttribute("aria-current")); }
  window.drawerSetHere = id => { here = id; mark(); };
  mark();

  back.addEventListener("click", close);
  nav.querySelector(".dw-x").addEventListener("click", close);
  nav.addEventListener("click", e => {
    const a = e.target.closest("a"); if (!a) return;
    // 教材棚の中なら、基本単語カードはページ内のビューアで開く
    if (a.dataset.id === "card" && typeof window.openViewer === "function") { e.preventDefault(); close(); window.openViewer("tango_ao_kihon_card.pdf"); return; }
    close();
  });
  document.addEventListener("keydown", e => { if (e.key === "Escape" && nav.classList.contains("on")) close(); });

  const MENU = `${'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h16"/></svg>'}<span>メニュー</span>`;
  let btns = [...document.querySelectorAll("[data-drawer-open]")];
  if (!btns.length) {
    const b = document.createElement("button"); b.type = "button"; b.className = "dw-btn float"; b.setAttribute("data-drawer-open", "");
    document.body.appendChild(b); btns = [b];
  }
  btns.forEach(b => {
    if (!b.innerHTML.trim()) b.innerHTML = MENU;
    b.classList.add("dw-btn"); b.setAttribute("aria-controls", "dw"); b.setAttribute("aria-label", "メニューを開く");
    b.addEventListener("click", open);
  });
})();
