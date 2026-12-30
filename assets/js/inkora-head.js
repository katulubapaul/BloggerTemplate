/*! INKORA 1.1.0 | MIT | colour mode bootstrap */
(function (d) {
  var h = d.documentElement;
  var scheme = h.getAttribute('data-scheme') || 'auto';
  var theme = null;
  h.className = h.className.replace(/\bno-js\b/, 'js');
  try { theme = localStorage.getItem('inkora-theme'); } catch (e) {}
  if (theme !== 'light' && theme !== 'dark') {
    theme = scheme === 'auto'
      ? (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light')
      : scheme;
  }
  h.setAttribute('data-theme', theme);
})(document);
