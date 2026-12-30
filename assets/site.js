/* JLM Design — langue, menu mobile, révélations au scroll.
   Aucune librairie. IntersectionObserver + requestAnimationFrame seulement. */
(function () {
  "use strict";

  var KEY = "jlm-lang";
  var root = document.documentElement;
  var pageLang = root.getAttribute("lang") || "fr";
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function remember(code) { try { localStorage.setItem(KEY, code); } catch (e) {} }
  function remembered() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }

  /* ---- bascule de langue : le choix manuel est mémorisé ---- */
  var switches = document.querySelectorAll(".langs a[hreflang]");
  for (var i = 0; i < switches.length; i++) {
    switches[i].addEventListener("click", function () {
      remember(this.getAttribute("hreflang"));
    });
  }

  /* ---- page d'entrée française : suivre la langue du téléphone, une fois ---- */
  if (pageLang === "fr" && !remembered()) {
    var list = (navigator.languages && navigator.languages.length) ? navigator.languages : [navigator.language || ""];
    for (var j = 0; j < list.length; j++) {
      var tag = String(list[j]).toLowerCase();
      if (tag.indexOf("he") === 0 || tag.indexOf("iw") === 0) { remember("he"); location.replace("he.html"); return; }
      if (tag.indexOf("en") === 0) { remember("en"); location.replace("en.html"); return; }
      if (tag.indexOf("fr") === 0) { break; }
    }
  }

  /* ---- menu mobile ---- */
  var burger = document.querySelector("[data-burger]");
  var nav = document.getElementById("nav");
  function closeNav() {
    document.body.classList.remove("nav-open");
    if (burger) { burger.setAttribute("aria-expanded", "false"); }
  }
  if (burger) {
    burger.addEventListener("click", function () {
      var open = document.body.classList.toggle("nav-open");
      burger.setAttribute("aria-expanded", open ? "true" : "false");
    });
    if (nav) {
      var links = nav.querySelectorAll("a");
      for (var k = 0; k < links.length; k++) {
        links[k].addEventListener("click", closeNav);
      }
    }
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") { closeNav(); }
    });
  }

  /* ---- les trois métiers : onglets, comme la bascule de langue ---- */
  var tablist = document.querySelector(".tabs");
  if (tablist) {
    var tabs = [].slice.call(tablist.querySelectorAll('[role="tab"]'));
    var panels = [].slice.call(document.querySelectorAll("[data-panel]"));
    var rtl = (root.getAttribute("dir") || "ltr") === "rtl";

    function activate(dir, focus) {
      for (var a = 0; a < tabs.length; a++) {
        var on = tabs[a].getAttribute("data-tab") === dir;
        tabs[a].setAttribute("aria-selected", on ? "true" : "false");
        tabs[a].setAttribute("tabindex", on ? "0" : "-1");
        if (on && focus) { tabs[a].focus(); }
      }
      for (var b = 0; b < panels.length; b++) {
        var show = panels[b].getAttribute("data-panel") === dir;
        panels[b].hidden = !show;
        if (show) {
          var rv = panels[b].querySelectorAll("[data-rv]");
          for (var c = 0; c < rv.length; c++) { rv[c].classList.add("is-in"); }
          if (markers[dir]) { setTimeout(markers[dir], 60); }
        }
      }
    }

    for (var d = 0; d < tabs.length; d++) {
      tabs[d].addEventListener("click", function () { activate(this.getAttribute("data-tab"), false); });
      tabs[d].addEventListener("keydown", function (e) {
        var i = tabs.indexOf(this), n = null;
        var next = rtl ? "ArrowLeft" : "ArrowRight", prev = rtl ? "ArrowRight" : "ArrowLeft";
        if (e.key === next || e.key === "ArrowDown") { n = tabs[(i + 1) % tabs.length]; }
        else if (e.key === prev || e.key === "ArrowUp") { n = tabs[(i - 1 + tabs.length) % tabs.length]; }
        else if (e.key === "Home") { n = tabs[0]; }
        else if (e.key === "End") { n = tabs[tabs.length - 1]; }
        if (n) { e.preventDefault(); activate(n.getAttribute("data-tab"), true); }
      });
    }

    /* ---- points de pagination sous les cartes ---- */
    var markers = {};
    function wireCards(panel) {
      var wrap = panel.querySelector("[data-cards]");
      if (!wrap) { return; }
      var track = wrap.querySelector(".cards");
      var dots = [].slice.call(wrap.querySelectorAll(".dot-b"));
      if (!track || !dots.length) { return; }
      function mark() {
        var cards = [].slice.call(track.querySelectorAll(".card"));
        if (!cards.length) { return; }
        var base = cards[0].getBoundingClientRect().left;
        var idx = 0, best = Infinity;
        for (var i = 0; i < cards.length; i++) {
          var dd = Math.abs(cards[i].getBoundingClientRect().left - base);
          if (dd < best) { best = dd; idx = i; }
        }
        for (var k = 0; k < dots.length; k++) { dots[k].classList.toggle("is-on", k === idx); }
      }
      markers[panel.getAttribute("data-panel")] = mark;
      track.addEventListener("scroll", function () {
        if (track._t) { return; }
        track._t = setTimeout(function () { track._t = null; mark(); }, 90);
      }, { passive: true });
      for (var j = 0; j < dots.length; j++) {
        dots[j].addEventListener("click", function () {
          var n = parseInt(this.getAttribute("data-dot"), 10) || 0;
          var cards = [].slice.call(track.querySelectorAll(".card"));
          if (cards[n]) { cards[n].scrollIntoView({ block: "nearest", inline: "start", behavior: "smooth" }); }
        });
      }
      mark();
    }
    for (var wp = 0; wp < panels.length; wp++) { wireCards(panels[wp]); }

    var gotos = document.querySelectorAll("[data-goto]");
    for (var g = 0; g < gotos.length; g++) {
      gotos[g].addEventListener("click", function () { activate(this.getAttribute("data-goto"), false); });
    }

    var hash = (location.hash || "").replace("#", "");
    if (hash) {
      var target = hash.indexOf("metiers-") === 0 ? hash.slice(8) : hash;
      for (var h = 0; h < panels.length; h++) {
        if (panels[h].getAttribute("data-panel") === target) {
          activate(target, false);
          if (hash.indexOf("metiers-") === 0) {
            var sec = document.getElementById("metiers");
            if (sec) {
              var prev = root.style.scrollBehavior;
              root.style.scrollBehavior = "auto";
              sec.scrollIntoView();
              root.style.scrollBehavior = prev;
            }
          }
        }
      }
    }
  }

  /* ---- en-tête collant, barre de progression, parallaxe du héros ---- */
  var hdr = document.querySelector("[data-hdr]");
  var prog = document.querySelector(".bar i");
  var media = document.querySelector("[data-hero-media]");
  var hero = document.querySelector(".hero");
  var ticking = false;

  function frame() {
    ticking = false;
    var y = window.pageYOffset || document.documentElement.scrollTop || 0;

    if (hdr) { hdr.classList.toggle("is-stuck", y > 40); }

    if (prog) {
      var span = document.documentElement.scrollHeight - window.innerHeight;
      prog.style.width = (span > 0 ? Math.min(100, (y / span) * 100) : 0) + "%";
    }

    if (media && hero && !reduce && window.innerWidth > 760 && y < hero.offsetHeight + 200) {
      media.style.transform = "translate3d(0," + Math.min(y * 0.14, 70).toFixed(1) + "px,0)";
    }
  }
  function onScroll() {
    if (!ticking) { ticking = true; window.requestAnimationFrame(frame); }
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", onScroll);
  frame();

  /* ---- révélations ---- */
  var targets = [].slice.call(document.querySelectorAll("[data-rv], .hero-title"));
  if ("IntersectionObserver" in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      for (var n = 0; n < entries.length; n++) {
        if (entries[n].isIntersecting) {
          entries[n].target.classList.add("is-in");
          io.unobserve(entries[n].target);
        }
      }
    }, { rootMargin: "0px 0px -6% 0px", threshold: 0.06 });
    for (var m = 0; m < targets.length; m++) { io.observe(targets[m]); }
  } else {
    for (var p = 0; p < targets.length; p++) { targets[p].classList.add("is-in"); }
  }
})();
