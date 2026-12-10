from funciones import *
import pytest

class TestMaximo:

    def test_correcto(self):
        x = encontrar_numero_maximo([1, 2, 3])
        assert x == 3

class TestClassDemoInstance:
    value = 0

    def test_one(self):
        self.value = 1
        assert self.value == 1

    def test_two(self):
        assert not self.value == 1

class TestPromedio:

    def test_promedio_positivos(self):
        # Arrange (Preparamos los datos)
        notas = [10.0, 8.0, 6.0]

        # Act (Ejecutamos la función)
        resultado = promedio(notas)

        # Assert (Verificamos el resultado)
        assert resultado == 8.0


# 2. Caso con números negativos y decimales
    def test_promedio_negativos_y_decimales(self):
        # Arrange
        temperaturas = [-2.5, 0.0, 2.5]

        # Act
        resultado = promedio(temperaturas)

        # Assert
        assert resultado == 0.0


# 3. Caso de un solo elemento
    def test_promedio_un_elemento(self):
        # Arrange
        lista_unitaria = [7.5]

        # Act
        resultado = promedio(lista_unitaria)

        # Assert
        assert resultado == 7.5


# 4. Caso borde / Error esperado (Lista vacía)
    def test_promedio_lista_vacia(self):
        # Arrange
        lista_vacia = []

        # Act & Assert (En tu código actual, len([]) es 0 y p/0 lanza ZeroDivisionError)
        with pytest.raises(ZeroDivisionError):
            promedio(lista_vacia)

    







