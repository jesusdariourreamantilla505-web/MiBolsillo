gastos = []


def mostrar_menu():
    print("\nMIBOLSILLO -- REGISTRO DE GASTOS")
    print("===")
    print("FONDO DE EMPLEADOS UNIDOS")
    print("1. Registrar gasto")
    print("2. Listar gastos")
    print("3. Ver total gastado")
    print("4. Salir")
    print("===")


def registrar_gasto():
    descripcion = input("Descripción: ").strip()
    categoria = input("Categoría: ").strip()
    valor = input("Valor: ")
    while not valor.isdigit() or int(valor) == 0:
        print("El valor debe ser un numero mayor que cero. Intente nuevamente.")
        valor = input("Valor: ")
    valor = float(valor)

    gasto = {
        "descripcion": descripcion,
        "categoria": categoria,
        "valor": valor,
    }
    gastos.append(gasto)
    print(f'Gasto "{descripcion}" registrado correctamente.')


def listar_gastos():
    if not gastos:
        print("No hay gastos registrados.")
        return

    print("\n--- Gastos registrados ---")
    for i, gasto in enumerate(gastos, start=1):
        print(f"{i}. {gasto['descripcion']} - {gasto['categoria']} - ${gasto['valor']:.0f}")

    print("Cantidad de gastos:", len(gastos))


def ver_total_gastado():
    total = sum(gasto["valor"] for gasto in gastos)
    print(f"\nGastos registrados: {len(gastos)}")
    print(f"Total gastado: ${total:,.0f}".replace(",", "."))

    print("Total por categoria:")
    categorias = []
    for gasto in gastos:
        if gasto["categoria"] not in categorias:
            categorias.append(gasto["categoria"])

    for categoria in categorias:
        suma = 0
        for gasto in gastos:
            if gasto["categoria"] == categoria:
                suma = suma + gasto["valor"]
        print(categoria, "=", suma)

    if len(gastos) > 0:
        mayor = gastos[0]
        for gasto in gastos:
            if gasto["valor"] > mayor["valor"]:
                mayor = gasto
        print("El gasto mas caro fue:", mayor["descripcion"], "con", mayor["valor"])


def main():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()
        print("=====")

        if opcion == "1":
            registrar_gasto()
        elif opcion == "2":
            listar_gastos()
        elif opcion == "3":
            ver_total_gastado()
        elif opcion == "4":
            print("Saliendo del programa...")
            break
        else:
            print("Opción no válida. Intente nuevamente.")


if __name__ == "__main__":
    main()