"""DTOs para la capa de infrastructura del dominio de clientes

En este archivo usted encontrará los DTOs (modelos anémicos) de
la infraestructura del dominio del cliente

"""

from aeroalpes.config.db import db


class MetodoPago(db.Model):
    __tablename__ = "metodos_pago"

    token_seguridad = db.Column(db.String, primary_key=True)
    cliente_id = db.Column(
        db.String, db.ForeignKey("clientes_naturales.id"), nullable=False
    )
    tipo = db.Column(db.String, nullable=False)
    nombre = db.Column(db.String, nullable=False)
    datos_ofuscados = db.Column(db.String, nullable=False)


class ClienteNatural(db.Model):
    __tablename__ = "clientes_naturales"
    __table_args__ = (
        db.UniqueConstraint(
            "email_address", "email_dominio", name="uq_cliente_natural_email"
        ),
    )

    id = db.Column(db.String, primary_key=True)
    nombres = db.Column(db.String, nullable=False)
    apellidos = db.Column(db.String, nullable=False)
    email_address = db.Column(db.String, nullable=False)
    email_dominio = db.Column(db.String, nullable=False)
    es_empresarial = db.Column(db.Boolean, nullable=False, default=False)
    cedula_numero = db.Column(db.Integer, nullable=False)
    ciudad_codigo = db.Column(db.String, nullable=False)
    ciudad_nombre = db.Column(db.String, nullable=False)
    pais_codigo = db.Column(db.String, nullable=False)
    pais_nombre = db.Column(db.String, nullable=False)
    fecha_nacimiento = db.Column(db.DateTime, nullable=False)
    fecha_creacion = db.Column(db.DateTime, nullable=False)
    fecha_actualizacion = db.Column(db.DateTime, nullable=False)
    metodos_pago = db.relationship(
        "MetodoPago",
        backref="cliente",
        cascade="all, delete-orphan",
        lazy="joined",
    )
