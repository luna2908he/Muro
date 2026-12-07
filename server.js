const express = require("express");
const path = require("path");
const app = express();

// Sirve archivos estáticos como muro.css y muro.js desde la carpeta muro
app.use(express.static(__dirname));

// Al entrar a http://localhost:3000 envía tu archivo HTML
app.get("/", (pedido, respuesta) => {
    respuesta.sendFile(path.join(__dirname, "Muro del Grupo.html"));
});

app.get("/recados", (pedido, respuesta) => {
    respuesta.send(["Ana: hola", "Luis: ¿hay tarea?"]);
});

app.listen(3000, () => {
    console.log("Servidor listo en http://localhost:3000");
});