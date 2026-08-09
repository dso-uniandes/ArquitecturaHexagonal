"""Reglas de negocio del dominio de cliente

En este archivo usted encontrará reglas de negocio del dominio de cliente

"""

import re

from aeroalpes.seedwork.dominio.reglas import ReglaNegocio

from .objetos_valor import Cedula, Email, MetodosPago, Nombre

_PATRON_TEXTO_ALFABETICO = re.compile(r"^[a-zA-ZáéíóúÁÉÍÓÚñÑüÜ\s]+$")

_PATRON_EMAIL_RFC822 = re.compile(
    r"(?i)(?:[a-z0-9!#$%&'*+/=?^_`{|}~-]+(?:\.[a-z0-9!#$%&'*+/=?^_`{|}~-]+)*"
    r'|"(?:[\x01-\x08\x0b\x0c\x0e-\x1f\x21\x23-\x5b\x5d-\x7f]|\\[\x01-\x09\x0b\x0c\x0e-\x7f])*")'
    r"@(?:(?:[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\.)+[a-z0-9](?:[a-z0-9-]*[a-z0-9])?"
    r"|\[(?:(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}"
    r"(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?|[a-z0-9-]*[a-z0-9]:"
    r"(?:[\x01-\x08\x0b\x0c\x0e-\x1f\x21\x23-\x5a\x5d-\x7f]|\\[\x01-\x09\x0b\x0c\x0e-\x7f])+)\])"
)

_CEDULA_MINIMA = 100_000
_CEDULA_MAXIMA = 9_999_999_999


class NombreValido(ReglaNegocio):

    def __init__(
        self,
        nombre: Nombre,
        mensaje="El nombre y apellido no pueden ser nulos ni contener caracteres especiales",
    ):
        super().__init__(mensaje)
        self.nombre = nombre

    def es_valido(self) -> bool:
        if not self.nombre.nombres or not self.nombre.apellidos:
            return False

        nombres = self.nombre.nombres.strip()
        apellidos = self.nombre.apellidos.strip()

        if not nombres or not apellidos:
            return False

        return bool(_PATRON_TEXTO_ALFABETICO.match(nombres)) and bool(
            _PATRON_TEXTO_ALFABETICO.match(apellidos)
        )


class EmailValido(ReglaNegocio):

    def __init__(
        self,
        email: Email,
        mensaje="El correo electrónico no cumple con el formato RFC822",
    ):
        super().__init__(mensaje)
        self.email = email

    def es_valido(self) -> bool:
        if not self.email.address or not self.email.dominio:
            return False

        correo_completo = f"{self.email.address}@{self.email.dominio}"
        return bool(_PATRON_EMAIL_RFC822.match(correo_completo))


class CedulaValida(ReglaNegocio):

    def __init__(
        self,
        cedula: Cedula,
        mensaje="La cédula debe ser numérica y tener entre 6 y 10 dígitos",
    ):
        super().__init__(mensaje)
        self.cedula = cedula

    def es_valido(self) -> bool:
        return _CEDULA_MINIMA <= self.cedula.numero <= _CEDULA_MAXIMA


class NombreMetodoPagoValido(ReglaNegocio):

    def __init__(
        self,
        nombre: str,
        mensaje="El nombre del método de pago debe tener entre 5 y 80 caracteres alfabéticos",
    ):
        super().__init__(mensaje)
        self.nombre = nombre

    def es_valido(self) -> bool:
        nombre = self.nombre.strip()

        if len(nombre) < 5 or len(nombre) > 80:
            return False

        return bool(_PATRON_TEXTO_ALFABETICO.match(nombre))


class MetodoPagoExiste(ReglaNegocio):

    def __init__(
        self,
        metodos_pago: list[MetodosPago],
        token: str,
        mensaje="El método de pago no existe",
    ):
        super().__init__(mensaje)
        self.metodos_pago = metodos_pago
        self.token = token

    def es_valido(self) -> bool:
        return any(
            metodo.token_seguridad.valor == self.token for metodo in self.metodos_pago
        )


class MetodoPagoNoDuplicado(ReglaNegocio):

    def __init__(
        self,
        metodos_pago: list[MetodosPago],
        metodo_pago: MetodosPago,
        mensaje="Ya existe un método de pago con el mismo token de seguridad",
    ):
        super().__init__(mensaje)
        self.metodos_pago = metodos_pago
        self.metodo_pago = metodo_pago

    def es_valido(self) -> bool:
        return not any(
            metodo.token_seguridad.valor == self.metodo_pago.token_seguridad.valor
            for metodo in self.metodos_pago
        )


class EmailUnico(ReglaNegocio):

    def __init__(
        self,
        cliente_existente,
        mensaje="Ya existe un usuario registrado con ese correo electrónico",
    ):
        super().__init__(mensaje)
        self.cliente_existente = cliente_existente

    def es_valido(self) -> bool:
        return self.cliente_existente is None
