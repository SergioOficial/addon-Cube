# Criterios del paquete

La comunidad oficial admite ZIP de hasta 40 MB con archivos de datos: JSON, modelos `.vox`, imágenes, WAV, OGG, OBJ y textos. No admite programas ejecutables ni ZIP anidados.

El validador local y de CI comprueba:
- presencia de `pack.json` de la plantilla oficial;
- sintaxis JSON;
- extensiones de archivos admitidas;
- ausencia de ZIP anidados;
- límite de 40 MB.

El validador no sustituye la prueba dentro del juego ni comprueba nombres/rutas internas que dependen de la plantilla oficial.
