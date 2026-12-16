# Plan de desarrollo — Cube OptiFine

## Enfoque

Cube OptiFine será un **pack de recursos**, no un parche del ejecutable. Su objetivo inicial es aportar recursos visuales optimizados: modelos con menos vóxeles cuando sea posible, texturas legibles y consistentes, y audio opcional ligero.

## Fases

### Fase 0 — Base
- Confirmar que el objetivo es Cube Unbound 0.6.
- Copiar la plantilla oficial sin inventar campos de `pack.json`.
- Mantener nombres de recursos y rutas exactamente como espera el juego.

### Fase 1 — Primer paquete visual
- Preparar una pequeña selección de modelos/texturas.
- Mantener el estilo voxel original del juego.
- Evitar duplicar archivos del juego si no hace falta.
- Medir tamaño del ZIP y revisar rutas.

### Fase 2 — Optimización de recursos
- Reducir geometría innecesaria en modelos propios.
- Evitar imágenes y sonidos innecesariamente grandes.
- No prometer más FPS: el rendimiento depende del dispositivo y del motor.

### Fase 3 — Distribución
- Validar instalación y retirada.
- Crear ZIP reproducible.
- Publicar versiones etiquetadas en GitHub Releases.

## Límites técnicos

Un pack de recursos cambia modelos, sonidos y texturas de bloque. No puede añadir por sí solo opciones del motor, shaders, sombras dinámicas, distancia de renderizado ni algoritmos de iluminación. Para eso haría falta soporte oficial específico del juego.
