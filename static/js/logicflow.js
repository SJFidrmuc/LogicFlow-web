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
