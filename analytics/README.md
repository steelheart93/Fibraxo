# Docker-Compose

Para correr este proyecto en un servidor de producción de docker, asegurese de tener
instalado docker con `docker -v` y docker compose con `docker-compose -v` , e ingrese
este otro comando desde la carpeta actual, **solo si es necesario**:

> docker-compose build

**Si es necesario** inicia la terminal como administrador en Windows, 
y en Linux reemplace el comando anterior por:

> sudo docker-compose build

**Importante:** El comando `build` solo se utiliza cuando se han realizado cambios al proyecto, o se
inicia por primera vez en una equipo diferente.

Despues de hacer 'build', ingrese lo siguiente:

> docker-compose up

Con esto podra acceder al frontend desde `http://localhost:4200/` y al backend 
desde `http://localhost:3000/` con las **rutas habilitadas**.

**Importante:** El frontend estara disponible despues del tiempo de compilación.

### Rutas Habilitas

* GET `/analytics` 
* GET `/analytics/users/countries` 
* GET `/analytics/sessions` 

**Importante:** Para mayores detalles acerca de las **rutas habilitadas** diríjase
a la documentación del backend. Al igual que para conocer la versión del proyecto 
y los lenguajes utilizados.

Luego para conectarse a la base de datos asegurese de tener instalado 
**MongoDB Compass** o algún otro **Cliente de MongoDB** e ingrese a 
través del host **localhost** y el puerto por defecto **27017**.

**Importante:** Para correr el servidor de desarrollo, se debe cambiar el archivo de 
configuración del backend, en **db** la opción **docker** de **true** a **false**.

## UBA-017 Dashboard para visualización de métricas Analytics

Se requiere crear una aplicación con interfaz gráfica en Angular 2, con estilos de Angular material para el dashboard (Tablero de Control) y que sea de fácil uso para la visualización de las métricas de total de visitas, visitas únicas y países, las cuales se obtuvieron previamente y almacenaron en la base de datos del requerimiento UBA-016.

Adicional, se requiere la implementación de indicadores, infografías, gráficos de barras o columnas usando Echarts. https://echarts.apache.org/examples/en/

### Tecnologías a usar

Nodejs, mongoDB, GIT, Angular, Material Design

## UBA-016 Captura de datos desde API de Google Analytics

Se requiere implementar un microservicio en nodejs+express que obtenga, 
para una aplicación nodejs, las métricas de Google Analytics, 
tales como total de visitas, visitas únicas y países de los usuarios durante 
una determinada fecha y almacenarlas en una base de datos mongoDB.

### Tecnologías a usar

Nodejs, Express, mongoDB, GIT

### Anexos

* https://quasmic.ovh/blog/2020/01/17/acceder-a-la-api-de-google-analytics-con-node-js/
* https://juanda.gitbooks.io/webapps/content/api/arquitectura-api-rest.html

# Notas y Aclaraciones

* Para correr el servidor de desarrollo `cd backend` y siga las instrucciones del archivo README.md
* Para correr el cliente de desarrollo `cd frontend` y siga las instrucciones del archivo README.md

## Autor y Fecha

Stiven Muñoz Murillo, 18/05/2020
