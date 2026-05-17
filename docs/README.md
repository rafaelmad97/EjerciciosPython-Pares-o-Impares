# Documentación de la Solución

## 1. Descripción del problema
Se requiere una función que determine si un número entero es par o impar. El sistema debe recibir un número y retornar un valor booleano que indique si es par.

## 2. Análisis del problema
- Entrada: número entero
- Salida: `True` si es par, `False` si es impar
- Restricciones: debe funcionar con números positivos, negativos y cero

## 3. Diseño de la solución
Se implementó una función llamada `es_par(numero)` que utiliza el operador módulo `%` para verificar si el residuo de dividir por 2 es cero.

### Principios aplicados:
- **SRP (Single Responsibility)**: la función tiene una única responsabilidad.
- **Documentación interna**: se usaron docstrings para explicar propósito, parámetros y retorno.

## 4. Validación de la solución
Se crearon pruebas unitarias con `unittest` que cubren los siguientes casos:
- Número par positivo
- Número impar positivo
- Cero
- Número par negativo
- Número impar negativo

Todas las pruebas pasaron correctamente, lo que valida la lógica implementada.

## 5. Posibles mejoras
- Validar que la entrada sea un número entero
- Adaptar la función para recibir listas de números
- Integrar con una interfaz gráfica o API

## 6. Conclusión
La solución cumple con los requisitos funcionales, está documentada y validada mediante pruebas unitarias. Es modular y extensible para futuros desarrollos.