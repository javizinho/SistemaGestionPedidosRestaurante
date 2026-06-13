class Producto:
    def __init__(self, id, nombre, precio, categoria):
        self.id = id
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria

    def mostrar(self):
        print(f"[{self.id:2}] {self.nombre:<22} {self.categoria:<14} ${self.precio:.2f}")


class Cliente:
    def __init__(self, id, nombre, telefono):
        self.id = id
        self.nombre = nombre
        self.telefono = telefono

    def mostrar(self):
        print(f"[{self.id:2}] {self.nombre:<22} Tel: {self.telefono}")


class LineaPedido:
    def __init__(self, producto, cantidad):
        self.producto = producto
        self.cantidad = cantidad

    def get_subtotal(self):
        return self.producto.precio * self.cantidad

    def mostrar(self):
        print(f"    - {self.producto.nombre:<22} x{self.cantidad} = ${self.get_subtotal():.2f}")


class Pedido:
    def __init__(self, id, cliente):
        self.id = id
        self.cliente = cliente
        self.lineas = []

    def agregar_producto(self, producto, cantidad):
        self.lineas.append(LineaPedido(producto, cantidad))

    def calcular_total(self):
        total = 0
        for linea in self.lineas:
            total += linea.get_subtotal()
        return total

    def mostrar(self):
        print(f"\nPedido #{self.id} | Cliente: {self.cliente.nombre}")
        print("-" * 50)

        if not self.lineas:
            print("    (Sin productos)")
        else:
            for linea in self.lineas:
                linea.mostrar()

            print("-" * 50)
            print(f"TOTAL: ${self.calcular_total():.2f}")


class Restaurante:
    def __init__(self):
        self.menu = []
        self.clientes = []
        self.pedidos = []

        self.next_cliente_id = 1
        self.next_pedido_id = 1

        self.cargar_menu()

    def cargar_menu(self):
        self.menu.append(Producto(1, "Ceviche de camaron", 8.50, "Entrada"))
        self.menu.append(Producto(2, "Patacones con hogao", 3.50, "Entrada"))
        self.menu.append(Producto(3, "Sopa del dia", 4.00, "Entrada"))
        self.menu.append(Producto(4, "Ensalada fresca", 3.00, "Entrada"))

        self.menu.append(Producto(5, "Seco de pollo", 7.50, "Almuerzo"))
        self.menu.append(Producto(6, "Arroz con menestra", 6.50, "Almuerzo"))
        self.menu.append(Producto(7, "Churrasco completo", 12.00, "Almuerzo"))
        self.menu.append(Producto(8, "Filete de pescado", 10.50, "Almuerzo"))
        self.menu.append(Producto(9, "Pollo a la plancha", 8.00, "Almuerzo"))
        self.menu.append(Producto(10, "Almuerzo ejecutivo", 5.50, "Almuerzo"))

        self.menu.append(Producto(11, "Jugo natural", 2.00, "Bebida"))
        self.menu.append(Producto(12, "Gaseosa", 1.50, "Bebida"))
        self.menu.append(Producto(13, "Agua mineral", 1.00, "Bebida"))
        self.menu.append(Producto(14, "Limonada", 2.50, "Bebida"))

        self.menu.append(Producto(15, "Flan de caramelo", 3.00, "Postre"))
        self.menu.append(Producto(16, "Helado 2 bolas", 2.50, "Postre"))
        self.menu.append(Producto(17, "Torta del dia", 3.50, "Postre"))

    def buscar_producto(self, id):
        for producto in self.menu:
            if producto.id == id:
                return producto
        return None

    def buscar_cliente(self, id):
        for cliente in self.clientes:
            if cliente.id == id:
                return cliente
        return None

    def buscar_pedido(self, id):
        for pedido in self.pedidos:
            if pedido.id == id:
                return pedido
        return None

    def separador(self, titulo):
        print("\n" + "-" * 25)
        print(titulo)
        print("-" * 25)

    def registrar_cliente(self):
        self.separador("REGISTRAR CLIENTE")

        nombre = input("Nombre: ")
        telefono = input("Telefono: ")

        cliente = Cliente(self.next_cliente_id, nombre, telefono)
        self.clientes.append(cliente)

        print(f"Cliente registrado con ID {self.next_cliente_id}")

        self.next_cliente_id += 1

    def crear_pedido(self):
        self.separador("CREAR PEDIDO")

        if not self.clientes:
            print("Primero registre un cliente.")
            return

        self.mostrar_clientes()

        id_cliente = int(input("\nID Cliente: "))

        cliente = self.buscar_cliente(id_cliente)

        if cliente is None:
            print("Cliente no encontrado.")
            return

        pedido = Pedido(self.next_pedido_id, cliente)
        self.pedidos.append(pedido)

        print(f"Pedido #{self.next_pedido_id} creado para {cliente.nombre}")

        self.next_pedido_id += 1

        while True:
            self.mostrar_menu()

            id_producto = int(
                input("\nIngrese ID del producto (0 para terminar): ")
            )

            if id_producto == 0:
                break

            producto = self.buscar_producto(id_producto)

            if producto is None:
                print("ID invalido.")
                continue

            cantidad = int(input(f"Cantidad de {producto.nombre}: "))

            if cantidad <= 0:
                print("Cantidad invalida.")
                continue

            pedido.agregar_producto(producto, cantidad)

            print(f"Agregado: {producto.nombre} x{cantidad}")

        pedido.mostrar()

    def mostrar_menu(self):
        print("\n" + "-" * 50)
        print(f"{'ID':<5}{'Producto':<22}{'Categoria':<14}Precio")
        print("-" * 50)

        categoria_actual = ""

        for producto in self.menu:
            if producto.categoria != categoria_actual:
                categoria_actual = producto.categoria
                print(f"\n--- {categoria_actual} ---")

            producto.mostrar()

        print("-" * 50)

    def mostrar_pedido(self):
        self.separador("MOSTRAR PEDIDO")

        if not self.pedidos:
            print("No existen pedidos.")
            return

        id_pedido = int(input("ID Pedido: "))

        pedido = self.buscar_pedido(id_pedido)

        if pedido is None:
            print("Pedido no encontrado.")
            return

        pedido.mostrar()

    def mostrar_clientes(self):
        self.separador("CLIENTES REGISTRADOS")

        if not self.clientes:
            print("No existen clientes.")
            return

        for cliente in self.clientes:
            cliente.mostrar()

    def mostrar_todos_pedidos(self):
        self.separador("TODOS LOS PEDIDOS")

        if not self.pedidos:
            print("No existen pedidos.")
            return

        for pedido in self.pedidos:
            pedido.mostrar()


def mostrar_menu_principal():
    print("\n===== RESTAURANTE =====")
    print("1. Registrar Cliente")
    print("2. Crear Pedido")
    print("3. Ver Menu")
    print("4. Ver Pedido")
    print("5. Ver Clientes")
    print("6. Ver Todos los Pedidos")
    print("7. Salir")


def main():
    restaurante = Restaurante()

    while True:
        mostrar_menu_principal()

        opcion = int(input("Opcion: "))

        if opcion == 1:
            restaurante.registrar_cliente()
        elif opcion == 2:
            restaurante.crear_pedido()
        elif opcion == 3:
            restaurante.mostrar_menu()
        elif opcion == 4:
            restaurante.mostrar_pedido()
        elif opcion == 5:
            restaurante.mostrar_clientes()
        elif opcion == 6:
            restaurante.mostrar_todos_pedidos()
        elif opcion == 7:
            print("Hasta luego")
            break
        else:
            print("Opcion invalida")


if __name__ == "__main__":
    main()