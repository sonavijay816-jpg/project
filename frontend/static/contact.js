
document.addEventListener('DOMContentLoaded', function () {
    const form = document.querySelector('form[action="/contact"]');

    form.addEventListener('submit', function (event) {
        event.preventDefault();

        const name = form.elements['name'].value.trim();
        const email = form.elements['email'].value.trim();
        const message = form.elements['message'].value.trim();

        if (!name || !email || !message) {
            alert('Please fill in all fields.');
            return;
        }

        fetch('/contact_submit', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ name, email, message })
        })
        .then(response => {
            if (response.ok) {
                alert('Your message has been sent!');
                form.reset();
            } else {
                alert('There was an error sending your message. Please try again.');
            }
        })
        .catch(() => {
            alert('There was an error sending your message. Please try again.');
        });
    });
});