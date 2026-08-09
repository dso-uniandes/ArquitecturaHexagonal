"""Interfaces para los repositorios del dominio de cliente

En este archivo usted encontrará las diferentes interfaces para repositorios
del dominio de cliente

"""

from abc import ABC, abstractmethod
from uuid import UUID

from aeroalpes.modulos.cliente.dominio.entidades import ClienteNatural
from aeroalpes.seedwork.dominio.repositorios import Repositorio


class RepositorioClientesNaturales(Repositorio, ABC):

    @abstractmethod
    def obtener_por_email(self, address: str, dominio: str) -> ClienteNatural | None:
        ...
