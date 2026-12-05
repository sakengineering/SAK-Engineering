(function () {
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      document.body.classList.toggle("nav-open", open);
    });
    nav.querySelectorAll("a").forEach(function (link) {
      link.addEventListener("click", function () {
        nav.classList.remove("is-open");
        toggle.setAttribute("aria-expanded", "false");
        document.body.classList.remove("nav-open");
      });
    });
  }

  document.querySelectorAll("[data-filter]").forEach(function (button) {
    button.addEventListener("click", function () {
      var filter = button.getAttribute("data-filter");
      document.querySelectorAll("[data-filter]").forEach(function (item) {
        item.setAttribute("aria-pressed", item === button ? "true" : "false");
      });
      document.querySelectorAll("[data-status]").forEach(function (card) {
        var status = card.getAttribute("data-status");
        card.hidden = filter !== "all" && status !== filter;
      });
    });
  });

  var form = document.getElementById("enquiry");
  if (form) {
    form.addEventListener("submit", function (event) {
      event.preventDefault();
      var data = new FormData(form);
      var lines = [
        "SAK Engineering enquiry",
        "Name: " + (data.get("name") || ""),
        "Organisation: " + (data.get("organisation") || ""),
        "Phone: " + (data.get("phone") || ""),
        "This is about: " + (data.get("interest") || ""),
        "",
        String(data.get("message") || "")
      ];
      var url = "https://wa.me/923095887570?text=" + encodeURIComponent(lines.join("\n"));
      window.location.href = url;
    });
  }

  var interest = document.getElementById("interest");
  if (interest && window.URLSearchParams) {
    var service = new URLSearchParams(window.location.search).get("service");
    var serviceMap = {
      fabrication: "Mechanical fabrication",
      piping: "Piping or pipeline",
      canopies: "Fuel-station canopy",
      shades: "Parking or workshop shade",
      solar: "Solar structure or installation",
      gas: "Gas-plant mechanical works",
      sheds: "Shed, tank, or other steel",
      tanks: "Shed, tank, or other steel"
    };
    if (service && serviceMap[service]) {
      interest.value = serviceMap[service];
    }
  }

  var copyButton = document.querySelector("[data-copy-target]");
  if (copyButton) {
    copyButton.addEventListener("click", function () {
      var target = document.querySelector(copyButton.getAttribute("data-copy-target"));
      var note = document.querySelector(".copy-note");
      if (!target) return;
      var text = target.innerText.trim();
      function done(message) {
        if (note) note.textContent = message;
      }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(function () {
          done("Copied. Paste it into a tender file or an answer.");
        }).catch(function () {
          done("Select the paragraph and copy it.");
        });
      } else {
        done("Select the paragraph and copy it.");
      }
    });
  }
})();
