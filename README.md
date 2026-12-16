# Cube OptiFine

Pack visual para Cube Unbound, inspirado en la idea de OptiFine: ofrecer una presentación visual configurable y recursos optimizados.

> Proyecto comunitario independiente. No está afiliado al creador de Cube Unbound ni a OptiFine.

## Qué queremos conseguir

- Recursos visuales propios y coherentes.
- Modelos y texturas optimizados para evitar geometría innecesaria.
- Variantes visuales donde el formato del juego lo permita.
- Sonidos opcionales y ligeros.
- ZIP instalable y versiones descargables desde GitHub Releases.

## Lo que un pack de recursos NO puede hacer

Un pack de recursos puede cambiar modelos, sonidos y texturas de bloque, pero no modifica por sí solo el motor gráfico. Por eso no anunciaremos shaders reales, sombras dinámicas nuevas, controles de renderizado ni aumentos garantizados de FPS. Esas funciones necesitarían soporte específico del motor o una API/plugin nativo.

## Compatibilidad

La guía oficial consultada indica:
- La alfa gratuita 0.2.5.2 admite mods de contenido.
- Los packs de recursos (carpeta `resourcepacks/`) son para la edición de pago 0.6.
- En Android, los ZIP de mods se abren con Cube Unbound; la instalación de packs debe seguir el flujo que indique la versión compatible.

**Objetivo inicial:** pack de recursos para Cube Unbound 0.6. No se marcará como compatible hasta probarlo en el juego.

## Estructura del proyecto

- `resourcepack/`: contenido del pack (se añadirá siguiendo la plantilla oficial).
- `docs/`: notas de diseño, compatibilidad y pruebas.
- `.github/workflows/`: empaquetado automático para GitHub Releases.

## Estado

- [x] Repositorio inicializado.
- [x] Alcance realista definido.
- [ ] Integrar la plantilla oficial y su `pack.json`.
- [ ] Crear el primer conjunto de recursos optimizados.
- [ ] Validar la carga en Cube Unbound 0.6.
- [ ] Generar ZIP de instalación.
- [ ] Publicar Release 0.1.0.

## Documentación oficial

- [Guía de mods](https://wiki.cubeunbound.com/modding.html)
- [Aprende a crear un pack de recursos](https://comunidad.cubeunbound.com/aprende.html)
- [Plantilla oficial de pack de recursos](https://comunidad.cubeunbound.com/ver.html?id=o-plantilla-pack-recursos)

## Créditos

SergioOficial — proyecto comunitario independiente.
