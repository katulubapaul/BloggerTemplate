/*! INKORA 1.1.0 | MIT | https://github.com/katulubapaul/BloggerTemplate */
/*
  Progressive enhancements for the INKORA Blogger theme.
  Everything essential (posts, navigation, search, pagination, comments) works
  without this script; it adds the mobile menu, the search panel, the colour
  mode switch, reading time, related posts and homepage topic sections.

  Edit this file, then run `python3 tools/build.py` to copy it into inkora.xml.
  Note: never write two closing square brackets followed by ">" in this file.
*/
(function () {
  'use strict';

  var d = document;
  var html = d.documentElement;
  var body = d.body;
  var THEME_KEY = 'inkora-theme';

  function $(sel, root) { return (root || d).querySelector(sel); }
  function $$(sel, root) { return Array.prototype.slice.call((root || d).querySelectorAll(sel)); }

  function readConfig() {
    var el = d.getElementById('ink-config');
    try { return el ? JSON.parse(el.textContent) : {}; } catch (e) { return {}; }
  }
  var config = readConfig();
  var t = config.i18n || {};
  function str(key, fallback) { return t[key] || fallback; }

  /* --------------------------------------------------------------- Colour mode */
  var themeBtn = $('.ink-theme-toggle');
  var media = window.matchMedia ? window.matchMedia('(prefers-color-scheme: dark)') : null;

  function storedTheme() {
    try { return localStorage.getItem(THEME_KEY); } catch (e) { return null; }
  }

  function syncThemeUI() {
    var dark = html.getAttribute('data-theme') === 'dark';
    if (themeBtn) {
      themeBtn.setAttribute('aria-pressed', dark ? 'true' : 'false');
      themeBtn.setAttribute('aria-label', dark ? str('toLight', 'Switch to light mode') : str('toDark', 'Switch to dark mode'));
    }
    var meta = $('meta[name="theme-color"]');
    if (meta) meta.setAttribute('content', getComputedStyle(body).backgroundColor);
  }

  function setTheme(theme, persist) {
    html.setAttribute('data-theme', theme);
    if (persist) { try { localStorage.setItem(THEME_KEY, theme); } catch (e) { /* private mode */ } }
    syncThemeUI();
  }

  if (themeBtn) {
    themeBtn.addEventListener('click', function () {
      setTheme(html.getAttribute('data-theme') === 'dark' ? 'light' : 'dark', true);
    });
  }
  if (media) {
    var onSchemeChange = function (e) {
      var stored = storedTheme();
      if (html.getAttribute('data-scheme') === 'auto' && stored !== 'light' && stored !== 'dark') {
        setTheme(e.matches ? 'dark' : 'light', false);
      }
    };
    if (media.addEventListener) media.addEventListener('change', onSchemeChange);
    else if (media.addListener) media.addListener(onSchemeChange);
  }
  syncThemeUI();

  /* --------------------------------------------------------------- Mobile menu */
  var nav = d.getElementById('ink-nav');
  var menuBtn = $('.ink-menu-toggle');
  var closeBtn = $('.ink-nav__close');
  var backdrop = $('.ink-backdrop');
  var desktop = window.matchMedia ? window.matchMedia('(min-width: 900px)') : null;
  var FOCUSABLE = 'a[href], button:not([disabled]), input:not([disabled]), select, textarea, [tabindex]:not([tabindex="-1"])';

  function navIsOpen() { return html.classList.contains('ink-nav-open'); }

  function openNav() {
    if (!nav) return;
    html.classList.add('ink-nav-open');
    nav.setAttribute('role', 'dialog');
    nav.setAttribute('aria-modal', 'true');
    menuBtn.setAttribute('aria-expanded', 'true');
    menuBtn.setAttribute('aria-label', str('closeMenu', 'Close menu'));
    var first = $(FOCUSABLE, nav);
    if (first) setTimeout(function () { first.focus(); }, 50);
  }

  function closeNav(returnFocus) {
    if (!nav || !navIsOpen()) return;
    html.classList.remove('ink-nav-open');
    nav.removeAttribute('role');
    nav.removeAttribute('aria-modal');
    menuBtn.setAttribute('aria-expanded', 'false');
    menuBtn.setAttribute('aria-label', str('openMenu', 'Open menu'));
    if (returnFocus) menuBtn.focus();
  }

  if (nav && menuBtn) {
    menuBtn.addEventListener('click', function () { navIsOpen() ? closeNav(true) : openNav(); });
    if (closeBtn) closeBtn.addEventListener('click', function () { closeNav(true); });
    if (backdrop) backdrop.addEventListener('click', function () { closeNav(true); });
    nav.addEventListener('keydown', function (e) {
      if (!navIsOpen() || e.key !== 'Tab') return;
      var items = $$(FOCUSABLE, nav).filter(function (el) { return el.offsetParent !== null; });
      if (!items.length) return;
      var first = items[0];
      var last = items[items.length - 1];
      if (e.shiftKey && d.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && d.activeElement === last) { e.preventDefault(); first.focus(); }
    });
    if (desktop) {
      var onDesktop = function (e) { if (e.matches) closeNav(false); };
      if (desktop.addEventListener) desktop.addEventListener('change', onDesktop);
      else if (desktop.addListener) desktop.addListener(onDesktop);
    }
  }

  // Mark the menu link of the current page (covers Link List menus and relative links).
  if (nav && !$('[aria-current="page"]', nav)) {
    var here = location.pathname.replace(/\/+$/, '') || '/';
    $$('a[href]', nav).forEach(function (link) {
      if (link.host !== location.host) return;
      var path = link.pathname.replace(/\/+$/, '') || '/';
      if (path === here && (path !== '/search' || link.search === location.search)) {
        link.setAttribute('aria-current', 'page');
        if (link.parentNode.tagName === 'LI') link.parentNode.classList.add('is-current');
      }
    });
  }

  /* --------------------------------------------------------------- Search panel */
  var searchBtn = $('.ink-search-toggle');
  var searchPanel = d.getElementById('ink-search-panel');

  function closeSearch(returnFocus) {
    if (!searchPanel || searchPanel.hidden) return;
    searchPanel.hidden = true;
    searchBtn.setAttribute('aria-expanded', 'false');
    if (returnFocus) searchBtn.focus();
  }

  if (searchBtn && searchPanel) {
    searchBtn.addEventListener('click', function () {
      if (searchPanel.hidden) {
        closeNav(false);
        searchPanel.hidden = false;
        searchBtn.setAttribute('aria-expanded', 'true');
        var input = $('input', searchPanel);
        if (input) input.focus();
      } else {
        closeSearch(true);
      }
    });
  }

  d.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape' && e.key !== 'Esc') return;
    if (navIsOpen()) closeNav(true);
    else closeSearch(true);
  });

  /* --------------------------------------------------------------- Article */
  var article = $('.ink-post');
  var prose = article ? $('.ink-prose', article) : null;

  // Reading time
  if (prose) {
    var text = (prose.textContent || '').trim();
    var words = text ? text.split(/\s+/).length : 0;
    // Count CJK characters separately: they are not separated by spaces.
    var cjk = (text.match(/[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]/g) || []).length;
    var minutes = Math.max(1, Math.round((words + cjk / 2) / (Number(config.wordsPerMinute) || 220)));
    $$('[data-ink-readtime]').forEach(function (el) { el.textContent = minutes + ' ' + str('minRead', 'min read'); });
  }

  // Images and links in the article body
  if (prose) {
    $$('img', prose).forEach(function (img, i) {
      if (i > 1 && !img.hasAttribute('loading')) img.setAttribute('loading', 'lazy');
      if (!img.hasAttribute('decoding')) img.setAttribute('decoding', 'async');
    });
    $$('a[target="_blank"]', prose).forEach(function (a) {
      var rel = (a.getAttribute('rel') || '').split(/\s+/);
      if (rel.indexOf('noopener') < 0) rel.push('noopener');
      a.setAttribute('rel', rel.join(' ').trim());
    });
  }

  // Reading progress
  var progress = $('.ink-progress');
  if (progress && article) {
    var ticking = false;
    var update = function () {
      ticking = false;
      var rect = article.getBoundingClientRect();
      var total = rect.height - window.innerHeight;
      var p = total > 0 ? Math.min(1, Math.max(0, -rect.top / total)) : 1;
      progress.style.transform = 'scaleX(' + p.toFixed(4) + ')';
    };
    var onScroll = function () { if (!ticking) { ticking = true; window.requestAnimationFrame(update); } };
    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', onScroll);
    update();
  }

  /* --------------------------------------------------------------- Sharing */
  var live = d.createElement('div');
  live.className = 'ink-sr-only';
  live.setAttribute('aria-live', 'polite');
  body.appendChild(live);

  function announce(msg) { live.textContent = ''; setTimeout(function () { live.textContent = msg; }, 30); }

  function copyText(value) {
    if (navigator.clipboard && window.isSecureContext) return navigator.clipboard.writeText(value);
    return new Promise(function (resolve, reject) {
      var area = d.createElement('textarea');
      area.value = value;
      area.setAttribute('readonly', '');
      area.style.position = 'fixed';
      area.style.opacity = '0';
      body.appendChild(area);
      area.select();
      try { d.execCommand('copy') ? resolve() : reject(); } catch (e) { reject(e); }
      body.removeChild(area);
    });
  }

  $$('.ink-share__copy').forEach(function (btn) {
    btn.hidden = false;
    btn.addEventListener('click', function () {
      copyText(btn.getAttribute('data-url') || location.href).then(function () {
        btn.classList.add('is-done');
        btn.setAttribute('aria-label', str('copied', 'Link copied'));
        announce(str('copied', 'Link copied'));
        setTimeout(function () {
          btn.classList.remove('is-done');
          btn.setAttribute('aria-label', str('copyLink', 'Copy link'));
        }, 2000);
      }, function () { /* clipboard refused: nothing to do */ });
    });
  });

  if (navigator.share) {
    $$('.ink-share__native').forEach(function (btn) {
      btn.hidden = false;
      btn.addEventListener('click', function () {
        navigator.share({ title: btn.getAttribute('data-title') || d.title, url: btn.getAttribute('data-url') || location.href })
          .catch(function () { /* dismissed */ });
      });
    });
  }

  // Mail clients show "+" literally: use %20 for spaces in mailto links.
  $$('[data-ink-mailto]').forEach(function (a) { a.href = a.href.replace(/\+/g, '%20'); });

  /* --------------------------------------------------------------- Feeds */
  var ratioClass = (body.className.match(/ink-ratio-(\d)/) || [])[1];
  var RATIOS = { '1': [3, 2], '2': [16, 9], '3': [4, 3], '4': [1, 1] };
  var ratio = RATIOS[ratioClass || '1'];
  var locale = (html.getAttribute('lang') || 'en').replace('_', '-');
  var dateFormat = null;
  try { dateFormat = new Intl.DateTimeFormat(locale, { year: 'numeric', month: 'short', day: 'numeric' }); } catch (e) { /* old browser */ }

  function resizeThumb(url, width) {
    if (!url) return '';
    var height = Math.round(width * ratio[1] / ratio[0]);
    var size = 'w' + width + '-h' + height + '-p-k-no-nu';
    if (/\/s\d+(-c)?\//.test(url)) return url.replace(/\/s\d+(-c)?\//, '/' + size + '/');
    if (/=s\d+(-c)?$/.test(url)) return url.replace(/=s\d+(-c)?$/, '=' + size);
    if (/ytimg\.com|img\.youtube\.com/.test(url)) return url.replace(/\/default\.jpg/, '/hqdefault.jpg');
    return url;
  }

  function parseEntry(entry) {
    var alt = (entry.link || []).filter(function (l) { return l.rel === 'alternate'; })[0];
    var id = ((entry.id && entry.id.$t) || '').split('.post-')[1] || '';
    var summary = (entry.summary && entry.summary.$t) || '';
    var author = entry.author && entry.author[0] && entry.author[0].name ? entry.author[0].name.$t : '';
    return {
      id: id,
      url: alt ? alt.href : '#',
      title: (entry.title && entry.title.$t) || str('untitled', 'Untitled'),
      summary: summary.length > 160 ? summary.slice(0, 157).replace(/\s+\S*$/, '') + '…' : summary,
      image: entry.media$thumbnail ? entry.media$thumbnail.url : '',
      published: (entry.published && entry.published.$t) || '',
      label: entry.category && entry.category[0] ? entry.category[0].term : '',
      author: author === 'Unknown' ? '' : author
    };
  }

  function el(tag, cls, textValue) {
    var node = d.createElement(tag);
    if (cls) node.className = cls;
    if (textValue != null) node.textContent = textValue;
    return node;
  }

  function buildCard(post, opts) {
    var card = el('article', post.image ? 'ink-card' : 'ink-card ink-card--text');
    if (opts.small) card.className += ' ink-card--small';
    if (post.image) {
      var media = el('a', 'ink-card__media');
      media.href = post.url;
      media.tabIndex = -1;
      media.setAttribute('aria-hidden', 'true');
      var img = el('img');
      img.src = resizeThumb(post.image, 640);
      img.alt = '';
      img.loading = 'lazy';
      img.decoding = 'async';
      img.width = 640;
      img.height = Math.round(640 * ratio[1] / ratio[0]);
      media.appendChild(img);
      card.appendChild(media);
    }
    if (post.label && opts.showLabel) {
      var kicker = el('a', 'ink-kicker', post.label);
      kicker.href = '/search/label/' + encodeURIComponent(post.label);
      card.appendChild(kicker);
    }
    var title = el(opts.heading || 'h3', 'ink-card__title');
    var link = el('a', null, post.title);
    link.href = post.url;
    title.appendChild(link);
    card.appendChild(title);
    if (post.summary && !opts.small) card.appendChild(el('p', 'ink-card__excerpt', post.summary));
    var meta = el('div', 'ink-meta');
    if (post.author) meta.appendChild(el('span', 'ink-meta__author', post.author));
    if (post.published) {
      var time = el('time', null, dateFormat ? dateFormat.format(new Date(post.published)) : post.published.slice(0, 10));
      time.setAttribute('datetime', post.published);
      meta.appendChild(time);
    }
    card.appendChild(meta);
    return card;
  }

  function feedUrl(label, max) {
    return '/feeds/posts/summary' + (label ? '/-/' + encodeURIComponent(label) : '') +
      '?alt=json&orderby=published&max-results=' + max;
  }

  function fetchPosts(label, max) {
    return fetch(feedUrl(label, max), { credentials: 'same-origin' })
      .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(function (data) { return ((data.feed && data.feed.entry) || []).map(parseEntry); });
  }

  // Run fn once the node is near the viewport or has been scrolled past.
  // A scroll check (rather than IntersectionObserver) also catches readers
  // who jump straight past the node with the End key or an anchor link.
  function whenVisible(node, fn) {
    var done = false;
    var check = function () {
      if (done || node.getBoundingClientRect().top > window.innerHeight + 400) return;
      done = true;
      window.removeEventListener('scroll', check);
      window.removeEventListener('resize', check);
      fn();
    };
    window.addEventListener('scroll', check, { passive: true });
    window.addEventListener('resize', check);
    check();
  }

  function labelFromSection(section) {
    var url = section.getAttribute('data-ink-url') || '';
    var match = url.match(/\/search\/label\/([^?#/]+)/);
    if (match) {
      try { return decodeURIComponent(match[1].replace(/\+/g, ' ')); } catch (e) { return match[1]; }
    }
    return section.getAttribute('data-ink-label') || '';
  }

  // Homepage topic sections
  // All sections load together once the block nears the viewport, so a reader
  // who jumps past one (End key, anchor link) never leaves it unloaded.
  function loadTopic(section) {
    var grid = $('.ink-topic__grid', section);
    var max = Number(section.getAttribute('data-ink-max')) || 4;
    (function () {
      fetchPosts(labelFromSection(section), max).then(function (posts) {
        if (!posts.length) { section.hidden = true; return; }
        grid.textContent = '';
        posts.forEach(function (p) { grid.appendChild(buildCard(p, { heading: 'h3', small: true })); });
      }).catch(function () {
        grid.textContent = '';
        var msg = el('p', 'ink-topic__error', str('loadError', 'These articles could not be loaded.') + ' ');
        var more = $('.ink-section-title__more', section);
        if (more) {
          var a = el('a', null, str('browse', 'Browse all'));
          a.href = more.href;
          msg.appendChild(a);
        }
        grid.appendChild(msg);
      });
    })();
  }
  var topics = $$('.ink-topic');
  if (topics.length) {
    whenVisible(topics[0].parentNode, function () { topics.forEach(loadTopic); });
  }

  // Related posts on articles
  var related = d.getElementById('ink-related');
  if (related) {
    var postId = related.getAttribute('data-ink-post');
    var wanted = Number(related.getAttribute('data-ink-max')) || Number(config.relatedCount) || 3;
    var labels = $$('.ink-related__label', related).map(function (s) { return s.getAttribute('data-label'); }).filter(Boolean);
    var grid = $('.ink-related__grid', related);
    whenVisible($('.ink-article__footer') || related, function () {
      var seen = {};
      var picked = [];
      seen[postId] = true;
      var next = function (i) {
        if (picked.length >= wanted || i >= labels.length || i > 2) return Promise.resolve();
        return fetchPosts(labels[i], wanted + 1).then(function (posts) {
          posts.forEach(function (p) {
            if (!seen[p.id] && picked.length < wanted) { seen[p.id] = true; picked.push(p); }
          });
          return next(i + 1);
        });
      };
      next(0).then(function () {
        if (!picked.length) return;
        picked.forEach(function (p) { grid.appendChild(buildCard(p, { heading: 'h3', showLabel: true })); });
        related.hidden = false;
      }).catch(function () { /* keep the section hidden */ });
    });
  }

  /* --------------------------------------------------------------- Small things */
  // Hide the frame of images that fail to load.
  d.addEventListener('error', function (e) {
    var target = e.target;
    if (target && target.tagName === 'IMG') {
      var frame = target.closest('.ink-card__media, .ink-hero__media, .ink-popular__thumb');
      if (frame) frame.classList.add('is-broken');
    }
  }, true);

  $$('[data-ink-year]').forEach(function (node) { node.textContent = String(new Date().getFullYear()); });
})();
