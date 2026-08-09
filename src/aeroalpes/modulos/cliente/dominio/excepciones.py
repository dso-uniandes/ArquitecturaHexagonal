"""Excepciones del dominio de cliente

En este archivo usted encontrará los Excepciones relacionadas
al dominio de cliente

"""

from aeroalpes.seedwork.dominio.excepciones import ExcepcionFabrica


class TipoObjetoNoExisteEnDominioClienteExcepcion(ExcepcionFabrica):
    def __init__(
        self,
        mensaje="No existe una fábrica para el tipo solicitado en el módulo de cliente",
    ):
        self.__mensaje = mensaje

    def __str__(self):
        return str(self.__mensaje)
