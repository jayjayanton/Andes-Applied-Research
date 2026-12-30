/* The draft stays in the visitor's email client. Only the topic appears in the link. */
(() => {
  const section = document.getElementById('inquiry');
  const topic = document.getElementById('topic');
  const compose = document.getElementById('compose');
  const direct = document.getElementById('direct-email');
  const requested = new URL(location.href).searchParams.get('service');
  if ([...topic.options].some(option => option.value === requested)) topic.value = requested;

  function updateDraft() {
    const es = document.documentElement.lang === 'es';
    const evaluation = topic.value === 'evaluation';
    const contact = document.querySelector(evaluation ? '#contact-evaluation' : '#contact-general');
    const address = contact.querySelector('.contact-address');
    const name = evaluation ? 'Clemencia' : 'Jay';
    const title = topic.selectedOptions[0].textContent;
    const subject = 'Andes Applied Research — ' + title;
    const general = topic.value === 'general';
    const prompts = {
      digital: ['Who will use the application and what they need to do', 'Quién usará la aplicación y qué necesita hacer'],
      support: ['Figures to track and preferred reporting date', 'Indicadores y fecha de entrega deseada'],
      construction: ['Site location and type of project', 'Ubicación del predio y tipo de obra'],
      automation: ['Task and how often we repeat it', 'Tarea y frecuencia'],
      markets: ['Product, customer group and market of interest', 'Producto, clientes y mercado de interés']
    };
    const question = prompts[topic.value] || ['What we need to decide', 'Qué necesitamos resolver'];
    const body = es
      ? ['Hola, ' + name + ',', '', general ? 'Me gustaría saber cómo podrían ayudarnos con un proyecto.' : 'Me interesa el servicio de ' + title[0].toLowerCase() + title.slice(1) + '.', '',
         'Empresa u organización y ciudad: ', question[1] + ': ', 'Información disponible: ', 'Plazo estimado: ', '', 'Saludos,']
      : ['Hello ' + name + ',', '', general ? 'Could we discuss a project for our organization?' : 'Could we discuss ' + title[0].toLowerCase() + title.slice(1) + '?', '',
         'Business or organization and location: ', question[0] + ': ', 'Information available: ', 'Target date: ', '', 'Best,'];
    compose.href = address.href + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body.join('\r\n'));
    compose.textContent = (es ? 'Escribir a ' : 'Email ') + name;
    direct.href = address.href;
    direct.textContent = address.textContent;
    section.hidden = false;
  }

  topic.addEventListener('change', () => {
    const url = new URL(location.href);
    url.searchParams.set('service', topic.value);
    history.replaceState(null, '', url);
    updateDraft();
  });
  document.addEventListener('andes:lang', updateDraft);
  window.addEventListener('pageshow', updateDraft);
  updateDraft();
})();
