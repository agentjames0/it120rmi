"""
server.py
Equivalent to ProductImpl.java, ServerImpl.java, and Server.java.

- ProductImpl: Concrete implementation of the Product remote interface,
  exposed to remote callers via @Pyro5.api.expose.
- ServerImpl: Creates the remote Product objects, starts an embedded Pyro5
  Name Server (equivalent to LocateRegistry.createRegistry), exports each
  object on a Pyro5 Daemon, and binds them in the Name Server.
- main(): Entry point that launches the server and listens for client requests.
"""

import threading
import Pyro5.api
import Pyro5.nameserver

from product import Product, REGISTRY_HOST, REGISTRY_PORT, PRODUCT_REGISTRY_NAMES


@Pyro5.api.expose
class ProductImpl(Product):
    """Concrete remote object implementation (equivalent to ProductImpl.java)."""

    def __init__(self, name: str, description: str, price: float) -> None:
        self._name = name
        self._description = description
        self._price = float(price)

    def get_name(self) -> str:
        print(f"[Server] Remote call: get_name() -> '{self._name}'")
        return self._name

    def get_description(self) -> str:
        print(f"[Server] Remote call: get_description() for '{self._name}'")
        return self._description

    def get_price(self) -> float:
        print(f"[Server] Remote call: get_price() for '{self._name}' -> {self._price:.2f}")
        return self._price


class ServerImpl:
    """Manages remote object registration and the Pyro5 daemon (equivalent to ServerImpl.java)."""

    def __init__(self, host: str = REGISTRY_HOST, port: int = REGISTRY_PORT) -> None:
        self.host = host
        self.port = port
        self._ns_daemon = None
        self._daemon = None

    def _create_products(self) -> dict[str, ProductImpl]:
        """Instantiate the remote Product objects."""
        return {
            "laptop": ProductImpl(
                "Laptop",
                "Lenovo ThinkPad 14-inch business laptop, 16GB RAM, 512GB SSD",
                54999.00,
            ),
            "mobile": ProductImpl(
                "Mobile Phone",
                "Samsung Galaxy 5G smartphone, 256GB storage, AMOLED display",
                28500.00,
            ),
            "charger": ProductImpl(
                "Charger",
                "65W GaN USB-C fast wall charger with dual ports",
                1499.00,
            ),
            "powerbank": ProductImpl(
                "Power Bank",
                "20,000mAh portable power bank with 22.5W quick charge",
                2199.00,
            ),
        }

    def start(self) -> None:
        """Start the embedded Name Server, register products, and enter request loop."""
        print("=" * 60)
        print("  Python RMI Server (Pyro5)")
        print("=" * 60)

        # 1. Start embedded Pyro5 Name Server (equivalent to LocateRegistry.createRegistry)
        ns_uri, self._ns_daemon, _ = Pyro5.nameserver.start_ns(
            host=self.host,
            port=self.port,
            enableBroadcast=False,
        )
        ns_thread = threading.Thread(target=self._ns_daemon.requestLoop, daemon=True)
        ns_thread.start()
        print(f"[Server] Name Server started at {ns_uri}")

        # 2. Start Pyro5 Daemon and register ProductImpl objects
        self._daemon = Pyro5.api.Daemon(host=self.host)
        ns = Pyro5.api.locate_ns(host=self.host, port=self.port)

        products = self._create_products()
        print("[Server] Exporting and binding remote Product objects...")
        for key, product_obj in products.items():
            registry_name = PRODUCT_REGISTRY_NAMES[key]
            uri = self._daemon.register(product_obj, objectId=registry_name)
            ns.register(registry_name, uri)
            print(f"  -> Bound '{registry_name}' => {uri}")

        print("-" * 60)
        print("[Server] Exported and bound all objects successfully.")
        print("[Server] Ready and waiting for client RMI requests... (Press Ctrl+C to stop)")
        print("-" * 60)

        try:
            self._daemon.requestLoop()
        except KeyboardInterrupt:
            print("\n[Server] Shutting down...")
        finally:
            self.stop()

    def stop(self) -> None:
        """Cleanly close the Pyro5 daemon and embedded Name Server."""
        if self._daemon is not None:
            self._daemon.close()
        if self._ns_daemon is not None:
            self._ns_daemon.close()
        print("[Server] Shutdown complete.")


def main() -> None:
    """Entry point (equivalent to Server.java)."""
    server = ServerImpl()
    server.start()


if __name__ == "__main__":
    main()
