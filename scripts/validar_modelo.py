import yaml
ARCHIVO = "modelos/modelo_red.yaml"
with open(ARCHIVO, "r", encoding="utf-8") as archivo:
    modelo = yaml.safe_load(archivo)
infra = modelo["infraestructura"]
print("VALIDACION DEL MODELO DE RED")
print("----------------------------")
print("Infraestructura:", infra["nombre"])
hosts = infra["hosts"]
switches = infra["switches"]
enlaces = infra["enlaces"]
print("Cantidad de hosts:", len(hosts))
print("Cantidad de switches:", len(switches))
print("Cantidad de enlaces:", len(enlaces))
nombres = {
    equipo["nombre"]
    for equipo in hosts + switches
}
errores = []
for enlace in enlaces:
    if enlace["origen"] not in nombres:
        errores.append(
            f"Origen inexistente: {enlace['origen']}"
        )
    if enlace["destino"] not in nombres:
        errores.append(
            f"Destino inexistente: {enlace['destino']}"
        )
if errores:
    print("\nERRORES ENCONTRADOS:")
    for error in errores:
        print("-", error)
else:
    print("\nModelo validado correctamente.")
