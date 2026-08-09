"""Objetos valor del dominio de cliente

En este archivo usted encontrará los objetos valor del dominio de cliente

"""
from enum import Enum
from aeroalpes.seedwork.dominio.objetos_valor import ObjetoValor, Ciudad
from dataclasses import dataclass

@dataclass(frozen=True)
class Nombre(ObjetoValor):
    nombres: str
    apellidos: str

@dataclass(frozen=True)
class Email(ObjetoValor):
    address: str
    dominio: str
    es_empresarial: bool

@dataclass(frozen=True)
class Cedula(ObjetoValor):
    numero: int
    ciudad: Ciudad

@dataclass(frozen=True)
class Rut(ObjetoValor):
    numero: int
    ciudad: Ciudad

@dataclass(frozen=True)
class TokenSeguridad(ObjetoValor):
    """Token único que permite recuperar los datos de pago sin persistir información sensible."""

    valor: str

class TipoMetodoPago(Enum):
    TARJETA_CREDITO = "Tarjeta de crédito"
    TARJETA_DEBITO = "Tarjeta de débito"
    TRANSFERENCIA_BANCARIA = "Transferencia bancaria"

@dataclass(frozen=True)
class MetodosPago(ObjetoValor):
    tipo: TipoMetodoPago
    nombre: str
    token_seguridad: TokenSeguridad
    datos_ofuscados: str

