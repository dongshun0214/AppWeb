/* AppWeb – shared script (home carousel, hamburger menu, themed backgrounds)
   To add or change an app, edit the APPS list below. */
(() => {
  const APPS = [
    {
      id: "gainlog", name: "GainLog",
      ring: "#e7a92d",   // colour of the ring around the icon (icon's representative colour)
      ink: "#d38e12",    // text colour of the feature list (a touch deeper than the ring so it stays readable)
      accent: "#3b7be0", // button + progress bar colour
      tint: "#e8f0fd",   // colour of the area behind the screenshots
      bar: "#e1edff",    // browser bar colour on iPhone
      url: "https://dongshun0214.github.io/gainlog/",
      shots: 3,
      font: "Inter", // title font of the list shown left of the preview (desktop)
      info: ["個股/存股紀錄", "股票、股利總覽", "市值自動計算"],
    },
    {
      id: "greenlog", name: "GreenLog",
      ring: "#4f7a56", accent: "#55795b", tint: "#e8eee1", bar: "#e7d6b3",
      url: "https://dongshun0214.github.io/greenlog/",
      shots: 3,
      font: "Fredoka", // title font of the list shown left of the preview (desktop)
      info: ["植物照護紀錄", "成長照片時間軸", "圖鑑存檔"],
    },
    {
      id: "pokelog", name: "PokeLog",
      ring: "#d4679b", accent: "#c95b8e", tint: "#f2e6ee", bar: "#f5eae8",
      url: "https://dongshun0214.github.io/pokelog/",
      shots: 3,
      font: "Fredoka", // title font of the list shown left of the preview (desktop)
      info: ["Pokémon go輔助工具", "寶可夢各屬性排名紀錄", "官方活動總覽", "團體戰/極巨化 Boss列表", "屬性表查找"],
    },
    {
      id: "pxruler", name: "PxRuler",
      ring: "#6b6f75", accent: "#3b3f45", tint: "#ebedef", bar: "#eceef0",
      url: "https://dongshun0214.github.io/pxruler/",
      shots: 3,
      font: "JetBrains Mono", // title font of the list shown left of the preview (desktop)
      info: ["設計輔助工具", "可匯入照片確認設計細節", "顯示當前pixel位置", "量測物件間距/長度", "一鍵複製pixel資訊"],
    },
  ];
  const AUTOPLAY_MS = 5000; // keep in sync with the 5s in css (.seg.on i)
  const PIECES = ["tl", "tr", "bl", "br", "ml", "mr"];

  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const el = (tag, cls, attrs = {}) => {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    Object.entries(attrs).forEach(([k, v]) => n.setAttribute(k, v));
    return n;
  };
  const pageApp = document.body.dataset.app || null; // set on the four app pages
  const pageName = pageApp || document.body.dataset.page || "home"; // "home", an app id, or "about"
  const byId = (id) => APPS.find((a) => a.id === id);

  /* ---------- themed backgrounds ---------- */
  function buildBackgrounds() {
    const stack = $("#bgStack");
    if (!stack) return; // pages without themed background (About me)
    (pageApp ? [byId(pageApp)] : APPS).forEach((app) => {
      const bg = el("div", "bg", { "data-theme": app.id });
      PIECES.forEach((p) => {
        const img = el("img", "d " + p, { src: `assets/bg/${app.id}/${p}.svg`, alt: "", decoding: "async" });
        bg.appendChild(img);
      });
      stack.appendChild(bg);
    });
  }
  function setTheme(app) {
    $$(".bg").forEach((b) => b.classList.toggle("on", b.dataset.theme === app.id));
    const meta = $('meta[name="theme-color"]');
    if (meta) meta.setAttribute("content", app.bar);
  }

  /* ---------- hamburger menu ---------- */
  function buildMenu() {
    const btn = $("#menuBtn");
    const menu = $("#menu");
    const chev = '<svg class="chev" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg>';
    if (pageName !== "home") {
      const home = el("a", "", { href: "index.html" });
      home.innerHTML =
        '<span class="home-ico"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/></svg></span><span>Home</span>' + chev;
      menu.appendChild(home);
      menu.appendChild(el("div", "sep"));
    }
    APPS.forEach((app) => {
      const a = el("a", "", { href: `${app.id}.html` });
      if (app.id === pageApp) a.setAttribute("aria-current", "page");
      a.innerHTML = `<img src="assets/icons/${app.id}.png" alt=""><span>${app.name}</span>` + chev;
      menu.appendChild(a);
    });
    menu.appendChild(el("div", "sep"));
    const about = el("a", "", { href: "about.html" });
    if (pageName === "about") about.setAttribute("aria-current", "page");
    about.innerHTML =
      '<span class="home-ico"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.2 3.6-7 8-7s8 2.8 8 7"/></svg></span><span>About me</span>' + chev;
    menu.appendChild(about);

    const setOpen = (open) => {
      menu.classList.toggle("is-open", open);
      btn.setAttribute("aria-expanded", String(open));
    };
    btn.addEventListener("click", (e) => { e.stopPropagation(); setOpen(!menu.classList.contains("is-open")); });
    document.addEventListener("click", (e) => { if (!menu.contains(e.target)) setOpen(false); });
    document.addEventListener("keydown", (e) => { if (e.key === "Escape") setOpen(false); });
    return () => menu.classList.contains("is-open");
  }

  /* ---------- home: icons + carousel ---------- */
  function initHome(menuIsOpen) {
    const stage = $(".stage");
    const iconsEl = $("#icons");
    const slidesEl = $("#slides");
    const pager = $("#pager");
    const openBtn = $("#openBtn");
    const n = APPS.length;
    let idx = 0;

    const icons = APPS.map((app, i) => {
      const li = el("li");
      const b = el("button", "icon", { type: "button", "aria-label": app.name, title: app.name });
      b.style.setProperty("--c", app.ring);
      b.innerHTML = `<img src="assets/icons/${app.id}.png" alt="${app.name}">`;
      b.addEventListener("click", () => show(i, i >= idx ? 1 : -1));
      li.appendChild(b);
      iconsEl.appendChild(li);
      return b;
    });

    // desktop: app name + feature list in the app's colour, to the left of the preview
    const CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><rect x="3.5" y="3.5" width="17" height="17" rx="4.5"/><path d="M8 12.3l3 3 5-6"/></svg>';
    const buildInfos = (box) => APPS.map((app) => {
      const d = el("div", "info");
      d.style.setProperty("--c", app.ink || app.ring);
      d.style.setProperty("--tf", `"${app.font}", var(--font)`);
      const inner = el("div", "in");
      const h = el("h2");
      h.textContent = app.name;
      const ul = el("ul");
      app.info.forEach((t) => {
        const li = el("li");
        li.innerHTML = CHECK + "<span></span>";
        li.lastChild.textContent = t;
        ul.appendChild(li);
      });
      inner.append(h, ul);
      d.appendChild(inner);
      box.appendChild(d);
      return d;
    });
    const infosEl = el("div", "infos", { "aria-hidden": "true" });   // desktop: left of the preview
    const infosM = el("div", "infos-m", { "aria-hidden": "true" });  // phone: below the preview
    const infos = buildInfos(infosEl).concat(buildInfos(infosM));
    $(".frame").appendChild(infosEl);
    $("#openBtn").after(infosM);
    // show the list only when there is room for it left of the preview
    const fitInfo = () => stage.classList.toggle("show-info", $(".frame").getBoundingClientRect().left - 64 >= 170);
    window.addEventListener("resize", fitInfo);

    const slides = APPS.map((app) => {
      const s = el("div", "slide", { "aria-label": `${app.name} preview` });
      for (let k = 1; k <= app.shots; k++) {
        s.appendChild(el("img", "", { src: `assets/shots/${app.id}-${k}.webp`, alt: `${app.name} screenshot ${k}`, width: 720, height: 1561, draggable: "false" }));
      }
      slidesEl.appendChild(s);
      return s;
    });

    const segs = APPS.map((app, i) => {
      const b = el("button", "seg", { type: "button", "aria-label": `Show ${app.name}` });
      b.appendChild(el("i"));
      b.addEventListener("click", () => show(i, i >= idx ? 1 : -1));
      b.firstChild.addEventListener("animationend", () => next());
      pager.appendChild(b);
      return b;
    });

    function show(i, dir, first) {
      const nx = (i + n) % n;
      const app = APPS[nx];
      if (!first) {
        if (nx === idx) { restartProgress(); return; }
        const cur = slides[idx], inc = slides[nx];
        // park the incoming slide on the side it enters from (default = right side)
        inc.style.transition = "none";
        inc.classList.remove("on", "before");
        if (dir < 0) inc.classList.add("before");
        void inc.offsetWidth;
        inc.style.transition = "";
        // the outgoing slide leaves toward the opposite side
        cur.classList.remove("on", "before");
        if (dir > 0) cur.classList.add("before");
      }
      slides[nx].classList.remove("before");
      slides[nx].classList.add("on");
      idx = nx;

      infos.forEach((d, k) => d.classList.toggle("on", k % APPS.length === nx));
      icons.forEach((b, k) => { b.classList.toggle("on", k === nx); b.setAttribute("aria-current", String(k === nx)); });
      stage.style.setProperty("--accent", app.accent);
      stage.style.setProperty("--tint", app.tint);
      openBtn.href = app.url;
      openBtn.querySelector("span").textContent = `Open ${app.name}`;
      setTheme(app);
      restartProgress();
    }
    function restartProgress() {
      segs.forEach((s) => s.classList.remove("on"));
      void pager.offsetWidth; // restart the CSS animation
      segs[idx].classList.add("on");
    }
    const next = () => show(idx + 1, 1);
    const prev = () => show(idx - 1, -1);

    $("#prev").addEventListener("click", prev);
    $("#next").addEventListener("click", next);
    document.addEventListener("keydown", (e) => {
      if (menuIsOpen()) return;
      if (e.key === "ArrowRight") next();
      if (e.key === "ArrowLeft") prev();
    });

    // pause while the visitor is looking closely (hover / focus / finger down)
    const frame = $(".frame");
    const pause = () => pager.classList.add("paused");
    const resume = () => pager.classList.remove("paused");
    frame.addEventListener("mouseenter", pause);
    frame.addEventListener("mouseleave", resume);
    frame.addEventListener("focusin", pause);
    frame.addEventListener("focusout", resume);

    // swipe left / right on touch screens
    const vp = $(".viewport");
    let sx = null, sy = null;
    vp.addEventListener("touchstart", (e) => { sx = e.touches[0].clientX; sy = e.touches[0].clientY; pause(); }, { passive: true });
    vp.addEventListener("touchend", (e) => {
      resume();
      if (sx == null) return;
      const dx = e.changedTouches[0].clientX - sx, dy = e.changedTouches[0].clientY - sy;
      sx = null;
      if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy)) (dx < 0 ? next : prev)();
    }, { passive: true });

    show(0, 1, true); // GainLog first
    fitInfo();
  }

  /* ---------- About me: name copy + Gmail compose link ---------- */
  function initAbout() {
    // desktop shows the name big on the left: copy it from the Name row so there is one place to edit
    const nameCell = $(".row-name .v");
    const big = $(".about-name");
    if (nameCell && big) {
      big.textContent = nameCell.textContent;
      big.classList.toggle("todo", nameCell.classList.contains("todo"));
    }
    // the Email row: turn the written address into a link that opens a Gmail compose window
    const isIOS = /iPad|iPhone|iPod/.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
    $$("[data-mail]").forEach((cell) => {
      const addr = cell.textContent.trim();
      if (!addr || cell.classList.contains("todo")) return;
      const web = "https://mail.google.com/mail/?view=cm&fs=1&to=" + encodeURIComponent(addr);
      const app = "googlegmail:///co?to=" + encodeURIComponent(addr);
      const a = el("a", "", { href: web, target: "_blank", rel: "noopener" }); // desktop + Android
      const at = addr.indexOf("@");
      if (at > 0) a.append(addr.slice(0, at + 1), el("wbr"), addr.slice(at + 1)); // on a narrow phone, wrap after the @
      else a.textContent = addr;
      cell.textContent = "";
      cell.appendChild(a);
      if (!isIOS) return;
      // iPhone / iPad: try the Gmail app first; if nothing opened after 2s, use Gmail in the browser
      a.addEventListener("click", (e) => {
        e.preventDefault();
        let left = false;
        const mark = () => { left = true; };
        window.addEventListener("pagehide", mark, { once: true });
        document.addEventListener("visibilitychange", mark, { once: true });
        window.addEventListener("blur", mark, { once: true });
        window.location.href = app;
        setTimeout(() => { if (!left) window.location.href = web; }, 2000);
      });
    });
  }


  // App detail viewer: one screenshot at a time, fade between them, "!" pins open a popup
  function initDetail(root) {
    const key = root.dataset.detail, D = window.DETAILS || {};
    if (!D[key]) return;
    const mq = window.matchMedia("(min-width: 700px)");
    const GAP = 2; // px between screenshots shown side by side on one page
    const api = { go() {}, close() {}, fit() {} };
    const CHEV = (p) => `<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#22262b" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="${p}"/></svg>`;

    function build() {
      root.innerHTML = "";
      const wide = mq.matches;
      root.classList.toggle("is-wide", wide);
      const data = (wide && D[key + "_com"]) || D[key];
      const stage = el("div", "d-stage");
      const rowsEls = [];
      const slides = data.map((d, i) => {
        const s = el("div", "d-slide");
        const row = el("div", "d-row");
        (d.rows || [d]).forEach((r) => {
          const wrap = el("div", "d-wrap");
          wrap.style.setProperty("--ar", `${r.w} / ${r.h}`);
          wrap.dataset.ar = r.w / r.h;
          wrap.appendChild(el("img", "shot", { src: r.img, alt: `${key} screen ${i + 1}`, draggable: "false" }));
          r.pins.forEach((p) => {
            const b = el("button", "pin", { type: "button", "aria-label": "Show description", "aria-expanded": "false" });
            b.appendChild(el("img", "", { src: key === "pokelog" ? "assets/ui/ball.png" : "assets/ui/alert.png", alt: "", draggable: "false" }));
            b.style.left = p.x + "%"; b.style.top = p.y + "%";
            const pop = el("div", "pop", { role: "note" });
            pop.textContent = p.t;
            stage.appendChild(pop);
            b.addEventListener("click", (e) => { e.stopPropagation(); toggle(b, pop); });
            wrap.append(b);
          });
          row.appendChild(wrap);
        });
        s.appendChild(row); stage.appendChild(s); rowsEls.push(row);
        return s;
      });
      const count = el("div", "d-count");
      const down = el("button", "d-down", { type: "button", "aria-label": "Next screen" });
      down.innerHTML = CHEV("M5 9l7 7 7-7");
      const prev = el("button", "d-side d-prev", { type: "button", "aria-label": "Previous screen" });
      prev.innerHTML = CHEV("M15 5l-7 7 7 7");
      const next = el("button", "d-side d-next", { type: "button", "aria-label": "Next screen" });
      next.innerHTML = CHEV("M9 5l7 7-7 7");
      stage.append(prev, next);
      const bar = el("div", "d-bar");
      bar.append(count, down);
      root.append(stage, bar);

      let cur = 0, openPin = null;
      function closePop() { if (openPin) { openPin.b.classList.remove("open"); openPin.b.setAttribute("aria-expanded", "false"); openPin.pop.classList.remove("open"); openPin = null; } }
      function toggle(b, pop) {
        const was = openPin && openPin.b === b;
        closePop();
        if (was) return;
        // popup sits just below the pin (above it in the lower half); on a phone it spans the stage, on desktop it is centred on the pin
        const sr = stage.getBoundingClientRect(), br = b.getBoundingClientRect();
        const cx = br.left + br.width / 2 - sr.left, cy = br.top + br.height / 2 - sr.top, gap = br.height / 2 + 8;
        pop.style.top = pop.style.bottom = "auto";
        if (cy < sr.height * 0.55) pop.style.top = cy + gap + "px"; else pop.style.bottom = sr.height - cy + gap + "px";
        if (wide) pop.style.left = Math.min(Math.max(cx - pop.offsetWidth / 2, 0), Math.max(0, sr.width - pop.offsetWidth)) + "px";
        // safety net: make sure the box is at least as tall as its text (Safari can under-measure wrapped CJK text)
        pop.style.height = "auto";
        const need = pop.scrollHeight + (pop.offsetHeight - pop.clientHeight);
        if (pop.offsetHeight < need) pop.style.height = need + "px";
        b.classList.add("open"); b.setAttribute("aria-expanded", "true"); pop.classList.add("open"); openPin = { b, pop };
      }
      function go(n) {
        closePop();
        cur = (n + slides.length) % slides.length; // after the last one, wrap to the first (and back)
        slides.forEach((s, i) => s.classList.toggle("on", i === cur));
        count.textContent = `${cur + 1} / ${slides.length}`;
      }
      function fit() { // size every page so its screenshots (one or several in a row) fill the stage without distortion
        slides.forEach((s, i) => {
          const wraps = [...rowsEls[i].children];
          const sum = wraps.reduce((t, w) => t + parseFloat(w.dataset.ar), 0);
          const cw = s.clientWidth - GAP * (wraps.length - 1), ch = s.clientHeight;
          // explicit pixel sizes everywhere: Safari does not re-measure a shrink-to-fit row when only its height changes
          const H = Math.max(0, Math.min(ch, cw / sum));
          wraps.forEach((w) => { w.style.height = H + "px"; w.style.width = H * parseFloat(w.dataset.ar) + "px"; });
          rowsEls[i].style.height = H + "px";
          rowsEls[i].style.width = H * sum + GAP * (wraps.length - 1) + "px";
        });
        closePop();
      }
      api.go = (d) => go(cur + d); api.close = closePop; api.fit = fit;
      go(0); fit();
      down.addEventListener("click", () => go(cur + 1));
      next.addEventListener("click", () => go(cur + 1));
      prev.addEventListener("click", () => go(cur - 1));
      if (document.fonts && document.fonts.ready) document.fonts.ready.then(fit);
    }

    build();
    mq.addEventListener("change", build);
    window.addEventListener("resize", () => api.fit());
    root.addEventListener("click", () => api.close());
    document.addEventListener("keydown", (e) => {
      if (e.key === "ArrowDown" || e.key === "ArrowRight") api.go(1);
      else if (e.key === "ArrowUp" || e.key === "ArrowLeft") api.go(-1);
      else if (e.key === "Escape") api.close();
    });
    // mouse wheel / trackpad: one page per gesture (cool-down so a single flick doesn't skip several pages)
    let lastWheel = 0;
    root.addEventListener("wheel", (e) => {
      e.preventDefault();
      const d = Math.abs(e.deltaY) >= Math.abs(e.deltaX) ? e.deltaY : e.deltaX;
      const now = performance.now();
      if (Math.abs(d) < 4 || now - lastWheel < 650) return;
      lastWheel = now; api.go(d > 0 ? 1 : -1);
    }, { passive: false });
    // swipe (either axis): up/left = next, down/right = previous
    let t0 = null;
    root.addEventListener("pointerdown", (e) => { t0 = { x: e.clientX, y: e.clientY }; });
    root.addEventListener("pointerup", (e) => {
      if (!t0) return;
      const dx = e.clientX - t0.x, dy = e.clientY - t0.y; t0 = null;
      const ax = Math.abs(dx), ay = Math.abs(dy);
      if (Math.max(ax, ay) < 40) return;
      api.go((ay >= ax ? dy : dx) < 0 ? 1 : -1);
    });
    root.addEventListener("pointercancel", () => { t0 = null; });
  }

  buildBackgrounds();
  const menuIsOpen = buildMenu();
  // detail pages: the menu button shows the app's own icon (still opens the menu)
  if (document.querySelector(".has-detail") && APPS.some((x) => x.id === pageName)) {
    const mb = $("#menuBtn"), app = APPS.find((x) => x.id === pageName);
    mb.classList.add("is-app");
    mb.style.setProperty("--c", app.ring);
    mb.querySelectorAll("span").forEach((s) => s.remove());
    mb.appendChild(el("img", "", { src: `assets/icons/${app.id}.png`, alt: "" }));
  }
  if (pageName === "about") initAbout();
  $$("[data-detail]").forEach(initDetail);
  if (pageApp) {
    const app = byId(pageApp);
    setTheme(app);
    $$(".bg")[0].classList.add("on");
  } else if (pageName === "home") {
    initHome(menuIsOpen);
  }
})();
