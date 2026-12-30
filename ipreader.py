"""Consulta en terminal los datos públicos de una IPv4 o IPv6."""

import argparse
import sys

from utils import consultar_ip, extraer_ficha, limpiar_ip, validar_ip


def imprimir_ficha(ficha):
    print(ficha["ip"])
    print()
    print("Red")
    print(f"  CIDR            {ficha['cidr']}")
    print(f"  ASN             {ficha['asn']}")
    print(f"  Proveedor       {ficha['proveedor']}")
    print(f"  Organización    {ficha['organizacion']}")
    print()
    print("Ubicación")
    print(f"  País            {ficha['pais']}")
    print(f"  Ciudad          {ficha['ciudad']}")
    print(f"  Zona horaria    {ficha['zona']}")
    print(f"  Latitud         {ficha['latitud']}")
    print(f"  Longitud        {ficha['longitud']}")
    if ficha["sin_datos_publicos"]:
        print()
        print("Esta dirección no tiene ASN ni ubicación públicos.")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Consulta CIDR, ASN y ubicación de una dirección IP."
    )
    parser.add_argument("ip", nargs="?", help="Dirección IPv4 o IPv6")
    args = parser.parse_args(argv)

    ip = limpiar_ip(args.ip if args.ip is not None else input("IP: "))
    if not validar_ip(ip):
        print("Esa IP no es válida. Introduce una IPv4 o IPv6.", file=sys.stderr)
        return 1

    datos, error = consultar_ip(ip)
    if error:
        print(error, file=sys.stderr)
        return 1

    imprimir_ficha(extraer_ficha(datos, ip))
    return 0


if __name__ == "__main__":
    sys.exit(main())
