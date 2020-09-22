/**
 * Conexión a MongoDB.
 * 
 * @author Stiven Muñoz Murillo
 * @version 14/05/2020
 */

const mongoose = require("mongoose");
const config = require("./config/config");

const hostName = (config.db.docker) ? 'database' : config.db.host;
const uri = `${config.db.protocol}://${hostName}:${config.db.port}/${config.db.dbname}`;

const opts = {
    useNewUrlParser: true,
    useUnifiedTopology: true,
    useCreateIndex: true,
    useFindAndModify: true
};

// Retry connection
const connectWithRetry = () => {
    console.log('MongoDB connection with retry on port', config.db.port)
    mongoose.connect(uri, opts).catch(err => console.log(err));
}

// Exit application on error
mongoose.connection.on('error', err => {
    console.log(`MongoDB connection error: ${err}`)
    setTimeout(connectWithRetry, 5000)
    // process.exit(-1)
})

mongoose.connection.on('connected', () => {
    console.log('MongoDB is connected on port', config.db.port);
})

// Call connect function
connectWithRetry();
