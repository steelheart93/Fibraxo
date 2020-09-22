/**
 * Modelo de datos que almacena el historico de información
 * suministrada por la API de Analytics.
 * 
 * @author Stiven Muñoz Murillo
 */

const { Schema, model } = require('mongoose');

const apiLogSchema = new Schema({
    fecha: String,
    totalVisitas: Number,
    totalVisitasUnicas: Number,
    paisesUsuarios: [String]
});

/**
 * Método estático que retorna el último Documento agregado a esta Colección.
 */
apiLogSchema.statics.obtenerDocumentoReciente = function () {
    return this.find().sort({ _id: -1 }).limit(1);
};

module.exports = model('ApiLog', apiLogSchema);