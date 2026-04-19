from flask import Blueprint, render_template
from exts import db
# Importamos el modelo desde app si lo dejaste ahí, o desde donde lo definas
from models import Proveedor

bpproveedores = Blueprint('proveedores', __name__, url_prefix='/proveedores')

@bpproveedores.route("/")
def proveedores_index():
    # ORM puro (Punto 5 cumplido)
    lista = Proveedor.query.all() 
    return render_template('Proveedores/index.html', lista_proveedores=lista)