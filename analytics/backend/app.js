/**
 * Aquí defino las rutas de mi aplicación.
 * 
 * @author Stiven Muñoz Murillo
 * @version 18/05/2020
 */

const cors = require('cors');
const cron = require('node-cron');
const express = require('express');
const morgan = require('morgan');

// Constants
const config = require("./config/config");
const HOST = config.app.host;
const PORT = config.app.port;

// APP
const app = express();
const queryController = require("./controllers/queryController");


/**
 * Muestro cada minuto que el servidor se esta ejecutando,
 * y almaceno la información de Analytics.
 */
cron.schedule('* * * * *', (req, res) => {
    // console.log(`server running on port ${PORT}`);
    queryController(true);
});

/**
 * Solucionar conflictos en el uso de multiples servidores.
 */
app.use(cors());

/**
 * Ver peticiones HTTP REST en consola.
 */
app.use(morgan('dev'));

/**
 * Importo las rutas a usar de la carperta 'routes'.
 */
app.use('/', require('./routes/analyticsRoutes'));

/**
 * Muestro en consola que el servidor se ha iniciado.
 */
app.listen(PORT, HOST);
console.log(`Running on http://${HOST}:${PORT}`);
