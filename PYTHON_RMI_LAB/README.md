# Python RMI Lab (Pyro5)

This project translates the core architecture of the multi-file **Java RMI (`JAVA_RMI_IV`)** distributed system into an equivalent Python-based distributed system using **Pyro5 (Python Remote Objects)**.

## Architecture Mapping (Java RMI -> Python Pyro5)

| Java RMI (`JAVA_RMI_IV`) | Python Pyro5 (`PYTHON_RMI_LAB`) | Role |
|---|---|---|
| `Product.java` (`extends Remote`) | `product.py` (`Product(ABC)`) | Remote interface definition & shared registry configuration |
| `ProductImpl.java` (`implements Product`) | `ProductImpl` in `server.py` (`@Pyro5.api.expose`) | Concrete remote object implementation |
| `ServerImpl.java` | `ServerImpl` in `server.py` | Instantiates remote objects, starts embedded Pyro5 Name Server (`LocateRegistry.createRegistry`), exports stubs, and binds names |
| `Server.java` | `main()` in `server.py` | Entry point to launch the server and listen for client requests |
| `Client.java` | `client.py` | Connects to the Name Server (`LocateRegistry.getRegistry`), looks up bound objects (`registry.lookup`), and invokes remote methods via `Pyro5.api.Proxy` |

## Project Structure

```text
PYTHON_RMI_LAB/
├── product.py        # Remote interface & shared registry constants
├── server.py         # Remote object implementation, embedded Name Server, and daemon
├── client.py         # Remote client lookup and method invocation
├── requirements.txt  # Python dependencies (Pyro5)
└── README.md         # Setup and usage instructions
```

## Prerequisites

- Python 3.10+
- `Pyro5`

Install the dependency:

```bash
pip install -r requirements.txt
```

*(or `pip install Pyro5`)*

## How to Run

Open **two terminals** inside the `PYTHON_RMI_LAB` directory:

### 1. Start the Server (Terminal 1)

```bash
python server.py
```

The server starts an embedded Pyro5 Name Server on `127.0.0.1:9090`, exports the four `ProductImpl` objects (`product.laptop`, `product.mobile`, `product.charger`, `product.powerbank`), and waits for incoming client requests.

### 2. Run the Client (Terminal 2)

```bash
python client.py
```

The client connects to the Name Server, looks up each remote `Product` object, invokes `get_name()`, `get_description()`, and `get_price()` remotely, and prints the retrieved details.

### 3. Stopping the Server

Press `Ctrl + C` in the server terminal to shut down cleanly.

## Sample Output

### Server Terminal
```text
============================================================
  Python RMI Server (Pyro5)
============================================================
[Server] Name Server started at PYRO:Pyro.NameServer@127.0.0.1:9090
[Server] Exporting and binding remote Product objects...
  -> Bound 'product.laptop' => PYRO:product.laptop@127.0.0.1:55810
  -> Bound 'product.mobile' => PYRO:product.mobile@127.0.0.1:55810
  -> Bound 'product.charger' => PYRO:product.charger@127.0.0.1:55810
  -> Bound 'product.powerbank' => PYRO:product.powerbank@127.0.0.1:55810
------------------------------------------------------------
[Server] Exported and bound all objects successfully.
[Server] Ready and waiting for client RMI requests... (Press Ctrl+C to stop)
------------------------------------------------------------
[Server] Remote call: get_name() -> 'Laptop'
[Server] Remote call: get_description() for 'Laptop'
[Server] Remote call: get_price() for 'Laptop' -> 54999.00
...
```

### Client Terminal
```text
============================================================
  Python RMI Client (Pyro5)
============================================================
[Client] Connecting to Name Server at 127.0.0.1:9090...
[Client] Connected to Name Server successfully.

Product Key  : laptop (product.laptop)
Name         : Laptop
Description  : Lenovo ThinkPad 14-inch business laptop, 16GB RAM, 512GB SSD
Price        : PHP 54,999.00
------------------------------------------------------------
...
[Client] All remote method invocations completed successfully.
```
