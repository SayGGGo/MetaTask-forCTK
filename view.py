class NetworkView:
    def show_training_started(self):
        print("start network training")
    
    def show_training_complete(self):
        print("finish network training")
    
    def show_predictions(self, network, dataset):
        for x1, x2, target in dataset:
            output = network.forward(x1, x2)
            result = 1 if output > 0.5 else 0
            print(
                f"Входы: {x1}, {x2} | Выход: {output:.4f} | "
                f"Предсказание: {result} | Ожидалось: {target}"
            )
    
    def show_registry(self, registry):
        print("registry networks:", ", ".join(registry))