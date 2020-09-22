/**
 * Define las funciones de la API Analytics
 * 
 * @author Stiven Muñoz Murillo
 * @version 18/05/2020
 */

const apiController = require('./apiController');
const queryController = require('./queryController');
const queryData = apiController.queryData;

/**
 * Consulta métricas de total de visitas, visitas únicas y países.
 */
const query = (req, res) => {
    // Los cambios ocurren en el callback, res.
    queryController(false, res);
};

/**
 * Devuelve los usuarios por países,
 * En las dimensiones definimos que queremos diferenciar por países,
 * En la métrica definimos que queremos acceder al número de usuarios.
 */
const usersContries = (req, res) => {
    var dimensions = 'ga:country';
    var metrics = 'ga:users';

    // El callback de esta función regresa en la variable 'res'.
    queryData(dimensions, metrics, res);
};

/**
 * Devuelve el total de sesiones y nuevos usuarios.
 */
const sessions = (req, res) => {
    var dimensions = '';
    var metrics = 'ga:sessions,ga:newUsers';

    // El callback de esta función regresa en la variable 'res'.
    queryData(dimensions, metrics, res);
};

exports.query = query;
exports.usersContries = usersContries;
exports.sessions = sessions;
