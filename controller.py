class NetworkController:
    def __init__(self, network, view, dataset, epochs=6_000_000):
        self.network = network
        self.view = view
        self.dataset = dataset
        self.epochs = epochs
    
    def run(self):
        self.view.show_training_started()
        for i in range(self.epochs):
            for x1, x2, target in self.dataset:
                self.network.forward(x1, x2)
                self.network.train(target)
        self.view.show_training_complete()
        self.view.show_predictions(self.network, self.dataset)