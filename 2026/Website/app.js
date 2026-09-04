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

// Win #3: Subscribe form with friendly feedback (server-ready later)
const form = document.querySelector('#subscribeForm');
const emailInput = document.querySelector('#emailInput');
const feedback = document.querySelector('#feedbackMsg');

if (form && emailInput && feedback) {
    form.addEventListener('submit', (e) => {
        e.preventDefault(); // keep the page in place

        const email = emailInput.value.trim();

        // reset classes
        feedback.classList.remove('feedback--error', 'feedback--ok');

        if (!email.includes('@')) {
            feedback.textContent = 'Please enter a valid email address.';
            feedback.classList.add('feedback--error');
            emailInput.focus();
            return;
        }

        // Success path (for now, just a message)
        feedback.textContent = 'Thanks! This would be sent to the server next lesson.';
        feedback.classList.add('feedback--ok');

        // Clear the field
        form.reset();
    });
}