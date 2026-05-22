class Persona:
    def __init__(self, nombre: str, documento: str):
        self._nombre    = nombre
        self._documento = documento
    @property
    def nombre(self) -> str:
        return self._nombre
    @property
    def documento(self) -> str:
        return self._documento
    def __str__(self) -> str:
        return f"{self._nombre} (Doc: {self._documento})"