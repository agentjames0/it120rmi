"""
product.py
Equivalent to Product.java (Remote Interface & Shared Definitions).

In Java RMI, Product.java is an interface extending java.rmi.Remote that is
shared between the server and client packages. In Python with Pyro5, we define
an Abstract Base Class (ABC) to enforce the remote contract and store shared
registry configuration constants.
"""

from abc import ABC, abstractmethod

# Shared Name Server (RMI Registry) configuration
REGISTRY_HOST = "127.0.0.1"
REGISTRY_PORT = 9090

# Registered remote object names in the Pyro5 Name Server
PRODUCT_REGISTRY_NAMES = {
    "laptop": "product.laptop",
    "mobile": "product.mobile",
    "charger": "product.charger",
    "powerbank": "product.powerbank",
}


class Product(ABC):
    """Remote interface defining the methods exposed by a Product object."""

    @abstractmethod
    def get_name(self) -> str:
        """Return the product's name."""

    @abstractmethod
    def get_description(self) -> str:
        """Return the product's description."""

    @abstractmethod
    def get_price(self) -> float:
        """Return the product's price."""
