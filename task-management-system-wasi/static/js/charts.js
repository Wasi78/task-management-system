/* charts.js — Dashboard charts */

(function () {
  'use strict';

  const isDark = document.body.classList.contains('dark-mode');
  const gridColor = isDark ? 'rgba(255,255,255,.06)' : 'rgba(0,0,0,.06)';
  const textColor = isDark ? '#8B90A8' : '#9CA3AF';

  /* ── Sparklines ── */
  function sparkline(id, color, data) {
    const ctx = document.getElementById(id);
    if (!ctx) return;
    new Chart(ctx, {
      type: 'line',
      data: {
        labels: data.map((_, i) => i),
        datasets: [{
          data,
          borderColor: color,
          borderWidth: 2,
          fill: true,
          backgroundColor: color + '22',
          tension: 0.4,
          pointRadius: 0,
        }]
      },
      options: {
        responsive: true,
        plugins: { legend: { display: false }, tooltip: { enabled: false } },
        scales: { x: { display: false }, y: { display: false } },
        animation: false,
      }
    });
  }

  sparkline('sparkline1', '#6366F1', [60, 75, 68, 82, 90, 85, 100, 110, 120, 135]);
  sparkline('sparkline2', '#E85D24', [180, 160, 175, 155, 170, 160, 165, 170, 160, 167]);
  sparkline('sparkline3', '#3B82F6', [5, 6, 7, 8, 9, 8, 10, 11, 11, 12]);

  /* ── Productivity Line Chart ── */
  fetch('/dashboard/api/productivity/')
    .then(r => r.json())
    .then(json => {
      const ctx = document.getElementById('productivityChart');
      if (!ctx) return;

      new Chart(ctx, {
        type: 'line',
        data: {
          labels: json.labels,
          datasets: [{
            label: 'Productivity %',
            data: json.data,
            borderColor: '#E85D24',
            borderWidth: 2.5,
            fill: true,
            backgroundColor: 'rgba(232,93,36,.08)',
            tension: 0.45,
            pointRadius: 3,
            pointHoverRadius: 6,
            pointBackgroundColor: '#E85D24',
            pointBorderColor: '#fff',
            pointBorderWidth: 2,
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          interaction: { intersect: false, mode: 'index' },
          plugins: {
            legend: { display: false },
            tooltip: {
              backgroundColor: '#1A1D27',
              titleColor: '#F0F2F8',
              bodyColor: '#8B90A8',
              borderColor: '#2D3148',
              borderWidth: 1,
              padding: 10,
              callbacks: {
                title: items => items[0].label,
                label: item => `Productivity: ${item.raw}%`,
              }
            }
          },
          scales: {
            x: {
              grid: { color: gridColor, drawBorder: false },
              ticks: { color: textColor, font: { size: 12 } },
            },
            y: {
              min: 0, max: 100,
              grid: { color: gridColor, drawBorder: false },
              ticks: {
                color: textColor,
                font: { size: 12 },
                callback: v => v + '%',
                stepSize: 25,
              }
            }
          }
        }
      });
    })
    .catch(() => {
      /* Fallback with demo data if API not available */
      const ctx = document.getElementById('productivityChart');
      if (!ctx) return;
      new Chart(ctx, {
        type: 'line',
        data: {
          labels: ['Dec', 'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
          datasets: [{
            label: 'Productivity %',
            data: [35, 45, 40, 55, 81, 70, 75],
            borderColor: '#E85D24',
            borderWidth: 2.5,
            fill: true,
            backgroundColor: 'rgba(232,93,36,.08)',
            tension: 0.45,
            pointRadius: 3,
            pointHoverRadius: 6,
            pointBackgroundColor: '#E85D24',
            pointBorderColor: '#fff',
            pointBorderWidth: 2,
          }]
        },
        options: {
          responsive: true, maintainAspectRatio: false,
          plugins: { legend: { display: false } },
          scales: {
            x: { grid: { color: gridColor }, ticks: { color: textColor, font: { size: 12 } } },
            y: {
              min: 0, max: 100,
              grid: { color: gridColor },
              ticks: { color: textColor, font: { size: 12 }, callback: v => v + '%', stepSize: 25 }
            }
          }
        }
      });
    });

  /* ── Workload Donut ── */
  fetch('/dashboard/api/workload/')
    .then(r => r.json())
    .then(json => buildDonut(json))
    .catch(() => buildDonut({ labels: ['Design', 'Development', 'QA', 'Marketing'], data: [10, 14, 7, 6], total: 37 }));

  function buildDonut(json) {
    const ctx = document.getElementById('workloadChart');
    if (!ctx) return;

    const total = json.total || json.data.reduce((a, b) => a + b, 0);
    const el = document.getElementById('donutTotal');
    if (el) el.textContent = total;

    new Chart(ctx, {
      type: 'doughnut',
      data: {
        labels: json.labels,
        datasets: [{
          data: json.data,
          backgroundColor: ['#4285F4', '#5C6BC0', '#34A853', '#EA4335'],
          borderWidth: 3,
          borderColor: isDark ? '#1A1D27' : '#FFFFFF',
          hoverOffset: 4,
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: true,
        cutout: '72%',
        plugins: {
          legend: { display: false },
          tooltip: {
            backgroundColor: '#1A1D27',
            titleColor: '#F0F2F8',
            bodyColor: '#8B90A8',
            borderColor: '#2D3148',
            borderWidth: 1,
            callbacks: { label: item => ` ${item.label}: ${item.raw}` }
          }
        }
      }
    });
  }

})();
