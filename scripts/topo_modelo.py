from pathlib import Path
from mininet.topo import Topo
import yaml


class ModeloTopo(Topo):
    def build(self):
        archivo = Path.cwd() / "modelos" / "modelo_red.yaml"
        with open(archivo, "r", encoding="utf-8") as f:
            modelo = yaml.safe_load(f)

        infra = modelo["infraestructura"]

        # Crear switches
        for sw in infra["switches"]:
            self.addSwitch(
                sw["nombre"],
                protocols=sw["protocolo"]
            )

        # Crear hosts
        for host in infra["hosts"]:
            self.addHost(
                host["nombre"],
                ip=host["ip"]
            )

        # Crear enlaces
        for enlace in infra["enlaces"]:
            self.addLink(
                enlace["origen"],
                enlace["destino"]
            )


topos = {
    "modelo": lambda: ModeloTopo()
}
