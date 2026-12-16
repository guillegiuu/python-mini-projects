# 🗼 Towers of Hanoi

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Level](https://img.shields.io/badge/Level-Medium-yellow)
![Topic](https://img.shields.io/badge/Topic-Data-Structures-green)

[🏠 Volver a Python Mini Projects](../../README.md)

---

## 🎯 Descripción

**Towers of Hanoi** es un juego clásico implementado en Python utilizando estructuras de datos como pilas (*stacks*) y nodos (*nodes*).

El objetivo es mover todos los discos desde la torre izquierda hasta la torre derecha respetando las reglas del juego:

- Solo se puede mover un disco a la vez  
- Solo se puede tomar el disco superior  
- No se puede colocar un disco grande sobre uno más chico  

Este proyecto permite entender cómo funcionan las estructuras LIFO y cómo se aplican en un caso real.


---

## 💻 Código

[Ver código](https://github.com/guillegiuu/python-mini-projects/blob/main/mini-projects/towers_of_hanoi/towers_of_hanoi.py)

---

## 🧪 Ejemplo de salida
```
¡Vamos a jugar Towers of Hanoi!

¿Con cuántos discos querés jugar? 3

La cantidad mínima de movimientos para resolverlo es: 7

--- Estado actual de las torres ---
Izquierda: [3, 2, 1]
Medio: []
Derecha: []

Elegí una torre:
Ingresá I para Izquierda
Ingresá M para Medio
Ingresá D para Derecha
> I

Elegí una torre:
> D

--- Estado actual de las torres ---
Izquierda: [3, 2]
Medio: []
Derecha: [1]

Elegí una torre:
> I

Elegí una torre:
> M

--- Estado actual de las torres ---
Izquierda: [3]
Medio: [2]
Derecha: [1]

...

¡Felicitaciones! Resolviste el juego.
Lo resolviste en 7 movimientos.
La cantidad mínima posible era 7 movimientos.
```
---

## 📚 Aprendizajes

- Implementación de una pila (**Stack - LIFO**) usando nodos enlazados  
- Manipulación de referencias entre objetos en estructuras dinámicas  
- Aplicación práctica de estructuras de datos en un problema clásico  
- Validación de reglas y control de errores en inputs del usuario  
- Diseño de un flujo interactivo en terminal (CLI)
