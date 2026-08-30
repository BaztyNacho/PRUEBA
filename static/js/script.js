document.addEventListener('DOMContentLoaded', function () {
    // Validación simple del formulario de contacto (si existe en la página)
    const form = document.querySelector('.form-contacto');
    if (form) {
        form.addEventListener('submit', function (event) {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }
            form.classList.add('was-validated');
        });
    }
});