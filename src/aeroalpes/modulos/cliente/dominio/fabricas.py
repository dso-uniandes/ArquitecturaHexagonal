"""Fábricas para la creación de objetos del dominio de cliente

En este archivo usted encontrará las diferentes fábricas para crear
objetos complejos del dominio de cliente

"""

from dataclasses import dataclass

from aeroalpes.seedwork.dominio.entidades import Entidad
from aeroalpes.seedwork.dominio.fabricas import Fabrica
from aeroalpes.seedwork.dominio.repositorios import Mapeador

from .entidades import ClienteNatural
from .excepciones import TipoObjetoNoExisteEnDominioClienteExcepcion


@dataclass
class _FabricaClienteNatural(Fabrica):
    def crear_objeto(self, obj: any, mapeador: Mapeador) -> any:
        if isinstance(obj, Entidad):
            return mapeador.entidad_a_dto(obj)

        cliente: ClienteNatural = mapeador.dto_a_entidad(obj)

        if not hasattr(cliente, "_id"):
            cliente._id = ClienteNatural.siguiente_id()

        cliente.validar_datos_registro()
        return cliente


@dataclass
class FabricaCliente(Fabrica):
    def crear_objeto(self, obj: any, mapeador: Mapeador) -> any:
        if mapeador.obtener_tipo() == ClienteNatural:
            fabrica_cliente = _FabricaClienteNatural()
            return fabrica_cliente.crear_objeto(obj, mapeador)

        raise TipoObjetoNoExisteEnDominioClienteExcepcion()
