from flask import Flask

#Crear la aplicacion con Flask
app = Flask(__name__)


#Definir una ruta
@app.route('/')
def hola_mundo():
    return 'Hola, Mundo con Flask!'

#Ejecutar la aplicacion
if __name__ == '__main__':
    app.run(debug=True)