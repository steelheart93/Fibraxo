"""
Este controlador se encarga de procesar los datos de hojas de ćalculo
con un formato específico (Datos Demográficos) y almacenarlos en MongoDB.

Ahora también maneja formatos dados como parametro.

@author Stiven Muñoz Murillo
@version 16/07/2020
"""

if __name__ == '__main__':
    import importAsParent  # pylint: disable=import-error
else:
    import controllers.importAsParent

from os import path
from config.data_structures import ds
from database import get_collection
from pandas import ExcelFile, DataFrame


# Lee un archivo Excel y verifica que cumpla con el formato específico.
# @param ruta, es la ubicación del archivo en el servidor
def procesar_excel(ruta):
    print(f"Leyendo archivo, {path.basename(ruta)}")
    excel = ExcelFile(ruta)

    for sheet in excel.sheet_names:
        if sheet in ds['hojas_descartables']:
            print(f"Descartando hoja, {sheet}")
        else:
            print(f"Leyendo hoja, {sheet}")

            omitir = ds['inicio_encabezado'] - 1
            df = excel.parse(sheet, header=None, skiprows=omitir, dtype=str)

            tipo = ""
            if df.iloc[:, 0].isna().sum() < 100:
                tipo = "tipo_uno"
            else:
                tipo = "tipo_dos"

            ds_config = ds[tipo]
            procesar_datasheet(df, sheet, ds_config)


# Procesa la información de un datasheet para posteriormente almacenarla.
# @param df, dataframe con los datos de la hoja de cálculo
# @param sheet, nombre de la hoja de ćalculo
# @param ds_config, configuración de la estructura de datos
def procesar_datasheet(df, sheet, ds_config):
    if ds_config['contiene_agrupaciones']:
        df_aside = df.iloc[:, :2].dropna()
        df_aside = DataFrame(df_aside.values[1:], columns=['codigo', 'lugar'])

    # Filtro la información del DataFrame
    df = filtrar_dataframe(df, ds_config)

    # Recorro el dataframe principal
    dataset = []
    if ds_config['contiene_agrupaciones']:
        dataset = agrupar_datos(df, df_aside)
    else:
        for row in df.values:
            diccionario = {}
            for header, value in zip(df.columns, row):
                diccionario[f"{header.replace('nan-', '').replace('-nan', '')}"] = value
            dataset.append(diccionario)

    # Llamo a la función de almacenamiento
    almacenar_bd(dataset, sheet)


# Agrupa la información según el índice de "al lado", para
# realizar una mejor interpreatación de la misma.
# @param df, dataframe con los datos de la hoja de cálculo
# @param df_aside, declaración de variable a un lado del df
def agrupar_datos(df, df_aside):
    dataset = []
    columns_size = 3
    for i in range(0, len(df.columns), columns_size):
        df_data = df.iloc[:, i:i+columns_size]

        # Obtengo información estructural
        dict_data = df_data.to_dict(orient='split')
        group_cont = len(df_data.index.unique())
        column_atributes = [c.split('-') for c in df_data.columns]
        cnames = list(zip(*column_atributes))

        # Recorro el dataframe de cada lugar
        for n in range(0, len(df_aside.values)):
            # Recorro cada grupo de edad del diccionario
            data_group = []
            for m in range(group_cont*n, group_cont*(n+1)):
                age = dict_data['index'][m]
                d1 = dict(edad=age)
                lst = list(map(int, dict_data['data'][m]))
                d2 = dict(zip(cnames[2], lst))

                # Llenando la data por grupo de edad
                diccionario = {**d1, **d2}
                # Almaceno los grupos por lugar
                data_group.append(diccionario)

            # Llenando data con cada año, area y divipola
            dataset.append({
                "periodo": int(cnames[1][0]),
                "segmento": cnames[0][0],
                "codigo": int(df_aside.values[n][0]),
                "nombre": df_aside.values[n][1],
                "grupos_datos": data_group
            })
    return dataset


# Elimina todos lo campos vacíos del DF sin que se afecten los datos.
# @param df, dataframe
# @param ds_config, configuración de la estructura de datos
# @return df, dataframe filtrado
def filtrar_dataframe(df, ds_config):
    if ds_config['contiene_agrupaciones']:
        age_groups = df.iloc[:, 1]

    # Filtrar encabezado
    header_size = ds_config['encabezado_nfilas']
    df_header = df.iloc[:header_size, :].fillna(method='ffill', axis='columns')

    # Concatenar encabezado
    encabezado = []
    for header_value in zip(*df_header.values):
        encabezado.append('-'.join(str(value) for value in header_value))

    # Aplicar filtros al DataFrame
    if ds_config['contiene_agrupaciones']:
        df = DataFrame(df.values, index=age_groups, columns=encabezado)
    else:
        df = DataFrame(df.values, columns=encabezado)

    # Eliminar datos innecesarios
    df.index.name = df.columns.name = None

    if ds_config['contiene_agrupaciones']:
        df = df.iloc[header_size:, 2:]
    else:
        df = df.iloc[header_size:, :]

    df.dropna(inplace=True)

    # Regreso el DF filtrado
    return df


