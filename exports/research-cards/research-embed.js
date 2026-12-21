/* Past Customs embed builder: switches the country snapshot card and its embed code. */
(function () {
  "use strict";
  var sel = document.getElementById("pc-rp-country");
  if (!sel) return;
  var img = document.getElementById("pc-rp-preview");
  var code = document.getElementById("pc-rp-country-code");
  var dl = document.getElementById("pc-rp-download");
  var guide = document.getElementById("pc-rp-guide");
  var plink = document.getElementById("pc-rp-preview-link");
  function snippet(slug, name) {
    return '<a href="https://pastcustoms.com/expat/' + slug + '"><img src="https://pastcustoms.com/assets/research-card-country-' + slug + '.svg?v=20261221b" width="680" height="420" alt="2027 US Expat Snapshot for ' + name + ' from Past Customs" loading="lazy" style="max-width:100%;height:auto"></a>\n<p>Source: <a href="https://pastcustoms.com/expat/' + slug + '">Past Customs 2027 Open Data: ' + name + '</a> (CC BY 4.0)</p>';
  }
  function update(push) {
    var slug = sel.value;
    var name = sel.options[sel.selectedIndex].textContent;
    img.src = "/assets/research-card-country-" + slug + ".svg?v=20261221b";
    img.alt = "2027 US Expat Snapshot: " + name;
    code.textContent = snippet(slug, name);
    dl.href = "/assets/research-card-country-" + slug + ".svg?v=20261221b";
    guide.href = "/expat/" + slug;
    plink.href = "/expat/" + slug;
    if (push && window.history && history.replaceState) history.replaceState(null, "", "/research/embed?country=" + slug);
  }
  sel.addEventListener("change", function () { update(true); });
  var q = /[?&]country=([a-z-]+)/.exec(window.location.search);
  if (q) {
    for (var i = 0; i < sel.options.length; i++) { if (sel.options[i].value === q[1]) { sel.selectedIndex = i; break; } }
  }
  update(false);
})();
