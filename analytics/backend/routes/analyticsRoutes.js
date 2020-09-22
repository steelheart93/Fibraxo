/**
 * Define las rutas a usar para realizar las operaciones de la API Analytics.
 * 
 * @author Stiven Muñoz Murillo
 * @version 14/05/2020
 */

const router = require("express").Router();
const analyticsController = require("../controllers/analyticsController");

/**
* Consulta métricas de total de visitas, visitas únicas y países.
* 
* Esto lo hago cada minuto con la ayuda de node-cron.
*/
router.get('/analytics', analyticsController.query);

/**
 * Devuelve los usuarios por países,
 * En las dimensiones definimos que queremos diferenciar por países,
 * En la métrica definimos que queremos acceder al número de usuarios.
 */
router.get('/analytics/users/countries', analyticsController.usersContries);

/**
 * Devuelve el total de sesiones y nuevos usuarios.
 */
router.get('/analytics/sessions', analyticsController.sessions);

/**
 * No hay que olvidar exportar el router ;)
 */
module.exports = router;
