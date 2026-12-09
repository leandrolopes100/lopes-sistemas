const fs = require('fs');
const arquivo = '../paginas/static/paginas/css/app.css';
fs.writeFileSync(arquivo, fs.readFileSync(arquivo, 'utf8').replace(/\/\*[\s\S]*?\*\//g, ''));
