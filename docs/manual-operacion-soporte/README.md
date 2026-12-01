# Manual de operación y soporte

- `manual-de-operacion-y-soporte.md`: la fuente. Se edita aquí.
- `manual-de-operacion-y-soporte.pdf`: la versión para entregar, generada a partir de la fuente.

Es para el área de sistemas: operar la plataforma instalada sin Docker (`nativo.sh`) sin depender de quien la desarrolló. Sigue la estructura de ISO/IEC/IEEE 26514, como el manual del administrador. Cuando cambie el servidor, la cuenta de correo, las copias o un comando, actualiza la sección, sube la versión y anota el cambio en «Control de versiones».

Para regenerar un Word sencillo desde la fuente:

```bash
cd docs/manual-operacion-soporte
pandoc manual-de-operacion-y-soporte.md --toc -o manual.docx
```

Luego se abre en Word o LibreOffice, se actualiza el índice y se exporta a PDF.
