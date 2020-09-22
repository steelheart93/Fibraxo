# Correr Servidor de Desarrollo

Para correr este proyecto tendra que instalar node_modules, 
para ello desde la ubicación actual en la terminal ejecuta:

> npm install

Despues de ello simplemente debe ingresar lo siguiente:

> npm run dev

## Versiones

* La versión de NodeJS utilizada para el contenedor de este proyecto 

es node:13, https://hub.docker.com/_/node

* La versión de NodeJS utilizada para el contenedor de este proyecto 

es mongo:latest, https://hub.docker.com/_/mongo

* La versión de este proyecto es 18/05/2020

## Archivo de Configuración

Para modificar la configución de este proyecto de manera rápida solo necesita ingresar los
cambios en el archivo **config.js** el cuál esta ubicado en `./config/config.js` , eso es todo.

**Importante:** Para correr el servidor de desarrollo, se debe cambiar el archivo de 
configuración del backend, en **db** la opción **docker** de **true** a **false**.

## Rutas Habilitadas

### GET (/analytics)

Entrega un JSON con la siguiente información completamente procesada:

* fecha: String, fecha de almacenamiento del dato
* totalVisitas: Number, conteo total de visitas a la página.
* totalVisitasUnicas: Number, conteo total de visitas únicas a la página.
* paisesUsuarios: [String], lista de países de los usuarios que han visitado la página.

### GET (/analytics/users/countries)

Información completa y sin procesar de la consulta a la API que incluye `ga:users` y
`ga:country` . Dicha consulta retorna la cantidad de usuarios por cada país.

### GET (/analytics/sessions) 

Información completa y sin procesar de la consulta a la API que incluye `ga:sessions` y
`ga:newUsers` . Devuelve el total de sesiones (visitas) y la cantidad nuevos usuarios.

## Notas y Aclaraciones

El Dockerfile es necesario para generar la imagen de producción de este proyecto.

Este servidor genera un **log** con la información obtenida de las consultas a la
ruta `/analytics` cada minuto, en MongoDB.

**View ID's de Pruebas:** 218156025, 218243439, 92320289.

**218243439**, El sitio medido es https://demoanalyzer.urbagis.com

Para mayor información de este proyecto, por favor diríjase al archivo
README.md de la carpeta principal, "un nivel arriba".
