// 1. Busca el botón y la lista
let boton = document.querySelector("button");
let lista = document.querySelector("ul");

// 2. Cuando le den clic...
boton.addEventListener("click", () => {
    // 3. pregunta el recado
    let texto = prompt("Escribe tu recado");

    // 4. y agrégalo a la lista
    if (texto) {
        lista.innerHTML += "<li>" + texto + "</li>";
    }
});