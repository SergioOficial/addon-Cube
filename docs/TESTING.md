# Pruebas y publicación

## Estado actual

La estructura de GitHub y la validación automática están preparadas. El paquete instalable sigue bloqueado hasta incorporar la plantilla oficial de pack de recursos, que contiene el `pack.json` real y sus rutas válidas. No se debe publicar un ZIP vacío o con un manifiesto inventado.

## Prueba en Cube Unbound 0.6

1. Copiar la plantilla oficial a `resourcepack/` sin cambiar su manifiesto.
2. Añadir los recursos en las rutas de esa plantilla.
3. Ejecutar el workflow **Validate Cube OptiFine**.
4. Descargar el artefacto ZIP que produce Actions.
5. Instalarlo siguiendo el procedimiento de packs de recursos de Cube Unbound 0.6.
6. Comprobar que aparece en la lista, que carga sin avisos y que los modelos, texturas y sonidos se muestran correctamente.
7. Retirarlo y confirmar que el juego vuelve a los recursos originales.
8. Registrar dispositivo, versión exacta del juego y resultado antes de marcar la versión como probada.

## Criterios de publicación

- El ZIP contiene el contenido del pack en su raíz, no una carpeta contenedora adicional.
- Incluye el `pack.json` oficial.
- Todos los JSON son válidos.
- No contiene ejecutables, DLL ni APK.
- No se afirma que incorpora shaders, sombras dinámicas o mejoras de FPS sin soporte comprobado del motor.
