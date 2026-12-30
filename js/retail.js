(() => {
  const report = document.getElementById('example');
  if (!report) return;
  const controls = report.querySelector('.stock-switch');
  const sections = [...controls.querySelectorAll('button')].map(button => ({
    button,
    view: document.getElementById(button.getAttribute('aria-controls'))
  }));

  function show(selected) {
    for (const {button, view} of sections) {
      button.setAttribute('aria-pressed', String(view === selected));
      view.hidden = view !== selected;
    }
  }

  function openLinkedSection() {
    const id = location.hash.slice(1);
    const selected = sections.find(({view}) => view.id === id);
    if (selected || id === report.id) {
      show(selected ? selected.view : sections[0].view);
      report.scrollIntoView({block: 'start', behavior: 'instant'});
    }
  }

  for (const {button, view} of sections) {
    button.addEventListener('click', () => {
      show(view);
      const url = new URL(location.href);
      url.hash = view === sections[0].view ? report.id : view.id;
      history.replaceState(null, '', url);
    });
  }
  controls.hidden = false;
  const print = report.querySelector('.print-report');
  print.addEventListener('click', () => window.print());
  print.hidden = false;
  window.addEventListener('hashchange', openLinkedSection);
  window.addEventListener('load', openLinkedSection);
  openLinkedSection();
})();
