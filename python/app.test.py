import unittest
from app import es_par


class TestEsPar(unittest.TestCase):
    def test_numero_par(self):
        """
        Se prueba con números pares positivos, negativos y cero; pasa si todos devuelven True
        """
        self.assertTrue(es_par(4), "El número 4 debería ser par")
        self.assertTrue(es_par(0), "El número 0 debería ser par")
        self.assertTrue(es_par(-2), "El número -2 debería ser par")

    def test_numero_impar(self):
        """
        Se prueba con números impares positivos y negativos y pasa cuando todas las funciones devuelven False
        """
        self.assertFalse(es_par(3), "El número 3 debería ser impar")
        self.assertFalse(es_par(-1), "El número -1 debería ser impar")
        self.assertFalse(es_par(7), "El número 7 debería ser impar")


if __name__ == "__main__":
    unittest.main(verbosity=2)
    TestEsPar().test_numero_par()
    TestEsPar().test_numero_impar()
