import random

from controller import NetworkController
from meta import NetworkRegistryMeta
from model import XORNetwork
from view import NetworkView


def main():
    random.seed(42)
    xor_data = [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)]
    
    view = NetworkView()
    view.show_registry(NetworkRegistryMeta.registry)
    
    controller = NetworkController(XORNetwork(), view, xor_data)
    controller.run()


if __name__ == "__main__":
    main()