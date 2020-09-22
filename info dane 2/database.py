"""
Este archivo se encarga de realizar la conexión con la base de datos.

@author Stiven Muñoz Murillo
@version 01/06/2020
"""

from config.config import config
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure

dbc = config['db']
hostName = 'database' if dbc['docker'] else dbc['host']
db_uri = '{}://{}:{}'.format(dbc['protocol'], hostName, dbc['port'])

client = MongoClient(db_uri)

try:
    client.server_info()
except ConnectionFailure:
    print("MongoDB not available")


def get_collection(collection_name):
    db_client = client[dbc['dbname']]
    return db_client[collection_name]
