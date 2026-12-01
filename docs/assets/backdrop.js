/* Only the surface around the original PNG changes. The page also works without JS. */
(() => {
  const root = document.documentElement;
  const control = document.getElementById('backdrop');
  if (!control) return;
  const cues = [...control.querySelectorAll('input[name="light"]')];
  const fromAddress = () => new URL(location.href).searchParams.get('light');
  const select = value => {
    const cue = cues.find(item => item.value === value) || cues.find(item => item.defaultChecked);
    if (!cue) return;
    cue.checked = true;
    root.dataset.light = cue.value;
  };
  select(fromAddress());
  control.hidden = false;
  control.addEventListener('change', event => {
    if (!cues.includes(event.target)) return;
    select(event.target.value);
    const url = new URL(location.href);
    if (event.target.value === 'dawn') url.searchParams.delete('light');
    else url.searchParams.set('light', event.target.value);
    try { history.replaceState(history.state, '', url); } catch { /* Offline file previews can disallow History API writes. */ }
  });
  addEventListener('popstate', () => select(fromAddress()));
})();
