# ============================================================
# SOFTWARE ENGINEERING IN PYTHON I - CODECADEMY
# PROYECTO: BASTA FAZOOLIN'
# ============================================================
# Sistema de negocios, franquicias y menus mediante POO.
# ============================================================

# Tasks 1, 2, 7 y 9 - Clase para representar un menu.
class Menu:
    def __init__(self, name, items, start_time, end_time):
        self.name = name  # Nombre del menu.
        self.items = items  # Diccionario de productos y precios.
        self.start_time = start_time  # Hora de apertura.
        self.end_time = end_time  # Hora de cierre.

    def __repr__(self):
        return f"{self.name} menu available from {self.start_time} to {self.end_time}"

    def calculate_bill(self, purchased_items):
        total = 0  # Acumulador del importe.
        for p in purchased_items:  # Recorremos los productos comprados.
            precio = self.items[p]  # Buscamos su precio.
            total += precio  # Sumamos al total.
        return total  # Devolvemos el importe.

# Task 3 - Productos y objeto Brunch.
brunch_items = {
    'pancakes': 7.50,
    'waffles': 9.00,
    'burger': 11.00,
    'home fries': 4.50,
    'coffee': 1.50,
    'espresso': 3.00,
    'tea': 1.00,
    'mimosa': 10.50,
    'orange juice': 3.50
}
brunch = Menu("brunch", brunch_items, 11, 16)

# Task 4 - Productos y objeto Early Bird.
early_bird_items = {
    'salumeria plate': 8.00,
    'salad and breadsticks (serves 2, no refills)': 14.00,
    'pizza with quattro formaggi': 9.00,
    'duck ragu': 17.50,
    'mushroom ravioli (vegan)': 13.50,
    'coffee': 1.50,
    'espresso': 3.00
}
early_bird = Menu("early_bird", early_bird_items, 15, 18)

# Task 5 - Productos y objeto Dinner.
dinner_items = {
    'crostini with eggplant caponata': 13.00,
    'caesar salad': 16.00,
    'pizza with quattro formaggi': 11.00,
    'duck ragu': 19.50,
    'mushroom ravioli (vegan)': 13.50,
    'coffee': 2.00,
    'espresso': 3.00
}
dinner = Menu("dinner", dinner_items, 17, 23)

# Task 6 - Productos y objeto Kids.
kids_items = {
    'chicken nuggets': 6.50,
    'fusilli with wild mushrooms': 12.00,
    'apple juice': 3.00
}
kids = Menu("kids", kids_items, 11, 21)

# Task 8 - Representacion del menu.
print("\n01. REPRESENTACION DEL MENU")
print(brunch)

# Task 10 - Importe del pedido Brunch.
items = ["pancakes", "home fries", "coffee"]
print("\n02. FACTURA BRUNCH")
print(brunch.calculate_bill(items))

# Task 11 - Importe del pedido Early Bird.
early_bird_order = ["salumeria plate", "mushroom ravioli (vegan)"]
print("\n03. FACTURA EARLY BIRD")
print(early_bird.calculate_bill(early_bird_order))

# Tasks 12, 13, 15 y 16 - Clase para sucursales.
class Franchise:
    def __init__(self, address, menus):
        self.address = address  # Direccion.
        self.menus = menus  # Lista de objetos Menu.

    def __repr__(self):
        return self.address  # Mostramos la direccion.

    def available_menus(self, time):
        available_menus = []  # Lista de resultados.
        for menu in self.menus:  # Recorremos los menus.
            if time >= menu.start_time and time < menu.end_time:
                available_menus.append(menu)  # Agregamos el objeto disponible.
        return available_menus  # Devolvemos todos los resultados.

# Task 14 - Instanciamos dos sucursales.
menus = [brunch, early_bird, dinner, kids]
flagship_store = Franchise("1232 West End Road", menus)
new_installment = Franchise("12 East Mulberry Street", menus)

# Task 15 - Probamos la representacion.
print("\n04. DIRECCIONES DE LAS SUCURSALES")
print(flagship_store)
print(new_installment)

# Task 17 - Menus a las 12.
print("\n05. MENUS DISPONIBLES A LAS 12 HS")
print(flagship_store.available_menus(12))

# Task 18 - Menus a las 17.
print("\n06. MENUS DISPONIBLES A LAS 17 HS")
print(flagship_store.available_menus(17))

# Tasks 19 y 20 - Clase para negocios.
class Business:
    def __init__(self, name, franchises):
        self.name = name  # Nombre del negocio.
        self.franchises = franchises  # Lista de sucursales.

# Task 21 - Creamos el primer negocio.
franchises = [flagship_store, new_installment]
basta = Business("Basta Fazoolin' with My Heart", franchises)
print("\n07. PRIMER NEGOCIO")
print(basta.name)
print(basta.franchises)

# Task 22 - Productos y menu de arepas.
arepas_items = {
    'arepa pabellon': 7.00,
    'pernil arepa': 8.50,
    'guayanes arepa': 8.00,
    'jamon arepa': 7.50
}
arepas_menu = Menu("Take a' Arepa", arepas_items, 10, 20)

# Task 23 - Nueva sucursal con un unico menu.
arepas_place = Franchise("189 Fitzgerald Avenue", [arepas_menu])

# Task 24 - Nuevo negocio con una sucursal.
arepas = Business("Take a' Arepa", [arepas_place])

# Pruebas adicionales de las clases.
print("\n08. SEGUNDO NEGOCIO")
print(arepas.name)
print(arepas.franchises)
print("\n09. MENU DE AREPAS A LAS 12 HS")
print(arepas_place.available_menus(12))
print("\n10. FACTURA DEL MENU DE AREPAS")
print(arepas_menu.calculate_bill(["arepa pabellon", "jamon arepa"]))

# Tasks 25 y 26 - Cierre y video opcional de Codecademy.
