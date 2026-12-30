# IP Reader

Consulta datos públicos de una dirección IPv4 o IPv6: rango de red, ASN, operador y ubicación aproximada. Los datos salen de [ip.guide](https://ip.guide/).

Hay una versión de terminal y otra web con Streamlit.

## Requisitos

- Python 3.9 o superior

## Instalación

```bash
git clone https://github.com/CodeForUsers/IPReader.git
cd IPReader
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Terminal

```bash
python3 ipreader.py 8.8.8.8
```

Si no pasas la IP, el programa la pide.

## Web

```bash
streamlit run ipreader_app.py
```

## Pruebas

```bash
python3 -m unittest discover -s tests
```

## Docker

```bash
docker build -t ipreader .
docker run --rm -p 8501:8501 ipreader
```

Luego abre `http://localhost:8501`.

## Notas

- Las IP privadas o de loopback (`127.0.0.1`, `192.168.1.1`, `::1`) suelen no tener ASN ni ubicación. El programa lo indica y no se cae.
- ip.guide a menudo deja la ciudad vacía. En ese caso verás `No disponible`.
- La geolocalización es aproximada.

## Licencia

MIT. Ver [LICENSE](LICENSE).
