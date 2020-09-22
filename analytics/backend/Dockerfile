# Llamo la última imagen de NodeJS de DockerHub
FROM node:13

# Creo una carpeta en la imagen con el comando 'mkdir'
RUN mkdir -p /usr/src/app

# Declaro la carpeta como carpeta de trabajo
WORKDIR /usr/src/app

# Copio el archivo de dependencias a la carpeta
COPY package.json /usr/src/app/

# Instalo las dependencias
RUN npm install

# Comentar esta línea si el proyecto no se encuentra en producción
# RUN npm ci --only=production

# Copio le resto de los archivos a la carpeta
COPY . /usr/src/app

# Expongo el aplicativo en el puerto 3000
EXPOSE 3000

# Inicio el aplicativo con el script creado para ello
CMD [ "npm", "start" ]
