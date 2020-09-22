# Descripción

Este proyecto habilita una ruta `POST:/uploader` para cargar archivos excel con información
demográfica en MongoDB a través del Frontend ubicado en la ruta `/upload` (las colecciones
almacenadas en la base de datos tendrán el nombre de las hojas de datos contenidas en el archivo), 
y luego entrega la información almacenada a través de las siguientes rutas:

* `GET:/<collection>` , ejemplo: `/total-mpio`
Esta ruta retorna toda la información almacenada en la **colección** cuyo nombre concuerde.

* `GET:/<collection>/<int:periodo>` , ejemplo: `/departamentos/2018`
Esta ruta retorna toda la información almacenada en la colección para un año o **periodo** en
concreto. Lo cuál incluye periodo, segmento, código y nombre, excluyendo el datagroup de edades.

* `GET:/<collection>/<segmento>` , ejemplo: `/departamentos/CABECERA`
Esta ruta retorna toda la información almacenada en la colección para un area o **segmento** en
concreto. Lo cuál incluye periodo, segmento, código y nombre, excluyendo el datagroup de edades.

* `GET:/<collection>/<int:periodo>/<int:codigo>` , ejemplo: `/total-quinquenal/2020/17`
Esta ruta retorna toda la información almacenada en la colección para un año o **periodo** y un 
**código** de ciudad o locación en concreto. Lo cuál incluye periodo, segmento, código, 
nombre y el **datagroup** de edades.

* `GET:/<collection>/<int:periodo>/<nombre>` , ejemplo: `/total-anual/2020/Chinchiná`
Esta ruta retorna toda la información almacenada en la colección para un año o **periodo** y un 
**nombre** de ciudad o locación en concreto. Lo cuál incluye periodo, segmento, código, 
nombre y el **datagroup** de edades.

**Nueva Ruta:**

* `GET:/<collection>/find/<json>` , ejemplo: `/sedes/find/{ "tel": "0" }`
Esta ruta retorna toda la información almacenada en la colección para un **json** dado como parámetro. 

## Rutas Adicionales

DIVIPOLA es el código de la División Político Administrativa de Colombia, las siguiente 
rutas se incluyen para consumir la información de la API 
https://www.datos.gov.co/resource/gdxc-w37w.json, lo que es relevante ya que el código DIVIPOLA
es la forma en que se identifican las poblaciones en la base de datos utilizada en este aplicativo.

* `/divipola` entrega el **código** y **nombre** de los **departamentos** 

* `/divipola/<int:cod_depto>` , ejemplo: `/divipola/17`
Entrega el **código** y **nombre** de los **municipios** asociados al **código del departamento**.

* `/divipola/<dpto>` , ejemplo: `/divipola/Caldas`
Entrega el **código** y **nombre** de los **municipios** asociados al **nombre del departamento**.

## Instrucciones para la carga de archivos

Para cargar los archivos de mejor manera se aconseja realizar los siguientes
ajustes **opcionales**, como se explica a continuación:

* Renombrar las hojas que se quieren almacenar con algún nombre fácil de recordar.
* Guardo cambios en el archivo en el formato "xlsx" o "xls"

**Notas:** Ya mencioné que las colecciones almacenadas en la base de datos tendrán el 
nombre de las hojas de datos contenidas en el archivo, por lo que es **importante** 
recordar **utilizar nombres diferentes** a los que se encuentran almacenados.

Para las **pruebas** se otorgaron los siguientes nombres:

* Se renombró la hoja "MPIO" con el nombre de "total-quinquenal"
* Se renombró la hoja "MPIO_0_28" con el nombre de "total-anual"
* Se renombró la hoja "PPO_GQEdad_DPTO" con el nombre de "departamentos"
* **Otros nombres utilizados:** "total-dpto", "total-mpio, "total-dpto-sexo", "total-mpio-sexo".

## Acerca del Despliegue

Se habilita la dirección IP y el puerto `localhost:5000` para este Microservicio, 
que a su vez utiliza el servicio MongoDB ubicado en `localhost:27017` , esto se puede
cambiar desde el archivo de configuración ubicado en `/config/config.py`

### Docker-Compose

Para correr este proyecto en un servidor de producción de docker, asegurese de tener
instalado docker con `docker -v` y docker compose con `docker-compose -v` .

Ingrese este otro comando `docker-compose build` desde la carpeta actual, 
**si ejecuta el proyecto por primera vez**, requiere permisos de adminitrador.

Para terminar ingrese `docker-compose up` , para iniciar el Microservicio. 

### Servidor Local

Verificar la instalación de Python 3 con `python3 --version` , luego
`pip install -r requirements.txt` , desde la carpeta del proyecto 
para instalar los paquetes necesarios. También necesitarás tener 
instalado MongoDB, para verificar `mongod --version` . 

**Importante:** Para correr el servidor de desarrollo local, se debe cambiar el archivo de
configuración del backend, en **db** la opción **docker** de **True** a **False**.

Para ejecutar un **entorno virtual** de python, ingresa `virtualenv venv` en la carpeta de proyecto.

# Últimos cambios

Ahora se pueden ingresar formatos de archivo dados como parametro, es decir se le puede entregar los
parametros mediante la consulta tales como:

* Nombres de las colecciones separados por coma
* Fila en la que inicia la lectura del archivo
* Fila en la que termina la lectura del archivo
* Información de cada columna, (índice, nombre y si es requerida)

## Acerca del Microservicio

* Utiliza Python versión 3
* Utiliza MongoDB versión 4

**author:** Stiven Muñoz Murillo
**version:** 16/07/2020
