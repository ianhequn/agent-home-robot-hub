(() => {
  const button = document.getElementById('language');
  const copyButton = document.getElementById('copy');
  const readme = document.getElementById('readme-link');
  const footerReadme = document.getElementById('footer-readme');
  const language = new URLSearchParams(location.search).get('lang') === 'en' ? 'en' : 'zh';

  function setLanguage(lang) {
    document.documentElement.lang = lang === 'en' ? 'en' : 'zh-CN';
    for (const element of document.querySelectorAll('[data-zh][data-en]')) {
      // The two headings intentionally contain a line break and highlighted span.
      if (element.matches('h2, .headline')) element.innerHTML = element.dataset[lang];
      else element.textContent = element.dataset[lang];
    }
    readme.href = 'https://github.com/ianhequn/agent-home-robot-hub/blob/main/skills/sensor-onboarding/' + (lang === 'en' ? 'README.md' : 'README.zh-CN.md');
    footerReadme.href = readme.href;
    button.innerHTML = lang === 'en' ? '中文 <span>↗</span>' : 'EN <span>↗</span>';
    button.setAttribute('aria-pressed', String(lang === 'en'));
    document.title = lang === 'en' ? 'sensor-onboarding · Make every observation accountable' : 'sensor-onboarding · 让感知反馈有据可查';
    history.replaceState(null, '', lang === 'en' ? '?lang=en' + location.hash : location.pathname + location.hash);
  }

  setLanguage(language);
  button.addEventListener('click', () => setLanguage(document.documentElement.lang === 'en' ? 'zh' : 'en'));
  copyButton.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(document.getElementById('command').textContent.trim());
      const lang = document.documentElement.lang === 'en' ? 'en' : 'zh';
      copyButton.textContent = lang === 'en' ? 'COPIED ✓' : '已复制 ✓';
      window.setTimeout(() => copyButton.textContent = copyButton.dataset[lang], 1800);
    } catch {
      copyButton.textContent = document.documentElement.lang === 'en' ? 'SELECT TEXT TO COPY' : '请选择文本复制';
    }
  });
})();
