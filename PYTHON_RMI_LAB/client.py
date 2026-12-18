"""
client.py
Equivalent to Client.java.

Connects to the Pyro5 Name Server (equivalent to LocateRegistry.getRegistry),
looks up each bound remote Product object (equivalent to registry.lookup),
and invokes its remote methods via Pyro5 proxies.
"""

import sys
import Pyro5.api
import Pyro5.errors

from product import REGISTRY_HOST, REGISTRY_PORT, PRODUCT_REGISTRY_NAMES


def main() -> None:
    print("=" * 60)
    print("  Python RMI Client (Pyro5)")
    print("=" * 60)

    try:
        # 1. Locate the Pyro5 Name Server (equivalent to LocateRegistry.getRegistry)
        print(f"[Client] Connecting to Name Server at {REGISTRY_HOST}:{REGISTRY_PORT}...")
        ns = Pyro5.api.locate_ns(host=REGISTRY_HOST, port=REGISTRY_PORT)
        print("[Client] Connected to Name Server successfully.\n")

        # 2. Look up and invoke remote methods on each registered Product
        for key, registry_name in PRODUCT_REGISTRY_NAMES.items():
            uri = ns.lookup(registry_name)
            with Pyro5.api.Proxy(uri) as product_proxy:
                name = product_proxy.get_name()
                description = product_proxy.get_description()
                price = product_proxy.get_price()

                print(f"Product Key  : {key} ({registry_name})")
                print(f"Name         : {name}")
                print(f"Description  : {description}")
                print(f"Price        : PHP {price:,.2f}")
                print("-" * 60)

        print("[Client] All remote method invocations completed successfully.")

    except Pyro5.errors.NamingError as exc:
        print(f"[Client] Error: Could not locate Name Server or bound object: {exc}")
        print("[Client] Make sure server.py is running before starting client.py.")
        sys.exit(1)
    except Pyro5.errors.CommunicationError as exc:
        print(f"[Client] Communication error with remote server: {exc}")
        sys.exit(1)


if __name__ == "__main__":
    main()
