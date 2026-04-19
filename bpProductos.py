from flask import Blueprint, render_template, request, redirect, url_for
from db import get_connection

bpproductos = Blueprint('productos', __name__, url_prefix='/productos')

@bpproductos.route("/")
def productos_index():
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM productos")
    datos = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('Productos/index.html', lista_productos=datos)

@bpproductos.route("/agregar", methods=["GET", "POST"])
def productos_agregar_datos():
    if request.method == 'POST':
        conn = get_connection()
        cursor = conn.cursor()
        # Capturamos lo que viene del formulario HTML
        codigo_val = request.form['txtCodigo'] # Asegúrate que el HTML tenga este name
        nombre = request.form['txtNombre']
        descripcion = request.form['txtDescripcion']
        precio = request.form['txtPrecio']
        costo = request.form['txtCosto']
        stock = request.form['txtStock']
        
        # INSERT corregido con los nombres de tu tabla en phpMyAdmin
        cursor.execute("INSERT INTO productos(codigo, nombre, descripcion, precio, costo, stock) VALUES (%s, %s, %s, %s, %s, %s)", 
                       (codigo_val, nombre, descripcion, precio, costo, stock))
        conn.commit()
        cursor.close()
        conn.close()
        return redirect(url_for('productos.productos_index'))
    return render_template('Productos/agregar.html')

@bpproductos.route("/editar/<int:codigo>", methods=["GET", "POST"])
def productos_editar_datos(codigo):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    if request.method == 'POST':
        nombre = request.form['txtNombre']
        descripcion = request.form['txtDescripcion']
        precio = request.form['txtPrecio']
        costo = request.form['txtCosto']
        stock = request.form['txtStock']
        
        # UPDATE corregido: Usamos 'id_producto' como llave principal
        cursor.execute("""UPDATE productos SET nombre=%s, descripcion=%s, precio=%s, costo=%s, stock=%s 
                          WHERE id_producto=%s""", (nombre, descripcion, precio, costo, stock, codigo))
        conn.commit()
        cursor.close()
        conn.close()
        return redirect(url_for('productos.productos_index'))
    
    # SELECT corregido
    cursor.execute("SELECT * FROM productos WHERE id_producto = %s", (codigo,))
    producto = cursor.fetchone()
    cursor.close()
    conn.close()
    return render_template('Productos/editar.html', producto=producto)

@bpproductos.route("/eliminar/<int:codigo>")
def productos_eliminar(codigo):
    conn = get_connection()
    cursor = conn.cursor()
    # DELETE corregido
    cursor.execute("DELETE FROM productos WHERE id_producto = %s", (codigo,))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect(url_for('productos.productos_index'))