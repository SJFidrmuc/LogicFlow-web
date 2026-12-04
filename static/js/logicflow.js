// LogicFlow – drobnosti na webu. Web funguje i bez JavaScriptu.
// Stránka Stáhnout: podle prohlížeče zvýrazní soubor pro systém návštěvníka a nastaví na něj hlavní tlačítko.
(function () {
  var box = document.querySelector(".stahnout");
  if (!box) return;
  var ua = navigator.userAgent || "";
  var system = null;
  if (/Windows/i.test(ua)) system = "windows-x64";
  else if (/Macintosh|Mac OS X/i.test(ua) && !/iPhone|iPad/i.test(ua)) system = "macos-arm64";
  else if (/Linux/i.test(ua) && !/Android/i.test(ua)) system = /aarch64|arm/i.test(ua) ? "raspberry-pi-arm64" : "linux-x64";
  if (!system) return;
  var radek = box.querySelector('tr[data-system="' + system + '"]');
  var tlacitko = document.getElementById("stahnout-hlavni");
  if (!radek || !tlacitko) return;
  radek.classList.add("tvuj");
  tlacitko.href = radek.querySelector("a").href;
  tlacitko.textContent = box.dataset.textPro + " " + radek.cells[0].textContent;
})();

// Souhlas s cookies (opt-in podle § 89 odst. 3 zákona č. 127/2005 Sb.). Lišta existuje jen tehdy,
// když je v config.toml vyplněná analytika. Skript analytiky se načte až po souhlasu; volba se pamatuje
// v prohlížeči (localStorage, nezbytné pro zapamatování volby) a jde ji změnit odkazem v patičce.
(function () {
  var lista = document.getElementById("cookies-lista");
  if (!lista) return;
  var KLIC = "logicflow-souhlas";
  function volba() { try { return localStorage.getItem(KLIC); } catch (e) { return null; } }
  function uloz(v) { try { localStorage.setItem(KLIC, v); } catch (e) {} }
  function nacti() {
    var s = document.createElement("script");
    s.src = lista.dataset.analytika; s.defer = true;
    document.head.appendChild(s);
  }
  var v = volba();
  if (v === "ano") nacti();
  else if (v !== "ne") lista.hidden = false;
  lista.addEventListener("click", function (e) {
    var t = e.target.getAttribute("data-cookies");
    if (!t) return;
    var predtim = volba();
    uloz(t);
    lista.hidden = true;
    if (t === "ano" && predtim !== "ano") nacti();
    if (t === "ne" && predtim === "ano") location.reload(); // odvolání souhlasu: stránka bez analytiky
  });
  document.querySelectorAll("[data-cookies-nastaveni]").forEach(function (a) {
    a.addEventListener("click", function (e) { e.preventDefault(); lista.hidden = false; });
  });
})();

// Citace na stránce O projektu: datum citace [cit. RRRR-MM-DD] = dnešní datum návštěvníka.
(function () {
  var d = new Date();
  var dnes = d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2);
  var prvky = document.querySelectorAll(".citace-dnes");
  for (var i = 0; i < prvky.length; i++) prvky[i].textContent = dnes;
})();
