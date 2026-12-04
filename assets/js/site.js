// LOMEQ — site interactions (no dependencies)
(function () {
  document.documentElement.classList.remove('no-js');

  // Mobile nav
  var toggle = document.querySelector('.nav-toggle');
  if (toggle) {
    toggle.addEventListener('click', function () {
      var open = document.body.classList.toggle('nav-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    document.querySelectorAll('.nav a').forEach(function (a) {
      a.addEventListener('click', function () {
        document.body.classList.remove('nav-open');
        toggle.setAttribute('aria-expanded', 'false');
      });
    });
  }

  // Reveal on scroll
  var els = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    els.forEach(function (el) { io.observe(el); });
  } else {
    els.forEach(function (el) { el.classList.add('in'); });
  }

  // Footer year
  document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });

  // Layers of protection
  var layersRoot = document.querySelector('[data-layers]');
  if (layersRoot) {
    var data = JSON.parse(document.getElementById('layers-data').textContent);
    var tabs = layersRoot.querySelectorAll('.layer-list button');
    var zones = layersRoot.querySelectorAll('.plan .zone');
    var panel = layersRoot.querySelector('.layer-panel');

    function select(i, focus) {
      tabs.forEach(function (t, j) {
        t.setAttribute('aria-selected', j === i ? 'true' : 'false');
        t.tabIndex = j === i ? 0 : -1;
      });
      zones.forEach(function (z, j) { z.classList.toggle('active', j === i); });
      var d = data[i];
      panel.innerHTML =
        '<div class="fade">' +
        '<p class="eyebrow">Layer ' + d.n + ' · ' + d.where + '</p>' +
        '<h3>' + d.title + '</h3>' +
        '<p style="margin-top:14px">' + d.text + '</p>' +
        '<ul>' + d.items.map(function (x) { return '<li>' + x + '</li>'; }).join('') + '</ul>' +
        '<a class="link-arrow" href="' + d.href + '">Explore ' + d.short + ' <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>' +
        '</div>';
      if (focus) tabs[i].focus();
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { select(i); });
      t.addEventListener('keydown', function (e) {
        if (e.key === 'ArrowDown' || e.key === 'ArrowRight') { e.preventDefault(); select((i + 1) % tabs.length, true); }
        if (e.key === 'ArrowUp' || e.key === 'ArrowLeft') { e.preventDefault(); select((i - 1 + tabs.length) % tabs.length, true); }
      });
    });
    zones.forEach(function (z, i) {
      z.addEventListener('click', function () { select(i); });
      z.addEventListener('keydown', function (e) {
        if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); select(i); }
      });
    });
    select(0);
  }

  // Enquiry form: compose an email or WhatsApp message (works on static hosting, no server needed)
  var form = document.querySelector('[data-enquiry]');
  if (form) {
    function compose() {
      var f = new FormData(form);
      var services = f.getAll('service');
      var lines = [
        'Name: ' + (f.get('name') || ''),
        'Company: ' + (f.get('company') || ''),
        'Phone: ' + (f.get('phone') || ''),
        'Email: ' + (f.get('email') || ''),
        'Site location: ' + (f.get('location') || ''),
        'Interested in: ' + (services.length ? services.join(', ') : '-'),
        '',
        (f.get('message') || '')
      ];
      return lines.join('\n');
    }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!form.reportValidity()) return;
      var subject = 'Enquiry from website: ' + (new FormData(form).get('name') || '');
      window.location.href = 'mailto:sales@lomeqme.com?cc=info@lomeqme.com&subject=' +
        encodeURIComponent(subject) + '&body=' + encodeURIComponent(compose());
    });
    var wa = form.querySelector('[data-wa]');
    if (wa) {
      wa.addEventListener('click', function () {
        if (!form.reportValidity()) return;
        window.open('https://wa.me/971507802706?text=' + encodeURIComponent('Hello LOMEQ,\n\n' + compose()), '_blank', 'noopener');
      });
    }
  }
})();
