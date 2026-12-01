const search = document.getElementById('search');
const tagFilter = document.getElementById('tagFilter');
const status = document.getElementById('status');
const refreshBtn = document.getElementById('refreshBtn');
const cards = [...document.querySelectorAll('.quote')];

function applyFilters() {
  const q = search.value.toLowerCase().trim();
  const tag = tagFilter.value.toLowerCase();
  let visible = 0;
  cards.forEach(card => {
    const text = card.dataset.text || '';
    const author = card.dataset.author || '';
    const tags = card.dataset.tags || '';
    const matchQ = !q || text.includes(q) || author.includes(q);
    const matchTag = !tag || tags.split(',').includes(tag);
    const show = matchQ && matchTag;
    card.style.display = show ? '' : 'none';
    if (show) visible++;
  });
  status.textContent = `Showing ${visible} quote${visible === 1 ? '' : 's'}`;
}

search.addEventListener('input', applyFilters);
tagFilter.addEventListener('change', applyFilters);

refreshBtn.addEventListener('click', async () => {
  refreshBtn.disabled = true;
  status.textContent = 'Refreshing scrape...';
  try {
    const res = await fetch('/api/refresh', { method: 'POST' });
    const data = await res.json();
    status.textContent = `Refreshed ${data.count} quotes. Reloading...`;
    setTimeout(() => window.location.reload(), 600);
  } catch (e) {
    status.textContent = 'Refresh failed. Check server logs.';
    refreshBtn.disabled = false;
  }
});
