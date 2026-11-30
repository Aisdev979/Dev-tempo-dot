document.querySelectorAll('pre').forEach((block) => {
  const button = document.createElement('button');
  button.className = 'copy-button';
  button.textContent = 'Copy code';

  block.parentElement.insertBefore(button, block);

  button.addEventListener('click', async () => {
    const code = block.innerText;

    try {
      await navigator.clipboard.writeText(code);
      button.textContent = 'Copied!';
    } catch (error) {
      button.textContent = 'Copy unavailable';
    }

    setTimeout(() => {
      button.textContent = 'Copy code';
    }, 1800);
  });
});
