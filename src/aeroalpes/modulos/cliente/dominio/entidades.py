"""Entidades del dominio de cliente

En este archivo usted encontrará las entidades del dominio de cliente

"""

from datetime import datetime
from aeroalpes.seedwork.dominio.entidades import AgregacionRaiz, Entidad
from dataclasses import dataclass, field
from .objetos_valor import Nombre, Email, Cedula, Rut, MetodosPago
from .reglas import (
    CedulaValida,
    EmailValido,
    MetodoPagoExiste,
    MetodoPagoNoDuplicado,
    NombreMetodoPagoValido,
    NombreValido,
)

@dataclass
class Usuario(Entidad):
    nombre: Nombre = field(default_factory=Nombre)
    email: Email = field(default_factory=Email)
    metodos_pago: list[MetodosPago] = field(default_factory=list)

@dataclass
class ClienteNatural(AgregacionRaiz, Usuario):
    cedula: Cedula = field(default_factory=Cedula)
    fecha_nacimiento: datetime = field(default_factory=datetime)

    def validar_datos_registro(self) -> None:
        self.validar_regla(NombreValido(self.nombre))
        self.validar_regla(EmailValido(self.email))
        self.validar_regla(CedulaValida(self.cedula))

    def agregar_metodo_pago(self, metodo_pago: MetodosPago) -> None:
        self.validar_regla(NombreMetodoPagoValido(metodo_pago.nombre))
        self.validar_regla(MetodoPagoNoDuplicado(self.metodos_pago, metodo_pago))
        self.metodos_pago.append(metodo_pago)

    def modificar_nombre_metodo_pago(self, token: str, nuevo_nombre: str) -> None:
        self.validar_regla(MetodoPagoExiste(self.metodos_pago, token))
        self.validar_regla(NombreMetodoPagoValido(nuevo_nombre))

        for indice, metodo in enumerate(self.metodos_pago):
            if metodo.token_seguridad.valor == token:
                self.metodos_pago[indice] = MetodosPago(
                    tipo=metodo.tipo,
                    nombre=nuevo_nombre,
                    token_seguridad=metodo.token_seguridad,
                    datos_ofuscados=metodo.datos_ofuscados,
                )
                return

    def eliminar_metodo_pago(self, token: str) -> None:
        self.validar_regla(MetodoPagoExiste(self.metodos_pago, token))
        self.metodos_pago = [
            metodo
            for metodo in self.metodos_pago
            if metodo.token_seguridad.valor != token
        ]

@dataclass
class ClienteEmpresa(Usuario):
    rut: Rut = field(default_factory=Rut)
    fecha_constitucion: datetime = field(default_factory=datetime)
