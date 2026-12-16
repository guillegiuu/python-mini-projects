# ============================================================
# BASTA FAZOOLIN' - RESUMEN EXPRESS DE POO
# ============================================================
# 01. POO: organiza el codigo en clases y objetos.
# 02. CLASE: molde que define atributos y metodos.
# 03. OBJETO: instancia creada a partir de una clase.
# 04. __init__: constructor que inicializa atributos.
# 05. self: hace referencia al objeto actual.
# 06. ATRIBUTO: dato guardado en un objeto (self.name).
# 07. METODO: funcion definida dentro de una clase.
# 08. __repr__: representacion textual de un objeto.
# 09. INSTANCIACION: Menu(...) crea un objeto Menu.
# 10. COMPOSICION: una clase contiene objetos de otra.
#
# ESTRUCTURA DEL PROYECTO:
# Business -> lista de objetos Franchise.
# Franchise -> lista de objetos Menu.
# Menu -> diccionario de productos y precios.
#
# NO CONFUNDIR:
# arepas_items  = diccionario {producto: precio}.
# arepas_menu   = objeto de la clase Menu.
# [arepas_menu] = lista con un objeto Menu.
#
# calculate_bill(): suma precios de productos comprados.
# available_menus(): filtra menus por horario mediante for/if.
# append(): agrega el objeto a una lista.
# return fuera del for: devuelve el resultado tras recorrer todo.
#
# RESULTADO: 2 negocios, 3 sucursales y 5 menus.
# ============================================================
