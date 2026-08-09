"""Repositorios para el manejo de persistencia de objetos de dominio en la capa de infrastructura del dominio de cliente

En este archivo usted encontrará los diferentes repositorios para
persistir objetos dominio (agregaciones) en la capa de infraestructura del dominio de cliente

"""

from uuid import UUID

from aeroalpes.config.db import db
from aeroalpes.modulos.cliente.dominio.entidades import ClienteNatural
from aeroalpes.modulos.cliente.dominio.repositorios import RepositorioClientesNaturales

from .dto import ClienteNatural as ClienteNaturalDTO
from .mapeadores import MapeadorClienteNatural


class RepositorioClientesNaturalesSQLite(RepositorioClientesNaturales):

    def __init__(self):
        self._mapeador = MapeadorClienteNatural()

    def obtener_por_id(self, id: UUID) -> ClienteNatural:
        cliente_dto = db.session.query(ClienteNaturalDTO).filter_by(id=str(id)).one()
        return self._mapeador.dto_a_entidad(cliente_dto)

    def obtener_por_email(self, address: str, dominio: str) -> ClienteNatural | None:
        cliente_dto = (
            db.session.query(ClienteNaturalDTO)
            .filter_by(email_address=address, email_dominio=dominio)
            .first()
        )
        if cliente_dto is None:
            return None
        return self._mapeador.dto_a_entidad(cliente_dto)

    def obtener_todos(self) -> list[ClienteNatural]:
        clientes_dto = db.session.query(ClienteNaturalDTO).all()
        return [self._mapeador.dto_a_entidad(cliente_dto) for cliente_dto in clientes_dto]

    def agregar(self, cliente: ClienteNatural):
        cliente_dto = self._mapeador.entidad_a_dto(cliente)
        db.session.add(cliente_dto)
        db.session.commit()

    def actualizar(self, cliente: ClienteNatural):
        cliente_dto = self._mapeador.entidad_a_dto(cliente)
        db.session.merge(cliente_dto)
        db.session.commit()

    def eliminar(self, entity_id: UUID):
        db.session.query(ClienteNaturalDTO).filter_by(id=str(entity_id)).delete()
        db.session.commit()
