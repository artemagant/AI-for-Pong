# AI itself

import numpy as np

# Layer class
class LayerDense:
    # Init randomly
    def __init__(self, AmountOfInputs, AmountOfNeurons) -> None:
        self.weights = 0.1 * np.random.rand(AmountOfInputs, AmountOfNeurons)
        self.biases = np.zeros((1, AmountOfNeurons))
    # Get randmly mutated child
    def Mutated(self, strength=0.03):
        child = LayerDense(*self.weights.shape)
        child.weights = self.weights + strength * np.random.randn(*self.weights.shape)
        child.biases = self.biases + strength * np.random.randn(*self.biases.shape)
        return child
    # Get output from inputs
    def Forward(self, inputs):
        self.Output = np.dot(inputs, self.weights) + self.biases

# ReLU - max(0, inputs) - to not have negative values
class ActivationReLU:
    def Forward(self, inputs):
        self.Output = np.maximum(0, inputs)

# Softmax - make the some of all of the outputs to be 1
class ActivationSowtmax:
    def Forward(self, inputs):
        exp_values = np.exp(inputs - np.max(inputs, axis=1, keepdims=True))
        probabilities = exp_values / np.sum(exp_values, axis=1, keepdims=True)
        self.Output = probabilities

# Save class
class SaveState:
    # Init
    def __init__(self) -> None:
        self.layers = None
        self.best_score = 0
        self.layers = [0, 0, 0]
    # Update local class memory
    def UpdateBestScore(self, best):
        self.best_score = best
    def UpdateAI(self, layer1, layer2):
        self.layers = [layer1, layer2]
    # Save to the file
    def Save(self, path="best-model.npz"):
        np.savez(path,
                 w1=self.layers[0].weights, b1=self.layers[0].biases,
                 w2=self.layers[1].weights, b2=self.layers[1].biases,
                 best = self.best_score)
    # Load from file
    def Load(self, path="best-model.npz"):
        data = np.load(path, allow_pickle=True)
        layer1 = LayerDense(*data["w1"].shape)
        layer2 = LayerDense(*data["w2"].shape)
        layer1.weights, layer1.biases = data["w1"], data["b1"]
        layer2.weights, layer2.biases = data["w2"], data["b2"]
        self.layers = [layer1, layer2]
        self.best_score = data["best"]
