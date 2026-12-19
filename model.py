import math
import random

from meta import NetworkRegistryMeta


class XORNetwork(metaclass=NetworkRegistryMeta):
    def __init__(self):
        self.lr_speed = 0.2
        self.w11 = random.uniform(-1, 1)
        self.w12 = random.uniform(-1, 1)
        self.b1 = random.uniform(-1, 1)
        self.w21 = random.uniform(-1, 1)
        self.w22 = random.uniform(-1, 1)
        self.b2 = random.uniform(-1, 1)
        self.w_out_1 = random.uniform(-1, 1)
        self.w_out_2 = random.uniform(-1, 1)
        self.b_out = random.uniform(-1, 1)
    
    @staticmethod
    def sigmoid(value):
        return 1 / (1 + math.exp(-value))
    
    @staticmethod
    def sigmoid_derivative(value):
        return value * (1 - value)
    
    def forward(self, x1, x2):
        self.x1, self.x2 = x1, x2
        self.h1_out = self.sigmoid(x1 * self.w11 + x2 * self.w12 + self.b1)
        self.h2_out = self.sigmoid(x1 * self.w21 + x2 * self.w22 + self.b2)
        self.final_out = self.sigmoid(
            self.h1_out * self.w_out_1 + self.h2_out * self.w_out_2 + self.b_out
        )
        return self.final_out
    
    def train(self, target):
        out_delta = (target - self.final_out) * self.sigmoid_derivative(self.final_out)
        h1_delta = out_delta * self.w_out_1 * self.sigmoid_derivative(self.h1_out)
        h2_delta = out_delta * self.w_out_2 * self.sigmoid_derivative(self.h2_out)
        
        self.w_out_1 += self.lr_speed * out_delta * self.h1_out
        self.w_out_2 += self.lr_speed * out_delta * self.h2_out
        self.b_out += self.lr_speed * out_delta
        self.w11 += self.lr_speed * h1_delta * self.x1
        self.w12 += self.lr_speed * h1_delta * self.x2
        self.b1 += self.lr_speed * h1_delta
        self.w21 += self.lr_speed * h2_delta * self.x1
        self.w22 += self.lr_speed * h2_delta * self.x2
        self.b2 += self.lr_speed * h2_delta


class ANDNetwork(metaclass=NetworkRegistryMeta):
    def train(self):
        pass
    def forward(self):
        pass