(function () {
  "use strict";
  var LEADS = (window.EFESSA_LEADS || []).slice();
  var $ = function (s) { return document.querySelector(s); };
  var esc = function (s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  };
  var safeUrl = function (u) { return /^https?:\/\//i.test(u || "") ? u : ""; };
  var host = function (u) { try { return new URL(u).hostname.replace(/^www\./, ""); } catch (e) { return ""; } };

  // ---------- Şirketler ----------
  var fU = $("#f-ulke"), fP = $("#f-urun"), fT = $("#f-tip"), fAll = $("#f-hepsi");
  function uniq(arr) { return arr.filter(function (v, i, a) { return v && a.indexOf(v) === i; }).sort(function (a, b) { return a.localeCompare(b, "tr"); }); }
  function fill(sel, vals) { vals.forEach(function (v) { var o = document.createElement("option"); o.value = v; o.textContent = v; sel.appendChild(o); }); }
  fill(fU, uniq(LEADS.map(function (r) { return r.ulke; })));
  fill(fP, uniq([].concat.apply([], LEADS.map(function (r) { return r.urunler; }))));
  fill(fT, uniq(LEADS.map(function (r) { return r.sirket_tipi; })));
  $("#n-all").textContent = LEADS.length;

  function render() {
    var u = fU.value, p = fP.value, t = fT.value, all = fAll.checked;
    var rows = LEADS.filter(function (r) {
      return (!u || r.ulke === u) && (!p || r.urunler.indexOf(p) > -1) && (!t || r.sirket_tipi === t);
    });
    var filtered = !!(u || p || t);
    var shown = all ? rows : rows.slice(0, 10);
    var tb = $("#leads tbody");
    tb.innerHTML = shown.map(function (r, i) {
      var web = safeUrl(r.web_sitesi), src = safeUrl(r.kaynak_url);
      var hasSig = r.yatirim_sinyali && r.yatirim_sinyali !== "Bulunamadı";
      return "<tr>" +
        "<td data-l='#'>" + (i + 1) + "</td>" +
        '<td class="co" data-l="Şirket">' + (web ? '<a href="' + esc(web) + '" target="_blank" rel="noopener">' + esc(r.sirket_adi) + "</a><small>" + esc(host(web)) + "</small>" : esc(r.sirket_adi) + "<small>web sitesi doğrulanamadı</small>") + "</td>" +
        "<td data-l='Ülke'>" + esc(r.ulke) + (r.sehir && r.sehir !== "—" ? "<br><small class='small'>" + esc(r.sehir) + "</small>" : "") + "</td>" +
        "<td data-l='Faaliyet / tip'>" + esc(r.faaliyet) + "<br><span class='pill'>" + esc(r.sirket_tipi) + "</span></td>" +
        "<td data-l='Eşleşen ürün'>" + r.urunler.map(function (x) { return "<span class='pill'>" + esc(x) + "</span>"; }).join("") + "</td>" +
        "<td data-l='Gerekçe'>" + esc(r.uygunluk_gerekcesi) + "</td>" +
        "<td class='sig' data-l='Sinyal'>" + (hasSig ? esc(r.yatirim_sinyali) + "<small class='small'>Tarih: " + esc(r.sinyal_tarihi) + "</small>" : "<span class='nosig'>Aktif yatırım sinyali bulunamadı (uygunluk, niyet değil)</span>") +
          (src ? "<small><a href='" + esc(src) + "' target='_blank' rel='noopener'>Kaynak: " + esc(host(src)) + "</a></small>" : "") + "</td>" +
        "<td data-l='Puan'><span class='badge " + esc(r.sinif) + "'>" + esc(r.uygunluk_puani) + "</span><br><small class='small'>" + esc(r.sinif) + "</small></td>" +
        "</tr>";
    }).join("") || "<tr><td colspan='8' class='small'>Bu filtreyle eşleşen doğrulanmış şirket yok.</td></tr>";
    var label = all ? "Tüm doğrulanmış şirketler" : (filtered ? "Filtreye göre en güçlü " + Math.min(10, rows.length) : "En güçlü 10 şirket");
    $("#result-count").textContent = label + " · gösterilen " + shown.length + " / eşleşen " + rows.length + " / toplam doğrulanmış " + LEADS.length;
  }
  [fU, fP, fT, fAll].forEach(function (el) { el.addEventListener("change", render); });
  $("#f-reset").addEventListener("click", function () { fU.value = fP.value = fT.value = ""; fAll.checked = false; render(); });
  render();

  // ---------- Kampanyalar ----------
  var C = [
    { meta: [["Şirket", "Balady Poultry Co. · Suudi Arabistan · entegre piliç üreticisi"], ["Ürün eşleşmesi", "Helal kesim, iç organ alma, soğutma, parçalama, göğüs kemik sıyırma, tartım/sınıflandırma, paketleme"], ["Doğrulanmış kişiselleştirme", "98 M SAR sözleşme, günlük 500.000 kuş, 10 ay süre"], ["Karar verici", "Project Manager → Technical Director / Plant Manager (isim doğrulanmadı)"], ["CTA", "Teknik föy + kısa teknik görüşme"], ["Not", "Hat tedarikçisi seçilmiş olabilir; 2. takip mevcut tesisleri ve doğru kişiyi sorar"]],
      src: "https://www.argaam.com/en/article/articledetail/id/1838569", srcl: "Argaam, 25.08.2025",
      mails: [
        ["Balady's new 500,000-bird slaughterhouse", "Dear [Name],\n\nI read on Argaam that Balady signed a SAR 98 million contract for a new slaughterhouse with a daily capacity of 500,000 birds.\n\nEFESSA is a poultry processing equipment manufacturer and line supplier based in Bandırma, Türkiye. Our range covers halal slaughtering, evisceration, chilling, cut-up, breast deboning and weighing/grading, with installation and technical service.\n\nIf any section of the new plant is still open, would a short call with our technical team be useful? I can send data sheets first.\n\nKind regards,\nÖnder Sarıbaş · General Manager, EFESSA\n\nIf this isn't relevant, reply \"no\" and I won't write again."],
        ["Re: Balady's new 500,000-bird slaughterhouse", "Dear [Name],\n\nA short follow-up to make this practical. If you share the target line speed and which sections are still being planned (for example chilling, cut-up, deboning or packing), our engineers can prepare a preliminary equipment list and layout for your team to compare with other offers.\n\nThere is no obligation, and we can keep it to a 20-minute technical call. Would that be helpful?\n\nÖnder Sarıbaş · EFESSA"],
        ["Right person for processing equipment?", "Dear [Name],\n\nI don't want to fill your inbox, so this is my last note on the topic. If the new line is already fully contracted, are there upgrade or spare-capacity needs at your existing plants? And if someone else handles equipment for the project, such as Projects or Procurement, I would be grateful for a pointer. Either way, thank you for your time.\n\nThank you,\nÖnder Sarıbaş · EFESSA"]
      ] },
    { meta: [["Şirket", "ALL 4 MEAT · Romanya · et endüstrisi makine satışı, danışmanlık ve servis"], ["Ürün eşleşmesi", "Listelerinde olmayan tamamlayıcı gruplar: tavuk parçalama, göğüs kemik sıyırma, kaplama/pane, form, robotik paletleme"], ["Doğrulanmış kişiselleştirme", "Ürün listesi ve servis hizmeti (all4meat.ro); Agricola'nın yeni hat yatırımı (ZF, 30.06.2025)"], ["Karar verici", "Managing Director / Owner (isim doğrulanmadı; kurumsal adres sitede yayımlı)"], ["CTA", "20 dakikalık temsilcilik görüşmesi"], ["Not", "Temsil ettikleri markalarla çakışma kontrol edilecek"]],
      src: "https://www.all4meat.ro/", srcl: "all4meat.ro",
      mails: [
        ["Poultry lines to complement your meat range", "Hello ALL 4 MEAT team,\n\nYour range covers grinders, tumblers, cutters, smoking chambers and packing, with your own service. EFESSA manufactures poultry processing equipment in Türkiye, including cut-up, breast deboning, coating/breading, forming and palletising robots, which do not appear in your current list.\n\nWith Romanian poultry groups such as Agricola announcing new lines, would you consider adding a complementary poultry range? I'd welcome a 20-minute call about terms, territory and service support.\n\nBest regards,\nÖnder Sarıbaş · General Manager, EFESSA\n\nNot relevant? Reply \"no\" and I won't follow up."],
        ["Re: Poultry lines to complement your meat range", "Hello again,\n\nTo make it easy to assess, I can send a short partner pack: the product list with technical data, typical lead times, our spare parts approach and how we support installations together with dealer technicians. It is a two-page overview, not a sales brochure.\n\nShall I send it to this address, or is there a better contact for new brands at ALL 4 MEAT?\n\nÖnder Sarıbaş · EFESSA"],
        ["One question about the Romanian market", "Hello,\n\nLast note from me. If a poultry range isn't a fit right now, I'd still value one line on which machines your customers ask for that you currently can't supply; even two or three machine types would be useful. It helps us understand the Romanian market better, and I'm happy to share what we see in poultry investments across the region in return.\n\nThank you and best regards,\nÖnder Sarıbaş · EFESSA"]
      ] },
    { meta: [["Şirket", "DEINTK GmbH · Aachen · Orta Doğu ve Afrika'ya gıda işleme ve paketleme çözümleri"], ["Ürün eşleşmesi", "Tavuk işleme hattı bileşenleri, helal kesim, kaplama, fritöz, spiral dondurucu, paketleme, robotik"], ["Doğrulanmış kişiselleştirme", "Şirket tanımı (deintk.com); bölgedeki kesimhane yatırımları (Balady, Tanmiah)"], ["Karar verici", "Managing Director / Project Manager (kurumsal adres sitede yayımlı)"], ["CTA", "Proje türlerini karşılaştırma + portföy ve referans gönderimi"], ["Not", "Temsil ettikleri markalar teyit edilecek"]],
      src: "https://deintk.com/", srcl: "deintk.com",
      mails: [
        ["Poultry line components for your Middle East projects", "Dear DEINTK team,\n\nI understand from your website that you deliver processing and packaging solutions to customers across the Middle East and Africa.\n\nEFESSA, a Turkish manufacturer, supplies poultry processing equipment, from halal slaughtering and evisceration to coating, frying, spiral freezing and palletising. With Saudi producers such as Balady and Tanmiah adding slaughter capacity, we are looking for project partners in the region.\n\nCould we compare which project types you handle and where our equipment could fit?\n\nKind regards,\nÖnder Sarıbaş · General Manager, EFESSA\n\nIf this isn't relevant, reply \"no\" and I won't write again."],
        ["Re: Poultry line components for your Middle East projects", "Dear DEINTK team,\n\nFollowing up with something concrete: I can share our poultry and further-processing portfolio, technical data sheets and a list of completed line projects for your engineering review. If you have a current project in the Gulf or Africa, we can also check which sections our equipment could cover.\n\nWould a short call next week work, or should I send the documents first?\n\nÖnder Sarıbaş · EFESSA"],
        ["Other segments where we could help?", "Dear DEINTK team,\n\nLast note from me on this. If poultry is outside your current projects, is there another segment, such as meat products, ready meals or packaging lines, where a Turkish equipment partner would be useful? A one-line reply helps me understand whether to stay in touch, and I will not send further follow-ups after this one. Thank you for considering it.\n\nBest regards,\nÖnder Sarıbaş · EFESSA"]
      ] }
  ];
  var ci = 0, si = 0;
  function words(t) {
    var body = t.split(/\n\n(?:Kind regards|Best regards|Thank you|Önder Sarıbaş)/)[0];
    return body.replace(/\[Name\]/g, "Name").split(/\s+/).filter(Boolean).length;
  }
  function renderC() {
    var c = C[ci], m = c.mails[si];
    $("#c-meta").innerHTML = "<h3>Kampanya kartı</h3><ul class='kv'>" + c.meta.map(function (kv) { return "<li><span>" + esc(kv[0]) + "</span>" + esc(kv[1]) + "</li>"; }).join("") + "</ul><p class='src'>Kişiselleştirme kaynağı: <a href='" + esc(c.src) + "' target='_blank' rel='noopener'>" + esc(c.srcl) + "</a></p>";
    $("#c-subject").textContent = "Konu: " + m[0];
    $("#c-body").textContent = m[1];
    $("#c-words").textContent = "Gövde: ~" + words(m[1]) + " kelime · Gönderilmedi (taslak)";
    document.querySelectorAll(".tabs button").forEach(function (b) { b.setAttribute("aria-selected", String(+b.dataset.c === ci)); });
    document.querySelectorAll(".steps button").forEach(function (b) { b.setAttribute("aria-selected", String(+b.dataset.s === si)); });
  }
  document.querySelectorAll(".tabs button").forEach(function (b) { b.addEventListener("click", function () { ci = +b.dataset.c; si = 0; renderC(); }); });
  document.querySelectorAll(".steps button").forEach(function (b) { b.addEventListener("click", function () { si = +b.dataset.s; renderC(); }); });
  renderC();

  // ---------- ROI ----------
  var nf0 = new Intl.NumberFormat("tr-TR", { maximumFractionDigits: 0 });
  var nf1 = new Intl.NumberFormat("tr-TR", { maximumFractionDigits: 1 });
  var nf2 = new Intl.NumberFormat("tr-TR", { maximumFractionDigits: 2 });
  var eur = function (v) { return "€" + nf0.format(v); };
  function num(id) { var v = parseFloat(($(id).value || "").replace(",", ".")); return isFinite(v) && v >= 0 ? v : 0; }
  function pct(id) { return Math.min(num(id), 100) / 100; }
  function roi() {
    var firms = num("#r-firma"), pos = firms * pct("#r-pos"), q = pos * pct("#r-qual"), m = q * pct("#r-meet"),
        qt = m * pct("#r-quote"), w = qt * pct("#r-win"), val = num("#r-val"), rev = w * val, gp = rev * pct("#r-gm"), pipe = q * val, fee = num("#r-fee");
    $("#o-pos").textContent = nf1.format(pos);
    $("#o-qual").textContent = nf1.format(q);
    $("#o-meet").textContent = nf1.format(m);
    $("#o-quote").textContent = nf1.format(qt);
    $("#o-win").textContent = nf2.format(w);
    $("#o-pipe").textContent = eur(pipe);
    $("#o-rev").textContent = eur(rev);
    $("#o-gp").textContent = eur(gp);
    if (fee > 0) {
      var parts = [];
      parts.push("Fırsat başı " + (q > 0 ? eur(fee / q) : "–"));
      parts.push("toplantı başı " + (m > 0 ? eur(fee / m) : "–"));
      parts.push("ROI %" + nf0.format((gp - fee) / fee * 100));
      parts.push(gp >= fee ? "başabaş sağlanıyor" : "başabaş için gereken brüt kâr " + eur(fee));
      $("#o-fee").textContent = parts.join(" · ");
    } else {
      $("#o-fee").textContent = "Hizmet bedeli girildiğinde hesaplanır";
    }
  }
  document.querySelectorAll("#roi input").forEach(function (el) { el.addEventListener("input", roi); });
  roi();

  // ---------- Navigasyon vurgusu ----------
  var links = Array.prototype.slice.call(document.querySelectorAll(".nav a"));
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) {
          links.forEach(function (a) { a.classList.toggle("active", a.getAttribute("href") === "#" + e.target.id); });
        }
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    document.querySelectorAll("section[id]").forEach(function (s) { io.observe(s); });
  }
})();
