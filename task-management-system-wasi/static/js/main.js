/* main.js — global UI behaviour */

(function () {
  'use strict';

  /* ── Theme ── */
  const THEME_KEY = 'itg-theme';

  function applyTheme(theme) {
    const body = document.getElementById('appBody');
    const lightBtn = document.getElementById('lightBtn');
    const darkBtn = document.getElementById('darkBtn');
    const label = document.querySelector('.theme-label');

    if (!body) return;

    if (theme === 'dark') {
      body.classList.add('dark-mode');
      body.classList.remove('light-mode');
      if (lightBtn) lightBtn.classList.remove('active');
      if (darkBtn) darkBtn.classList.add('active');
      if (label) label.textContent = 'Dark Mode';
    } else {
      body.classList.remove('dark-mode');
      body.classList.add('light-mode');
      if (lightBtn) lightBtn.classList.add('active');
      if (darkBtn) darkBtn.classList.remove('active');
      if (label) label.textContent = 'Light Mode';
    }
    localStorage.setItem(THEME_KEY, theme);
  }

  window.setTheme = applyTheme;

  // Apply saved theme on load
  const saved = localStorage.getItem(THEME_KEY) || 'light';
  applyTheme(saved);

  /* ── Sidebar toggle ── */
  const toggleBtn = document.getElementById('sidebarToggle');
  const sidebar = document.getElementById('sidebar');
  if (toggleBtn && sidebar) {
    toggleBtn.addEventListener('click', () => {
      sidebar.classList.toggle('collapsed');
    });
  }

  /* ── Auto-dismiss alerts ── */
  document.querySelectorAll('.alert').forEach(el => {
    setTimeout(() => el.style.opacity = '0', 4000);
    setTimeout(() => el.remove(), 4400);
  });

  /* ── Active nav highlight ── */
  const current = window.location.pathname;
  document.querySelectorAll('.nav-item').forEach(link => {
    if (link.href && link.href.includes(current) && current !== '/') {
      link.classList.add('active');
    }
  });

})();
