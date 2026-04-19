from exts import db # Importamos db desde el archivo que ya creaste

class Proveedor(db.Model):
    __tablename__ = 'proveedores'
    id_proveedor = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100))
    contacto = db.Column(db.String(100))
    telefono = db.Column(db.String(20))