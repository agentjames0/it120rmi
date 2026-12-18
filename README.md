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
├── screenshots/      # Server and client terminal output screenshots
└── README.md         # Setup and usage instructions
```

## Prerequisites

- Python 3.10+
- `Pyro5`

Install the dependency:

```bash
pip install -r PYTHON_RMI_LAB/requirements.txt
```

*(or `pip install Pyro5`)*

## How to Run

Open **two terminals** inside the `PYTHON_RMI_LAB` directory:

### 1. Start the Server (Terminal 1)

```bash
cd PYTHON_RMI_LAB
python server.py
```

The server starts an embedded Pyro5 Name Server on `127.0.0.1:9090`, exports the four `ProductImpl` objects (`product.laptop`, `product.mobile`, `product.charger`, `product.powerbank`), and waits for incoming client requests.

### 2. Run the Client (Terminal 2)

```bash
cd PYTHON_RMI_LAB
python client.py
```

The client connects to the Name Server, looks up each remote `Product` object, invokes `get_name()`, `get_description()`, and `get_price()` remotely, and prints the retrieved details.

### 3. Stopping the Server

Press `Ctrl + C` in the server terminal to shut down cleanly.

## Screenshots

### Terminal Output
![Screenshot 1](PYTHON_RMI_LAB/screenshots/Screenshot%202026-12-18%20205917.png)

![Screenshot 2](PYTHON_RMI_LAB/screenshots/Screenshot%202026-12-18%20205952.png)
