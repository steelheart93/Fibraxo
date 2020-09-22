/**
 * Este archivo exporta lo necesario para iniciar el uso de Analytics.
 * 
 * Se importa de la siguiente manera:
 * const authentication = require('./authentication');
 * const analytics = authentication.analytics;
 * const queryData = authentication.queryData;
 * 
 * @author Stiven Muñoz Murillo
 * @version 18/05/2020
 */

const config = require("../config/config");

// CONFIGURACIÓN PARA LLAMAR A G-ANALYTICS
const { google } = require('googleapis');
var analytics = google.analytics('v3');

// Aquí recupero el JSON para extraer los datos
var ApiKeyFile = require(`../config/${config.api.credentials}`);
var Key = getdefaultObj(ApiKeyFile);
function getdefaultObj(obj) { return obj && obj.__esModule ? obj : { default: obj }; }

// Aquí irá vuestro viewID
var viewID = `ga:${config.api.viewID}`;

// Usamos JWT para autenticarnos con Google y que nos de acceso a los datos
var jwtClient = new google.auth.JWT(Key.default.client_email, null,
    Key.default.private_key, ['https://www.googleapis.com/auth/analytics.readonly'], null);

/**
 * Recuperemos los datos de la API de Google Analytics.
 * 
 * @param { Llamado al modulo v3 de googleapis } analytics 
 * @param { Definimos que queremos diferenciar } dimensions 
 * @param { En la métrica definimos que queremos acceder } metrics 
 * @param { Callback con la respuesta } res
 * @returns { Un JSON con la data solicitada o un error } 
 */
const queryData = (dimensions, metrics, res) => {
    analytics.data.ga.get({
        'auth': jwtClient,
        'ids': viewID,
        'dimensions': dimensions,
        'metrics': metrics,
        'start-date': '30daysAgo',
        'end-date': 'today',
    }, function (error, response) {
        if (error) {
            console.log(error);
            return error;
        }
        return res.send(response.data);
    });
}

exports.analytics = analytics;
exports.jwtClient = jwtClient;
exports.queryData = queryData;
