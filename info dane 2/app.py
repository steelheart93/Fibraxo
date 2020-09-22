"""
Archivo principal del aplicativo de consulta de datos demográficos.
Ahora también sirve para otro tipo de  información dada por parametro.

@author Stiven Muñoz Murillo
@version 16/07/2020
"""

from flask import Flask, render_template
from pprint import pprint
from werkzeug.utils import secure_filename
from flask import Flask, render_template, request
from config.config import config
from routes.appRoutes import router
from os import mkdir, stat
from controllers.excelController import procesar_excel, lector_parametrizable


app = Flask(__name__)
app_config = config['app']
app.register_blueprint(router)


@app.route('/', methods=['GET'])
def listen():
    return 'server listen on port {}, please navigate to \"/upload\"'.format(app_config['port'])


@app.route('/upload')
def upload_file():
    return render_template('index.html')


@app.route('/uploader', methods=['GET', 'POST'])
def uploader_file():
    if request.method == 'POST':
        msg = ""
        is_ok = False
        if 'file' not in request.files:
            msg = "La consulta debe contener un archivo."
        else:
            f = request.files['file']
            if f.filename == '':
                msg = "Debe seleccionar un archivo válido."
            else:
                up = app_config['upload_folder']

                try:
                    # Compruebo que la carpeta exista
                    stat(up)
                except:
                    # Si no existe la creo
                    mkdir(up)

                ruta_archivo = "{}/{}".format(up, secure_filename(f.filename))
                f.save(ruta_archivo)
                msg = "Se ha almacenado correctamente el archivo."
                is_ok = True

                if request.form.get('checkbox') == "on":
                    indexes = request.form.getlist('index')
                    names = request.form.getlist('name')

                    columnas = list(zip(indexes, names))
                    columnas = ['-'.join(c) for c in columnas]
                    columnas = ','.join(columnas)

                    params = {
                        'colecciones': request.form.get('colecciones'),
                        'filas': f"{request.form.get('desde')},{request.form.get('hasta')}",
                        'columnas': columnas,
                        'unicos': request.form.getlist('unique'),
                        'requeridos': request.form.getlist('required')
                    }

                    print(lector_parametrizable(ruta_archivo, params))
                else:
                    procesar_excel(ruta_archivo)

        return render_template('submit.html', mensaje=msg, ok=is_ok)
    else:
        return "Consulte por método POST"


@app.route('/')
def hello():
    return render_template('index.html')


@app.route('/temporal.html')
def temporal():
    return render_template('temporal.html')


# Correr el cliente de pruebas unitarias.
def test_app(test_number):
    with app.test_client() as c:
        if test_number == 0:
            res_periodo = c.get('/divipola')
            pprint(res_periodo.data.decode("utf-8"))
        elif test_number == 1:
            res_periodo = c.get('/divipola/17')
            pprint(res_periodo.data.decode("utf-8"))
        elif test_number == 2:
            res_periodo = c.get('/divipola/Antioquia')
            pprint(res_periodo.data.decode("utf-8"))
        elif test_number == 3:
            res_periodo = c.get('/departamentos/2018')
            pprint(res_periodo.data.decode("utf-8"))
        elif test_number == 4:
            res_segmento = c.get('/departamentos/CABECERA')
            pprint(res_segmento.data.decode("utf-8"))
        elif test_number == 5:
            res_codigo = c.get('/quinquenales/2020/17')
            pprint(res_codigo.data.decode("utf-8"))
        elif test_number == 6:
            res_nombre = c.get('/anuales/2020/Chinchiná')
            pprint(res_nombre.data.decode("utf-8"))
        elif test_number == 7:
            res_nombre = c.get('/total-dpto')
            pprint(res_nombre.data.decode("utf-8"))
        elif test_number == 8:
            res_nombre = c.get('/total-mpio')
            pprint(res_nombre.data.decode("utf-8"))
        elif test_number == 9:
            res_nombre = c.get('/total-dpto-sexo')
            pprint(res_nombre.data.decode("utf-8"))
        else:
            print("Por favor ingrese un número de prueba válido.")


# Correr el servidor del aplicativo.
def run_app():
    app.run(host=app_config['host'], port=app_config['port'], debug=True)


# Descomentar el cliente de pruebas o el servidor, según el caso.
if __name__ == '__main__':
    run_app()
    # test_app(0)
