from pathlib import Path

# Este script comprueba que estén presentes los archivos principales del portfolio.
carpeta = Path(__file__).parent
archivos = [carpeta / "index.html", carpeta / "css" / "estilos.css"]

for archivo in archivos:
    if archivo.exists():
        print(f"OK: {archivo.relative_to(carpeta)}")
    else:
        print(f"Falta: {archivo.relative_to(carpeta)}")

print("Portfolio listo para abrir en el navegador.")
