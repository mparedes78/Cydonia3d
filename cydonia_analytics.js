/* FEAT-059: early GTM bootstrap; analytics event requires opt-in. */
(function () {
  "use strict";
  const allowed = location.protocol === "https:" &&
    location.hostname === "mparedes78.github.io" &&
    location.pathname.startsWith("/Cydonia3d/") &&
    !location.search && !location.hash;
  if (!allowed || window.__cydoniaAnalytics059) return;
  window.__cydoniaAnalytics059 = true;
  const key = "cydonia.analytics.consent.v1";
  const id = "GTM-NLMN7FKW";
  let loaded = false;
  let analyticsEnabled = false;
  function read() { try { return localStorage.getItem(key); } catch (_) { return null; } }
  function write(value) { try { localStorage.setItem(key, value); } catch (_) {} }
  function load() {
    if (loaded) return;
    loaded = true;
    window.dataLayer = window.dataLayer || [];
    function gtag() { window.dataLayer.push(arguments); }
    window.gtag = window.gtag || gtag;
    gtag("consent", "default", {analytics_storage:"denied", ad_storage:"denied",
      ad_user_data:"denied", ad_personalization:"denied"});
    gtag("js", new Date());
    window.dataLayer.push({"gtm.start": Date.now(), event:"gtm.js"});
    const script = document.createElement("script");
    script.async = true;
    script.src = "https://www.googletagmanager.com/gtm.js?id=" + id;
    document.head.appendChild(script);
  }
  function enableAnalytics() {
    if (analyticsEnabled) return;
    analyticsEnabled = true;
    window.gtag("consent", "update", {analytics_storage:"granted", ad_storage:"denied",
      ad_user_data:"denied", ad_personalization:"denied"});
    window.dataLayer.push({event:"cydonia_analytics_consent_granted"});
  }
  // Load the container on the public site with all consent denied.
  // The GA4 tag MUST use the custom event above AND require analytics_storage.
  load();
  if (read() === "allow") enableAnalytics();
  function init() {
    const panel = document.createElement("section");
    panel.setAttribute("aria-label", "Analytics preferences");
    panel.style.cssText = "box-sizing:border-box;font:14px system-ui;padding:10px 16px;color:#eee;background:#20282a;border-top:1px solid #465055;display:flex;gap:10px;align-items:center;flex-wrap:wrap";
    const note = document.createElement("span");
    const accept = document.createElement("button");
    const decline = document.createElement("button");
    const settings = document.createElement("button");
    const privacy = document.createElement("a");
    privacy.href = "analytics_privacy.html";
    privacy.textContent = "Analytics privacy";
    privacy.style.color = "#9ad5ff";
    accept.type = decline.type = settings.type = "button";
    accept.textContent = "Allow analytics";
    decline.textContent = "No thanks";
    settings.textContent = "Analytics preferences";
    function render(choice, show) {
      note.textContent = show ? "Google Tag Manager connects on page load. Optional Google Analytics measures visits after permission. Research tools work without analytics." :
        (choice === "allow" ? "Analytics allowed" : "Analytics disabled");
      accept.hidden = !show;
      decline.hidden = !show;
      settings.hidden = show;
    }
    accept.addEventListener("click", function () {
      write("allow"); enableAnalytics(); render("allow", false);
    });
    decline.addEventListener("click", function () {
      write("deny");
      if (analyticsEnabled) {
        if (typeof window.gtag === "function") window.gtag("consent", "update", {
          analytics_storage:"denied",ad_storage:"denied",ad_user_data:"denied",ad_personalization:"denied"
        });
        location.reload();
      } else render("deny", false);
    });
    settings.addEventListener("click", function () { render(read(), true); });
    panel.append(note, accept, decline, settings, privacy);
    document.body.insertBefore(panel, document.body.firstChild);
    const choice = read();
    render(choice, choice !== "allow" && choice !== "deny");
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init, {once:true});
  else init();
})();
