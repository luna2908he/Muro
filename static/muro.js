document.addEventListener("DOMContentLoaded", () => {
  const form = document.querySelector("form");
  const inputTexto = document.querySelector('input[name="texto"]');

  if (form && inputTexto) {
    form.addEventListener("submit", () => {
      inputTexto.value = inputTexto.value.trim();
    });
  }
});