// Unables the button to avoid multiple loads
document.addEventListener('DOMContentLoaded', () => {
    
    const formLoad = document.querySelector('form');

    // Verificamos si el formulario existe en la página actual
    if (formLoad) {
        formLoad.onsubmit = function() {
            const btn = this.querySelector('.btn-portal');
            
            if (btn) {
                btn.innerHTML = "Abriendo Portal...";
                btn.style.opacity = "0.5";
                btn.style.pointerEvents = "none"; // Evita múltiples clics
                console.log("Iniciando secuencia de carga interdimensional...");
            }
        };
    }

});