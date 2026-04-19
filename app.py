from flask import Flask, render_template
from exts import db 
from bpClientes import bpclientes
from bpProductos import bpproductos 
from bpProveedores import bpproveedores 
from models import Proveedor # Importante para que SQL Alchemy cargue las tablas

app = Flask(__name__)

# --- CONFIGURACIÓN ---
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:@localhost/ujcv_2026_1_progra2'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# 1. Inicializar la base de datos
db.init_app(app)

# 2. Asegurar el contexto de la aplicación (ESTO QUITA EL RUNTIME ERROR)
with app.app_context():
    db.create_all()
    # Esto asegura que los modelos estén vinculados a la app antes de cualquier consulta
    pass 

# --- REGISTRO DE BLUEPRINTS ---
app.register_blueprint(bpclientes)
app.register_blueprint(bpproductos)
app.register_blueprint(bpproveedores)

@app.route('/')
def index():
    return render_template('index.html')

# --- RUTA PARA LOS CHARTS ---
@app.route('/charts')
def mostrar_graficos():
    # Datos para la gráfica
    nombres_prod = ['USB 1TB', 'Pantalla', 'Teclado', 'Mouse', 'Laptop'] 
    stock_prod = [5, 20, 15, 40, 10]
    # Importante: los nombres de las variables deben coincidir con charts.html
    return render_template('charts.html', nombres=nombres_prod, valores=stock_prod)
@app.route('/tables')
def mostrar_tablas():
    # Aquí podrías pasar datos de la DB, pero por ahora cargamos la vista
    return render_template('tables_ejemplo.html')

if __name__ == "__main__":
    app.run(debug=True, port=5000)