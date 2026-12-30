import ipaddress

import requests

API_URL = "https://ip.guide/{ip}"
SIN_DATO = "No disponible"
CABECERAS = {
    "Accept": "application/json",
    "User-Agent": "IPReader/1.1 (+https://github.com/CodeForUsers/IPReader)",
}


def limpiar_ip(ip):
    """Quita espacios alrededor de la IP introducida."""
    if ip is None:
        return ""
    return str(ip).strip()


def validar_ip(ip):
    """Valida si una cadena es una dirección IPv4 o IPv6 válida."""
    ip = limpiar_ip(ip)
    if not ip:
        return False
    try:
        ipaddress.ip_address(ip)
        return True
    except ValueError:
        return False


def _como_dict(valor):
    return valor if isinstance(valor, dict) else {}


def texto(valor):
    """Convierte un campo de la API en texto legible."""
    if valor is None or valor == "":
        return SIN_DATO
    return str(valor)


def extraer_ficha(datos, ip_pedida=""):
    """Normaliza la respuesta de ip.guide, incluidos los campos nulos."""
    datos = _como_dict(datos)
    red = _como_dict(datos.get("network"))
    sistema = _como_dict(red.get("autonomous_system"))
    lugar = _como_dict(datos.get("location"))

    lat = lugar.get("latitude")
    lon = lugar.get("longitude")
    coords = None
    try:
        if lat is not None and lon is not None:
            coords = (float(lat), float(lon))
    except (TypeError, ValueError):
        coords = None

    return {
        "ip": texto(datos.get("ip") or ip_pedida),
        "cidr": texto(red.get("cidr")),
        "asn": texto(sistema.get("asn")),
        "proveedor": texto(sistema.get("name")),
        "organizacion": texto(sistema.get("organization")),
        "pais": texto(lugar.get("country")),
        "ciudad": texto(lugar.get("city")),
        "zona": texto(lugar.get("timezone")),
        "latitud": texto(lat),
        "longitud": texto(lon),
        "coords": coords,
        "sin_datos_publicos": not sistema and not lugar,
    }


def consultar_ip(ip, timeout=10):
    """Consulta ip.guide y devuelve (datos, error)."""
    ip = limpiar_ip(ip)
    url = API_URL.format(ip=ip)
    try:
        respuesta = requests.get(url, timeout=timeout, headers=CABECERAS)
    except requests.exceptions.Timeout:
        return None, "La consulta ha tardado demasiado. Prueba otra vez."
    except requests.exceptions.RequestException:
        return None, "No se ha podido conectar con ip.guide. Revisa la red e inténtalo de nuevo."

    if respuesta.status_code == 404:
        return None, "ip.guide no tiene datos para esa dirección."
    if respuesta.status_code != 200:
        return None, f"ip.guide respondió con el código {respuesta.status_code}."

    try:
        datos = respuesta.json()
    except ValueError:
        return None, "ip.guide devolvió una respuesta que no se puede leer."

    if not isinstance(datos, dict):
        return None, "ip.guide devolvió una respuesta que no se puede leer."

    return datos, None
