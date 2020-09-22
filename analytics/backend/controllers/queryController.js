/**
 * Archivo de consulta a la API de Google Analytics,
 * hace el tratamiento de la información
 * y almacenamiento de los resultados en MongoDB.
 * 
 * @author Stiven Muñoz Murillo
 * @version 18/05/2020
 */

// API
const config = require("../config/config");
const apiController = require('./apiController');
const analytics = apiController.analytics;
const jwtClient = apiController.jwtClient;

// DB
require('../database')
const ApiLog = require('../models/ApiLog');

/**
 * Retorna solo la información necesaria en un JSON, y si la bandera
 * esta activa almacena el resultado en MongoDB con la fecha actual.
 * 
 * @param { Bandera de persistencia para información consultada } dbFlag
 * @param { Callback con la respuesta } callback 
 */
module.exports = (dbFlag, callback = null) => {
    analytics.data.ga.get({
        'auth': jwtClient,
        'ids': `ga:${config.api.viewID}`,
        'dimensions': 'ga:country',
        'metrics': 'ga:sessions,ga:newUsers',
        'start-date': '30daysAgo',
        'end-date': 'today',
    }, function (error, response) {
        if (error) {
            if (dbFlag) {
                console.log(error);
                console.log("No se pudo actualizar la información de la BD.");
            } else {
                console.log("Ocurrio algo en la consulta a la API de Analytics.");
                consultarRespaldo(callback);
            }
            return error;
        } else {
            let respuesta = procesarRespuesta(response);
            if (dbFlag) {
                almacenarResultado(respuesta);
            } else {
                return callback.send(respuesta);
            }
        }
    });
}

/**
 * Almacena el resultado en MongoDB con la fecha actual,
 * si el total de visitas actual es mayor al total de
 * visitas más reciente almacenado en MongoDB.
 */
async function almacenarResultado(respuesta) {
    const reciente = await ApiLog.obtenerDocumentoReciente();

    const totalVisitasActual = respuesta.totalVisitas;
    const totalVisitasReciente = reciente[0].totalVisitas;

    if (totalVisitasActual > totalVisitasReciente) {
        const apiLog = new ApiLog(respuesta);
        apiLog.save((err, doc) => {
            if (err) {
                console.log("Error al almacenar el resultado.");
                console.log(err);
            } else {
                console.log("Almacenando el resultado de Analytics,")
                console.log(doc);
            }
        });
    } else {
        console.log("Analytics, sin cambios por ahora.");
    }
}

/**
 * Función de consulta al respaldo de la API en la Base de Datos.
 * 
 * @param { Es donde envio la información a la consulta HTTP } callback 
 */
async function consultarRespaldo(callback) {
    console.log("Consultando la información de respaldo en la BD.");
    const reciente = await ApiLog.obtenerDocumentoReciente();

    callback.send(reciente[0]);
}

/**
 * Proceso la respuesta para mostrar solo la información relevante.
 * 
 * @param { Respuesta entregada por la API de Analytics } response 
 */
function procesarRespuesta(response) {
    let totalVisitas = response.data.totalsForAllResults["ga:sessions"];
    let visitasUnicas = response.data.totalsForAllResults["ga:newUsers"];
    let paises = response.data.rows.map((row) => row[0]);

    let respuesta = {
        'fecha': new Date().toString(),
        'totalVisitas': totalVisitas,
        'totalVisitasUnicas': visitasUnicas,
        'paisesUsuarios': paises
    };

    return respuesta;
}