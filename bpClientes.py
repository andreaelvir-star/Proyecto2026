from flask import Blueprint, render_template, request, redirect, url_for
from db import get_connection

bpclientes = Blueprint('clientes', __name__, url_prefix='/clientes')

@bpclientes.route("/")
def clientes_index():
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM clientes")
    datos = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('Clientes/index.html', lista_clientes=datos)

@bpclientes.route("/agregar", methods=["GET", "POST"])
def agregar_datos():
    if request.method == 'POST':
        conn = get_connection()
        cursor = conn.cursor()
        nombre = request.form['CliNombre']
        apellido = request.form['CliApellido']
        correo = request.form['CliCorreo']
        telefono = request.form['CliTelefono']
        direccion = request.form['CliDireccion']
        cursor.execute("INSERT INTO clientes(CliNombre, CliApellido, CliCorreo, CliTelefono, CliDireccion) VALUES (%s, %s, %s, %s, %s)", (nombre, apellido, correo, telefono, direccion))
        conn.commit()
        cursor.close()
        conn.close()
        return redirect(url_for('clientes.clientes_index'))
    return render_template('Clientes/agregar.html')


@bpclientes.route("/editar/<int:codigo>", methods=["GET", "POST"])
def editar(codigo):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    if request.method == 'POST':
        nombre = request.form['CliNombre']
        # ... (aquí irían los demás campos para el UPDATE)
        cursor.execute("UPDATE clientes SET CliNombre=%s WHERE CliCodigo=%s", (nombre, codigo))
        conn.commit()
        cursor.close()
        conn.close()
        return redirect(url_for('clientes.clientes_index'))
    
    cursor.execute("SELECT * FROM clientes WHERE CliCodigo = %s", (codigo,))
    cliente = cursor.fetchone()
    cursor.close()
    conn.close()
    return render_template('Clientes/editar.html', cliente=cliente)

@bpclientes.route("/eliminar/<int:codigo>")
def eliminar(codigo):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM clientes WHERE CliCodigo = %s", (codigo,))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect(url_for('clientes.clientes_index'))