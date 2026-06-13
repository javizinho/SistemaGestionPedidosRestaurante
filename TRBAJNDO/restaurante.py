
# VALIDACIÓN que se tuvieron en cuenta  para que el sistema minimo tenga validadciones adecuadas


class InputValidator:
    def leer_int(self, msg):
        while True:
            x = input(msg)
            if x.isdigit():
                return int(x)
            print("Error: ingrese un numero")

    def leer_int_min(self, msg, minimo):
        while True:
            x = input(msg)
            if x.isdigit():
                x = int(x)
                if x >= minimo:
                    return x
            print("Error: valor invalido")

    def leer_texto(self, msg):
        while True:
            x = input(msg)
            if x.strip() and x.replace(" ", "").isalpha():
                return x
            print("Error: texto invalido")

    def leer_tel(self, msg):
        while True:
            x = input(msg)
            if x.isdigit():
                return x
            print("Error: telefono invalido")

class Producto:
    def __init__(self, id, nombre, precio, categoria):
        self.id = id
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria


class Cliente:
    def __init__(self, id, nombre, telefono):
        self.id = id
        self.nombre = nombre
        self.telefono = telefono


class LineaPedido:
    def __init__(self, producto, cantidad):
        self.producto = producto
        self.cantidad = cantidad


class Pedido:
    def __init__(self, id, cliente):
        self.id = id
        self.cliente = cliente
        self.lineas = []

# SISTEMA
class Restaurante:
    def __init__(self):
        self.val = InputValidator()

        self.menu = [
            Producto(1, "Ceviche", 8.5, "Entrada"),
            Producto(2, "Patacones", 3.5, "Entrada"),
            Producto(3, "Sopa", 4.0, "Entrada"),
            Producto(4, "Ensalada", 3.0, "Entrada"),
            Producto(5, "Seco pollo", 7.5, "Almuerzo"),
            Producto(6, "Menestra", 6.5, "Almuerzo"),
            Producto(7, "Churrasco", 12.0, "Almuerzo"),
            Producto(8, "Pescado", 10.5, "Almuerzo"),
            Producto(9, "Pollo plancha", 8.0, "Almuerzo"),
            Producto(10, "Ejecutivo", 5.5, "Almuerzo"),
            Producto(11, "Jugo", 2.0, "Bebida"),
            Producto(12, "Gaseosa", 1.5, "Bebida"),
            Producto(13, "Agua", 1.0, "Bebida"),
            Producto(14, "Limonada", 2.5, "Bebida"),
            Producto(15, "Flan", 3.0, "Postre"),
        ]

        self.clientes = []
        self.pedidos = []

        self.id_cliente = 1
        self.id_pedido = 1

    # BÚSQUEDA ÚNICA (SUSTITUYE TODAS LAS ANTERIORES)
    def buscar(self, lista, id):
        return next((x for x in lista if x.id == id), None)
    
    # UTILIDAD DE IMPRESIÓN
    def sep(self, t):
        print("\n" + "-" * 30)
        print(t)
        print("-" * 30)
        
    # FUNCIONES
    def registrar_cliente(self):
        self.sep("CLIENTE")

        c = Cliente(
            self.id_cliente,
            self.val.leer_texto("Nombre: "),
            self.val.leer_tel("Telefono: ")
        )

        self.clientes.append(c)
        self.id_cliente += 1

        print("Cliente registrado")

    def crear_pedido(self):
        self.sep("PEDIDO")

        if not self.clientes:
            print("No hay clientes")
            return

        idc = self.val.leer_int_min("ID cliente: ", 1)
        cliente = self.buscar(self.clientes, idc)

        if not cliente:
            print("Cliente no existe")
            return

        p = Pedido(self.id_pedido, cliente)
        self.pedidos.append(p)
        self.id_pedido += 1

        while True:
            self.mostrar_menu()

            idp = self.val.leer_int("ID producto (0 salir): ")
            if idp == 0:
                break

            prod = self.buscar(self.menu, idp)
            if not prod:
                print("Producto invalido")
                continue

            cant = self.val.leer_int_min("Cantidad: ", 1)
            p.lineas.append(LineaPedido(prod, cant))

        # evitar pedidos vacíos
        if not p.lineas:
            self.pedidos.remove(p)
            print("Pedido cancelado")
            return

        self.mostrar_pedido_obj(p)
        
    # MENÚ
    def mostrar_menu(self):
        for cat in sorted(set(p.categoria for p in self.menu)):
            print(f"\n-- {cat} --")
            for p in self.menu:
                if p.categoria == cat:
                    print(f"{p.id} {p.nombre} ${p.precio}")

    def mostrar_pedido_obj(self, p):
        self.sep(f"PEDIDO {p.id}")

        for l in p.lineas:
            print(f"{l.producto.nombre} x{l.cantidad}")

        total = sum(l.producto.precio * l.cantidad for l in p.lineas)
        print("TOTAL:", total)

    def mostrar_pedido(self):
        idp = self.val.leer_int("ID pedido: ")
        p = self.buscar(self.pedidos, idp)

        if not p:
            print("No existe")
            return

        self.mostrar_pedido_obj(p)
# MAIN
def main():
    r = Restaurante()

    while True:
        print("\n1 Cliente\n2 Pedido\n3 Ver menu\n4 Ver pedido\n5 Salir")
        op = r.val.leer_int("Opcion: ")

        if op == 1:
            r.registrar_cliente()
        elif op == 2:
            r.crear_pedido()
        elif op == 3:
            r.mostrar_menu()
        elif op == 4:
            r.mostrar_pedido()
        elif op == 5:
            break
        else:
            print("Opcion invalida")


if __name__ == "__main__":
    main()