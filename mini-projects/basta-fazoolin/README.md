# 🍝 Basta Fazoolin' — Restaurant Management System

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Level](https://img.shields.io/badge/Level-Medium-yellow)
![Topic](https://img.shields.io/badge/Topic-OOP-green)

> Proyecto práctico de **Codecademy — Software Engineering in Python I**. Sistema de gestión de restaurantes desarrollado para practicar programación orientada a objetos (POO).

[🏠 Volver a Python Mini Projects](../../README.md) · [📘 Ver ruta de aprendizaje](https://github.com/guillegiuu/from-zero-to-software-engineer)

---

## 🎯 Objetivo

Modelar distintos negocios gastronómicos, sus franquicias y sus menús mediante clases reutilizables. El ejercicio permite calcular facturas y consultar qué menús están disponibles según el horario.

## 🧱 Arquitectura

```text
Business
  └── franchises: lista de Franchise
        └── menus: lista de Menu
              └── items: diccionario {producto: precio}
```

| Clase | Responsabilidad | Métodos |
| --- | --- | --- |
| `Menu` | Productos, precios y horarios | `__init__`, `__repr__`, `calculate_bill()` |
| `Franchise` | Dirección y menús de una sucursal | `__init__`, `__repr__`, `available_menus()` |
| `Business` | Nombre de un negocio y sus sucursales | `__init__` |

## ⚙️ Funcionalidades

- Crear negocios, sucursales y menús reutilizando las mismas clases.
- Calcular el importe de una lista de productos.
- Filtrar menús disponibles en un horario determinado.
- Representar menús y franquicias de forma legible en consola.

**Datos de prueba:** dos negocios (`Basta Fazoolin' with My Heart` y `Take a' Arepa`), tres sucursales y cinco menús distintos.

## ▶️ Ejecución

Requiere **Python 3**. No utiliza bibliotecas externas ni archivos de datos.

```bash
python basta_fazoolin.py
```

### Resultados de ejemplo

```text
02. FACTURA BRUNCH
13.5

03. FACTURA EARLY BIRD
21.5

08. SEGUNDO NEGOCIO
Take a' Arepa
[189 Fitzgerald Avenue]

10. FACTURA DEL MENU DE AREPAS
14.5
```

## 🧠 Conceptos aplicados

`class` · `__init__` · `self` · `__repr__` · instancias · atributos · métodos · composición de objetos · listas · diccionarios · `for` · `if` · `and` · `append()` · `return`.

## 📂 Archivos

- [`basta_fazoolin.py`](./basta_fazoolin.py) — código funcional con comentarios breves en español.
- [`poo_resumen.py`](./poo_resumen.py) — resumen teórico express en formato comentario.

## 🔭 Mejoras futuras

Incorporar validaciones de productos, pruebas automatizadas, precisión monetaria con `Decimal` y persistencia de datos mediante SQLite o PostgreSQL.

---

*Proyecto educativo desarrollado en el marco de Codecademy, documentado como parte de mi formación hacia Python Backend.*
