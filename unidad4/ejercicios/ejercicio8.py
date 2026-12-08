import unittest
def precio(cantidad):
    if cantidad < 0:
        raise ValueError("cantidad negativa")
    return cantidad * 25
class pruebaPrecio(unittest.TestCase):
    def test_compra(self):
        self.assertEqual(precio(3),75)
    def test_cantidad_negative(self):
        with self.assertRaises(ValueError):
            precio(-1)