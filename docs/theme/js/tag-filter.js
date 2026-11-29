// Home-page tag filter. Selecting several tags shows posts that have ALL of them.
// The selection is mirrored in the URL (e.g. /#tags=python,statistics) so it can be shared.
(function () {
  const chips = Array.from(document.querySelectorAll('.tag-filter .chip'));
  const cards = Array.from(document.querySelectorAll('.post-card'));
  const clearBtn = document.querySelector('.tag-filter .clear-filter');
  const noMatch = document.querySelector('.no-match');
  if (!chips.length) return;

  const selected = new Set();

  function apply() {
    let visible = 0;
    cards.forEach(card => {
      const tags = (card.dataset.tags || '').split(' ');
      const show = [...selected].every(t => tags.includes(t));
      card.hidden = !show;
      if (show) visible++;
    });
    chips.forEach(c => c.setAttribute('aria-pressed', selected.has(c.dataset.tag)));
    clearBtn.hidden = selected.size === 0;
    noMatch.hidden = visible > 0;
    const hash = selected.size ? '#tags=' + [...selected].join(',') : '';
    history.replaceState(null, '', location.pathname + location.search + hash);
  }

  chips.forEach(chip => chip.addEventListener('click', () => {
    const t = chip.dataset.tag;
    selected.has(t) ? selected.delete(t) : selected.add(t);
    apply();
  }));
  clearBtn.addEventListener('click', () => { selected.clear(); apply(); });

  const m = location.hash.match(/^#tags=(.+)$/);
  if (m) {
    const known = new Set(chips.map(c => c.dataset.tag));
    decodeURIComponent(m[1]).split(',').filter(t => known.has(t)).forEach(t => selected.add(t));
    apply();
  }
})();
