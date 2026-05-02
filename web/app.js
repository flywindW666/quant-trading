const sections = [
  { title: 'Start', items: [
    ['课程导航', 'COURSE.md'], ['README', 'README.md'], ['学习看板', 'learning-dashboard.md'], ['术语表', 'glossary.md']
  ]},
  { title: 'Weeks', items: [
    ['Week 01 数据处理', 'week-01-python-data.md'], ['Week 02 风险指标', 'week-02-risk-metrics.md'],
    ['Week 03 统计验证', 'week-03-statistics.md'], ['Week 04 回测', 'week-04-backtesting.md'],
    ['Week 05 趋势跟踪', 'week-05-trend-following.md'], ['Week 06 均值回归', 'week-06-mean-reversion.md'],
    ['Week 07 ETF轮动', 'week-07-etf-rotation.md'], ['Week 08 过拟合', 'week-08-overfitting.md'],
    ['Week 09 风控', 'week-09-risk-management.md'], ['Week 10 工程化', 'week-10-data-engineering.md'],
    ['Week 11 模拟盘', 'week-11-paper-trading.md'], ['Week 12 最终项目', 'week-12-final-project.md'],
    ['Bonus 多因子', 'week-13-multifactor-intro.md']
  ]},
  { title: 'Labs & Reports', items: [
    ['项目模板', 'project-template.md'], ['ETF报告样例', 'reports/etf-rotation-research-sample.md'],
    ['A股ETF报告样例', 'reports/cn-etf-rotation-research-sample.md'], ['A股指南', 'a-share/README.md']
  ]},
  { title: 'Checklists', items: [
    ['研究方法', 'docs/research-method.md'], ['回测检查', 'docs/backtest-checklist.md'],
    ['实盘检查', 'docs/live-trading-checklist.md'], ['A股数据源', 'docs/a-share-data-guide.md']
  ]}
];

function escapeHtml(s) {
  return s.replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
}

function mdToHtml(md) {
  const lines = md.replace(/\r\n/g, '\n').split('\n');
  let html = '', inCode = false, code = [], inTable = false;
  const closeTable = () => { if (inTable) { html += '</tbody></table>'; inTable = false; } };
  const inline = (s) => escapeHtml(s)
    .replace(/`([^`]+)`/g, '<code>$1</code>')
    .replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')
    .replace(/\[([^\]]+)\]\(([^)]+)\)/g, '<a href="$2">$1</a>');
  for (let i = 0; i < lines.length; i++) {
    const line = lines[i];
    if (line.startsWith('```')) {
      if (!inCode) { closeTable(); inCode = true; code = []; }
      else { html += `<pre><code>${escapeHtml(code.join('\n'))}</code></pre>`; inCode = false; }
      continue;
    }
    if (inCode) { code.push(line); continue; }
    if (!line.trim()) { closeTable(); continue; }
    if (/^#{1,6}\s+/.test(line)) {
      closeTable(); const n = line.match(/^#+/)[0].length; html += `<h${n}>${inline(line.replace(/^#{1,6}\s+/, ''))}</h${n}>`; continue;
    }
    if (line.startsWith('> ')) { closeTable(); html += `<blockquote>${inline(line.slice(2))}</blockquote>`; continue; }
    if (/^[-*]\s+/.test(line)) { closeTable(); html += `<ul><li>${inline(line.replace(/^[-*]\s+/, ''))}</li></ul>`; continue; }
    if (/^\d+\.\s+/.test(line)) { closeTable(); html += `<ol><li>${inline(line.replace(/^\d+\.\s+/, ''))}</li></ol>`; continue; }
    if (line.includes('|')) {
      const cells = line.split('|').map(x => x.trim()).filter(Boolean);
      const next = lines[i+1] || '';
      if (next.includes('---')) { closeTable(); html += '<table><thead><tr>' + cells.map(c => `<th>${inline(c)}</th>`).join('') + '</tr></thead><tbody>'; inTable = true; i++; continue; }
      if (inTable) { html += '<tr>' + cells.map(c => `<td>${inline(c)}</td>`).join('') + '</tr>'; continue; }
    }
    closeTable(); html += `<p>${inline(line)}</p>`;
  }
  closeTable();
  return html;
}

function buildNav() {
  const nav = document.getElementById('nav');
  nav.innerHTML = sections.map(sec => `
    <div class="nav-section"><h3>${sec.title}</h3>
      ${sec.items.map(([label, path]) => `<button data-doc="${path}">${label}</button>`).join('')}
    </div>`).join('');
}

async function loadDoc(path) {
  document.querySelectorAll('[data-doc]').forEach(x => x.classList.toggle('active', x.dataset.doc === path));
  const res = await fetch(path);
  if (!res.ok) throw new Error(`Cannot load ${path}`);
  const md = await res.text();
  const title = md.match(/^#\s+(.+)$/m)?.[1] || path;
  document.getElementById('page-title').textContent = title;
  document.getElementById('page-subtitle').textContent = path;
  document.getElementById('content').innerHTML = mdToHtml(md);
  location.hash = path;
}

document.addEventListener('click', e => {
  const el = e.target.closest('[data-doc]');
  if (!el) return;
  e.preventDefault();
  loadDoc(el.dataset.doc).catch(err => document.getElementById('content').innerHTML = `<pre>${escapeHtml(err.message)}</pre>`);
});

buildNav();
loadDoc(decodeURIComponent(location.hash.slice(1)) || 'COURSE.md');
