// Win #1: Toggle a highlight with text feedback
const btn = document.querySelector('#actionBtn');

btn.addEventListener('click', () => {
  // Toggle the highlight class on the body
  const isOn = document.body.classList.toggle('highlight');
  
  // Update the button text based on the result (true or false)
  btn.textContent = isOn ? 'Turn highlight off' : 'Click Me!';
});

// Win #2: Uluru image interactivity
const img = document.querySelector('#uluruImage');
const caption = document.querySelector('#uluruCaption');

if (img && caption) {
    img.addEventListener('click', () => {
        // Toggle zoom class on the image
        img.classList.toggle('zoomed');

        // Show caption if zoomed in, hide if zoomed out
        const zoomed = img.classList.contains('zoomed');

        if (zoomed) {
            caption.removeAttribute('hidden');
        } else {
            caption.setAttribute('hidden', '');
        }
    });
}