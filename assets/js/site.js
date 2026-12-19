/* Autohaus Peters — booking form.
   If the form has data-endpoint + data-key (Web3Forms), the request is sent there.
   Otherwise the visitor's e-mail app opens with a ready-made message to the workshop. */
(function () {
  var form = document.getElementById("bform");
  if (!form) return;
  var pad = function (n) { return String(n).padStart(2, "0"); };
  var ymd = function (d) { return d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate()); };
  var date = form.elements.date, time = form.elements.time;
  var ok = document.getElementById("fok"), err = document.getElementById("ferr");

  date.min = ymd(new Date());
  function fillTimes() {
    var keep = time.value, last = 18;
    if (date.value) {
      var d = new Date(date.value + "T12:00:00");
      if (d.getDay() === 6) last = 14;
    }
    time.innerHTML = '<option value="">egal</option>';
    for (var h = 8; h <= last; h++) time.insertAdjacentHTML("beforeend", "<option>" + pad(h) + ":00</option>");
    if ([].some.call(time.options, function (o) { return o.value === keep; })) time.value = keep;
  }
  date.addEventListener("change", fillTimes);
  fillTimes();

  var pre = new URLSearchParams(location.search).get("leistung");
  if (pre && [].some.call(form.elements.service.options, function (o) { return o.value === pre; })) form.elements.service.value = pre;

  function fmt(d) { if (!d) return "egal"; var p = d.split("-"); return p[2] + "." + p[1] + "." + p[0]; }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    ok.classList.remove("show");
    var g = function (n) { return (form.elements[n].value || "").trim(); };
    if (g("botcheck")) return;
    if (!g("name") || !g("phone") || !g("car")) { err.textContent = "Bitte Name, Telefon und Fahrzeug angeben."; return; }
    if (g("date") && new Date(g("date") + "T12:00:00").getDay() === 0) { err.textContent = "Sonntags ist die Werkstatt geschlossen. Bitte wählen Sie einen anderen Tag."; return; }
    if (!form.elements.consent.checked) { err.textContent = "Bitte stimmen Sie der Verarbeitung Ihrer Angaben zu."; return; }
    err.textContent = "";

    var lines = [
      "Name: " + g("name"),
      "Telefon: " + g("phone"),
      "Fahrzeug: " + g("car"),
      "Leistung: " + g("service"),
      "Wunschtermin: " + fmt(g("date")) + (g("time") ? ", " + g("time") + " Uhr" : ""),
      "Anmerkung: " + (g("note") || "-")
    ];
    var subject = "Terminanfrage: " + g("service") + " – " + g("car");
    var endpoint = form.dataset.endpoint, key = form.dataset.key;
    var btn = form.querySelector("button[type=submit]");

    if (endpoint && key) {
      btn.disabled = true;
      fetch(endpoint, {
        method: "POST",
        headers: { "Content-Type": "application/json", Accept: "application/json" },
        body: JSON.stringify({ access_key: key, subject: subject, from_name: "Website Autohaus Peters", message: lines.join("\n"),
          name: g("name"), phone: g("phone"), car: g("car"), service: g("service"), date: fmt(g("date")), time: g("time"), note: g("note") })
      }).then(function (r) { return r.json(); }).then(function (j) {
        if (!j.success) throw new Error();
        ok.innerHTML = "Danke! Ihre Anfrage ist bei uns angekommen. Wir melden uns schnellstmöglich telefonisch bei Ihnen.";
        ok.classList.add("show"); form.reset(); fillTimes();
      }).catch(function () {
        err.innerHTML = 'Das hat leider nicht geklappt. Bitte rufen Sie uns an: <a href="tel:' + form.dataset.tel + '">' + form.dataset.telLabel + "</a>";
      }).finally(function () { btn.disabled = false; });
      return;
    }

    var href = "mailto:" + form.dataset.mail + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(lines.join("\n") + "\n");
    window.location.href = href;
    ok.innerHTML = "Ihr E-Mail-Programm öffnet sich mit der fertigen Anfrage – bitte nur noch auf „Senden“ tippen. " +
      'Kein E-Mail-Programm? Rufen Sie uns einfach an: <a href="tel:' + form.dataset.tel + '">' + form.dataset.telLabel + "</a>";
    ok.classList.add("show");
  });
})();

/* close the "Leistungen" dropdown and the mobile menu when clicking elsewhere or pressing Escape */
(function () {
  var all = document.querySelectorAll(".dd, .mnav");
  document.addEventListener("click", function (e) {
    all.forEach(function (d) { if (d.open && !d.contains(e.target)) d.open = false; });
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") all.forEach(function (d) { d.open = false; });
  });
  document.querySelectorAll(".mnav .panel a").forEach(function (a) {
    a.addEventListener("click", function () { a.closest("details").open = false; });
  });
})();