# Almacena un conjunto de datos en MongoDB.
# @param dataset, conjunto de datos
# @param name, nombre de la nueva colección
def almacenar_bd(dataset, name):
    print(f"Almacenando información en la BD, {name}")
    collection = get_collection(collection_name=name)

    if collection.count_documents({}) > 0:
        collection.drop()

    collection.insert_many(dataset)
    print("Datos Almacenados en BD.")

    # Generar vista temporal
    df_temporal = DataFrame.from_dict(dataset)
    df_temporal.to_html("templates/temporal.html")


# Lee un archivo Excel, según los parametros entregados.
# @param ruta, es la ubicación del archivo en el servidor
# @param params, parametros para la lectura del archivo
def lector_parametrizable(ruta, params):
    print(f"Leyendo archivo, {path.basename(ruta)}")
    excel = ExcelFile(ruta)

    colecciones = params['colecciones'].replace(' ', '').split(',')
    columnas = params['columnas'].replace(' ', '').split(',')
    filas = list(map(int, params['filas'].replace(' ', '').split(',')))

    hojas = []
    for sheet in excel.sheet_names:
        if sheet in colecciones:
            print(f"Leyendo hoja, {sheet}")

            inicio = filas[0]

            cab = None
            if(columnas[0] == ""):
                cab = 0
                inicio -= 2
            else:
                inicio -= 1

            df = excel.parse(sheet, header=cab, skiprows=inicio, dtype=str)

            parametros = (columnas, filas,
                          params['unicos'], params['requeridos'])
            hoja = datasheet_parametrizable(df, sheet, parametros)
            hojas.append(hoja)
        else:
            print(f"Descartando hoja, {sheet}")

    return hojas


# Procesa la información de un datasheet para posteriormente almacenarla.
# @param df, dataframe con los datos de la hoja de cálculo
# @param sheet, nombre de la hoja de ćalculo
# @param params, parametros (columnas, filas)
def datasheet_parametrizable(df, sheet, params):
    columnas = params[0]
    filas = params[1]
    unicos = params[2]
    requeridos = params[3]

    # Eliminar columnas innecesarias
    if(columnas[0] == ""):
        df.dropna(axis='columns', how='all', inplace=True)
        df.dropna(inplace=True)
    else:
        c_info = [c.split('-') for c in columnas]
        c_tuple = tuple(zip(*c_info))
        indexes = map(int, c_tuple[0])
        indexes = list(map(lambda x: x - 1, indexes))

        # Eliminar innecesarios
        df = df.iloc[:, indexes]
        df = df.iloc[:(filas[1]-filas[0]+1), :]

        # Eliminar requeridos vacíos
        requeridos = map(int, requeridos)
        requeridos = list(map(lambda x: x - 1, requeridos))
        requeridos = [indexes[i] for i in requeridos]
        df.dropna(subset=requeridos, inplace=True)

        # Eliminar duplicados vacíos
        unicos = map(int, unicos)
        unicos = list(map(lambda x: x - 1, unicos))
        unicos = [indexes[i] for i in unicos]

        if len(unicos) > 0:
            df.drop_duplicates(subset=unicos, inplace=True)

    # Eliminar filas innecesarias
    df = df.iloc[:(filas[1]-filas[0]+1), :]

    # Filtrar nombre de columna y almacenarlos en DF
    c_dict = {}
    nombres = []
    if(columnas[0] != ""):
        columnas = [c.split('-') for c in columnas]
        c_tuple = tuple(zip(*columnas, *columnas))
        indices = map(int, c_tuple[0])
        indices = map(lambda x: x - 1, indices)
        nombres = list(c_tuple[1])
        c_dict = dict(zip(indices, nombres))

    # Si se ingresaron las columnas
    if len(nombres) > 0:
        df = df.rename(columns=c_dict)
        df = df.loc[:, list(set(nombres))]

    # Recorro el dataframe principal
    dataset = []
    for row in df.values:
        diccionario = {}
        for header, value in zip(df.columns, row):
            diccionario[f"{header}"] = value
        dataset.append(diccionario)

    # Llamo a la función de almacenamiento
    almacenar_bd(dataset, sheet)

    # Retorno el resultado
    return dataset
