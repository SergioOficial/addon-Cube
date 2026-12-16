# Cube OptiFine

Pack de recursos para Cube Unbound 0.6, inspirado en la idea de OptiFine: mejorar la presentación visual mediante modelos, texturas y sonidos optimizados.

> Proyecto comunitario independiente. No está afiliado al creador de Cube Unbound ni a OptiFine.

## Objetivo

- Recursos visuales propios y coherentes.
- Modelos voxel optimizados, sin geometría innecesaria.
- Texturas ligeras y legibles.
- Sonidos opcionales y de tamaño reducido.
- Distribución en ZIP mediante GitHub Actions y GitHub Releases.

## Límites reales

Un pack de recursos puede cambiar modelos, sonidos y texturas de bloque. No modifica por sí solo el motor gráfico: no puede añadir shaders reales, sombras dinámicas, controles de renderizado ni garantizar más FPS. No se anunciarán esas funciones sin soporte específico del motor.

## Compatibilidad

El catálogo comunitario identifica una plantilla oficial de pack de recursos para la edición de pago 0.6. La web oficial anuncia también la Alfa 0.7, pero no se ha confirmado que esa plantilla sea compatible con ella. La compatibilidad se marcará como probada únicamente después de instalar y verificar el pack en el juego.

## Estructura

- `resourcepack/`: carpeta reservada para el pack oficial y sus recursos.
- `docs/PLAN.md`: plan técnico.
- `docs/TESTING.md`: procedimiento de validación y publicación.
- `.github/workflows/validate-pack.yml`: ejecuta pruebas, valida el manifiesto y genera un ZIP cuando el pack está completo.

## Estado de desarrollo

- [x] Repositorio y documentación base.
- [x] Carpeta de destino preparada.
- [x] GitHub Actions para ejecutar pruebas y empaquetar el ZIP cuando exista el manifiesto.
- [x] Validador de archivos y pruebas automáticas (JSON, extensiones, ZIP anidados y tamaño).
- [ ] Recuperar e integrar la plantilla oficial de Cube Unbound y su `pack.json`. La ficha existe en el catálogo, pero no se ha podido obtener el archivo ZIP desde esta sesión.
- [ ] Crear e incorporar los modelos, texturas y sonidos finales.
- [ ] Probar instalación, carga y retirada en Cube Unbound 0.6.
- [ ] Publicar el ZIP final como Release 0.1.0.

**Importante:** todavía no hay un ZIP instalable. El workflow evita crear uno falso mientras falte el `pack.json` oficial. No se inventa un manifiesto porque el juego necesita su formato exacto.

## Documentación

- [Guía oficial de mods](https://wiki.cubeunbound.com/modding.html)
- [Aprende a crear packs](https://comunidad.cubeunbound.com/aprende.html)
- [Plantilla oficial de pack de recursos](https://comunidad.cubeunbound.com/ver.html?id=o-plantilla-pack-recursos)
- [Pruebas y publicación](docs/TESTING.md)

## Créditos

SergioOficial — proyecto comunitario independiente.
