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

// Win #3: Subscribe form - send to Flask and show feedback

const form = document.querySelector('#subscribeForm');
const emailInput = document.querySelector('#emailInput');
const feedback = document.querySelector('#feedbackMsg');

if (form && emailInput && feedback) {

  const bypassBox = document.querySelector('#bypassClientValidation');

if (bypassBox) {
    bypassBox.addEventListener('change', function() {
        form.noValidate = bypassBox.checked;
    });
}

    form.addEventListener('submit', async function(e) {
        e.preventDefault();

        feedback.classList.remove('feedback--error', 'feedback--ok');

        const email = emailInput.value.trim();
  const bypass = bypassBox?.checked;

  if (!bypass && !email.includes('@')) {
      feedback.textContent = 'Please enter a valid email address.';
      feedback.classList.add('feedback--error');
      emailInput.focus();
      return;
  }


        try {
            const server = 'http://' + '127.0.0.1:5050';

            const res = await fetch(server + '/subscribe', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ email: email })
            });

            const data = await res.json();

            if (!res.ok) {
                feedback.textContent = data.error || 'Sorry, that did not work.';
                feedback.classList.add('feedback--error');
                return;
            }

            feedback.textContent = data.message;
            feedback.classList.add('feedback--ok');
            form.reset();

        } catch (err) {
            feedback.textContent =
                'Network error. Check that Flask is running.';
            feedback.classList.add('feedback--error');
        }
    });
}