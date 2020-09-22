"""
Archivo de rutas para el Microservicio.

@author Stiven Muñoz Murillo
@version 10/06/2020
"""

if __name__ == '__main__':
    import importAsParent  # pylint: disable=import-error
else:
    import controllers.importAsParent

from json import loads
from requests import get
from flask import Blueprint
from bson.json_util import dumps
from database import get_collection


# Creo el modulo de enrutamiento.
router = Blueprint('router', __name__)

# Instancio la URL para las consultas a DIVIPOLA
divipola_api = "https://www.datos.gov.co/resource/gdxc-w37w.json"


@router.route('/divipola')
def divipola():
    filtros = "$select=cod_depto,dpto&$group=cod_depto,dpto&$order=dpto"
    respuesta = get(f"{divipola_api}?{filtros}")
    return respuesta.content


@router.route('/divipola/<int:cod_depto>')
def divipola_codigo(cod_depto):
    respuesta = get(f"{divipola_api}?cod_depto={cod_depto}&$order=nom_mpio")
    return respuesta.content


@router.route('/divipola/<dpto>')
def divipola_nombre(dpto):
    respuesta = get(f"{divipola_api}?dpto={dpto}&$order=nom_mpio")
    return respuesta.content


@router.route('/<collection>')
def consultar_coleccion(collection):
    collection = get_collection(collection)
    cursor = collection.find()

    json_array = dumps(cursor, ensure_ascii=False)
    return json_array


@router.route('/<collection>/find/<json>')
def consultar_json(collection, json):
    collection = get_collection(collection)

    json = loads(json)
    cursor = collection.find(json, {'_id': 0})

    json_array = dumps(cursor, ensure_ascii=False)
    return json_array


@router.route('/<collection>/<int:periodo>')
def consultar_periodo(collection, periodo):
    collection = get_collection(collection)
    cursor = collection.find({'periodo': periodo},
                             {'_id': 0, 'grupos_datos': 0})

    json_array = dumps(cursor, ensure_ascii=False)
    return json_array


@router.route('/<collection>/<segmento>')
def consultar_segmento(collection, segmento):
    collection = get_collection(collection)
    cursor = collection.find({'segmento': segmento},
                             {'_id': 0, 'grupos_datos': 0})

    json_array = dumps(cursor, ensure_ascii=False)
    return json_array


@router.route('/<collection>/<int:periodo>/<int:codigo>')
def consultar_codigo(collection, periodo, codigo):
    collection = get_collection(collection)
    cursor = collection.find({'periodo': periodo, 'codigo': codigo},
                             {'_id': 0})

    json_array = dumps(cursor, ensure_ascii=False)
    return json_array


@router.route('/<collection>/<int:periodo>/<nombre>')
def consultar_nombre(collection, periodo, nombre):
    collection = get_collection(collection)
    cursor = collection.find({'periodo': periodo, 'nombre': nombre},
                             {'_id': 0})

    json_array = dumps(cursor, ensure_ascii=False)
    return json_array
