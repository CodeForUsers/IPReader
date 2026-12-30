import unittest
from unittest.mock import Mock, patch

from utils import consultar_ip, extraer_ficha, limpiar_ip, validar_ip


class ValidarIpTests(unittest.TestCase):
    def test_acepta_ipv4_e_ipv6(self):
        self.assertTrue(validar_ip("8.8.8.8"))
        self.assertTrue(validar_ip("2001:4860:4860::8888"))

    def test_acepta_espacios_alrededor(self):
        self.assertEqual(limpiar_ip("  1.1.1.1  "), "1.1.1.1")
        self.assertTrue(validar_ip("  1.1.1.1  "))

    def test_rechaza_basura(self):
        self.assertFalse(validar_ip(""))
        self.assertFalse(validar_ip("no-es-ip"))
        self.assertFalse(validar_ip("8.8.8.8/32"))


class ExtraerFichaTests(unittest.TestCase):
    def test_campos_nulos_quedan_como_no_disponible(self):
        ficha = extraer_ficha(
            {
                "ip": "1.1.1.1",
                "network": {
                    "cidr": "1.1.1.0/24",
                    "autonomous_system": {
                        "asn": 13335,
                        "name": "CLOUDFLARENET",
                        "organization": "Cloudflare, Inc.",
                    },
                },
                "location": {
                    "city": None,
                    "country": None,
                    "timezone": None,
                    "latitude": None,
                    "longitude": None,
                },
            },
            "1.1.1.1",
        )
        self.assertEqual(ficha["ciudad"], "No disponible")
        self.assertEqual(ficha["pais"], "No disponible")
        self.assertIsNone(ficha["coords"])
        self.assertFalse(ficha["sin_datos_publicos"])

    def test_ip_privada_no_rompe(self):
        ficha = extraer_ficha(
            {
                "ip": "127.0.0.1",
                "network": {
                    "cidr": "127.0.0.0/8",
                    "autonomous_system": None,
                },
                "location": None,
            },
            "127.0.0.1",
        )
        self.assertEqual(ficha["cidr"], "127.0.0.0/8")
        self.assertEqual(ficha["asn"], "No disponible")
        self.assertEqual(ficha["pais"], "No disponible")
        self.assertTrue(ficha["sin_datos_publicos"])

    def test_coordenada_cero_es_valida(self):
        ficha = extraer_ficha(
            {
                "ip": "0.0.0.0",
                "network": {},
                "location": {"latitude": 0.0, "longitude": 0.0},
            }
        )
        self.assertEqual(ficha["coords"], (0.0, 0.0))


class ConsultarIpTests(unittest.TestCase):
    @patch("utils.requests.get")
    def test_json_ilegible(self, get_mock):
        respuesta = Mock()
        respuesta.status_code = 200
        respuesta.json.side_effect = ValueError("no json")
        get_mock.return_value = respuesta

        datos, error = consultar_ip("8.8.8.8")
        self.assertIsNone(datos)
        self.assertIn("no se puede leer", error)

    @patch("utils.requests.get")
    def test_404(self, get_mock):
        respuesta = Mock()
        respuesta.status_code = 404
        get_mock.return_value = respuesta

        datos, error = consultar_ip("8.8.8.8")
        self.assertIsNone(datos)
        self.assertIn("no tiene datos", error)


if __name__ == "__main__":
    unittest.main()
