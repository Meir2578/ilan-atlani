/* JLM Design — language routing and mobile menu */
(function () {
  "use strict";

  var KEY = "jlm-lang";
  var root = document.documentElement;
  var pageLang = root.getAttribute("lang") || "fr";

  function remember(code) {
    try { localStorage.setItem(KEY, code); } catch (e) {}
  }
  function remembered() {
    try { return localStorage.getItem(KEY); } catch (e) { return null; }
  }

  // A manual switch pins the choice, so auto-detection stops overriding it.
  var switches = document.querySelectorAll('.langs a[hreflang]');
  for (var i = 0; i < switches.length; i++) {
    switches[i].addEventListener("click", function () {
      remember(this.getAttribute("hreflang"));
    });
  }

  // On the French entry page only: follow the phone's language once.
  if (pageLang === "fr" && !remembered()) {
    var list = navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || ""];
    for (var j = 0; j < list.length; j++) {
      var tag = String(list[j]).toLowerCase();
      if (tag.indexOf("he") === 0 || tag.indexOf("iw") === 0) {
        remember("he");
        location.replace("he.html");
        return;
      }
      if (tag.indexOf("en") === 0) {
        remember("en");
        location.replace("en.html");
        return;
      }
      if (tag.indexOf("fr") === 0) { break; }
    }
  }

  // Mobile menu
  var header = document.querySelector(".site-header");
  var burger = document.querySelector("[data-burger]");
  if (header && burger) {
    burger.addEventListener("click", function () {
      var open = header.classList.toggle("nav-open");
      burger.setAttribute("aria-expanded", open ? "true" : "false");
    });
    var links = header.querySelectorAll(".main-nav a");
    for (var k = 0; k < links.length; k++) {
      links[k].addEventListener("click", function () {
        header.classList.remove("nav-open");
        burger.setAttribute("aria-expanded", "false");
      });
    }
  }
})();
