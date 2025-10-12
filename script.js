const faqItems = document.querySelectorAll('.faq-item');
faqItems.forEach(item => {
  item.querySelector('h3').addEventListener('click', () => {
    const p = item.querySelector('p');
    p.style.display = p.style.display === 'block' ? 'none' : 'block';
  });
});
