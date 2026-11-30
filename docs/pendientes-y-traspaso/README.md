# Estado, pendientes y traspaso del sistema

- `estado-pendientes-y-traspaso.md`: la fuente. Se edita aquí.
- `acta-de-entrega-formal.md`: el acta de entrega del software, con cómo accede la universidad al código (transferir el repositorio, colaborador o copia con historial) y el inventario firmable.
- Las versiones en Word y PDF (con el contacto del autor y espacio para firmas) se entregan aparte y se generan a partir de esta fuente.

Es la lista viva de lo que falta al cierre de la práctica: qué quedó terminado, qué no, por qué y de quién depende cada pendiente. Cuando se cierre uno, cambie su estado en la ficha y en la matriz del capítulo 7, suba la versión y anote el cambio en «Control de versiones».

Sigue la estructura del manual del administrador (ISO/IEC/IEEE 26514) y el proceso de transición de ISO/IEC/IEEE 12207.

Para regenerar un Word sencillo desde la fuente:

```bash
cd docs/pendientes-y-traspaso
pandoc estado-pendientes-y-traspaso.md --toc -o estado-pendientes-y-traspaso.docx
```
