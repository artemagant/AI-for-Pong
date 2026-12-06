# Main file for Catch Game AI
# It has 1 hidden layer
# Training procces is random
# About 10000 generations is needed for ai t be able to learn the game fully

# Imports
from os import error

from pyray import *

from tqdm import tqdm
import numpy as np

from .Paddle import Paddle
from .Ball import Ball
from .Collision import CollisionPlay
from .AI import LayerDense
from .AI import ActivationReLU
from .AI import ActivationSowtmax
from .AI import SaveState

from .GameEnv import GameEnv

# Make inicial size of a Playing window
WindowSize = Vector2(800, 450)

# Init paddle (Player)
paddle = Paddle(WindowSize, Vector2(25, 10), 10, WHITE)
# Init ball
ball = Ball(WindowSize, 5, 5, WHITE)
# Init object to check collisions between the paddle and the ball
collision = CollisionPlay(paddle, ball)

# Init game env - get state of game an move player
game_env = GameEnv(ball, paddle, collision)
# Init save object for models
save = SaveState()

# Init activation layers
activation1 = ActivationReLU()
activation2 = ActivationSowtmax() # I dont use it in this project, but i will in thee future

# Init save path
save_path = None

# Function to load model from save file
def LoadModel():
    print(f"Loading {save_path}")
    # See, if model under save_path is exists and is valid
    try:
        save.Load(save_path)
        print("Model Loaded Successfully")
    # If not, give an error and create default model
    except error as e:
        print(e)
        ans = input("Continue with random model?(Y, n) ")
        if ans == "no" or ans == "n":
            return False
        else:
            # Init defalt model 
            # layer1 - 5 inputs - n outputs (neurons)
            # layer2 - n inputs - 3 outputs (neurons)
            # More n - more rime it is to train the model
            # Optiomal amout is 8
            # Change them, to change models
            # You would need to create new model for each change
            save.layers = [LayerDense(5, 8), LayerDense(8, 3)]
    return True


# Function to play the game yourself
def PlayYourself():
    init_window(int(WindowSize.x), int(WindowSize.y), "Ai Plays Pong")
    set_target_fps(60)
    
    while not window_should_close():
        action = 1
        if is_key_down(KeyboardKey.KEY_A):
            action += -1
        if is_key_down(KeyboardKey.KEY_D):
            action += 1
        _, done, _ = game_env.Frame(action)
        if done:
            game_env.Reset()
        begin_drawing()
        clear_background(BLACK)
        game_env.Draw()
        end_drawing()
    close_window()

# Function to get action from AI
# 0 - move left, 1 - stay still, 2 - move right
def GetAction(layer1, layer2, inputs):
    # Forward inputs (Game state) through first layer
    layer1.Forward(inputs)
    # Activate an output with ReLU activation - max(0, outputs)
    activation1.Forward(layer1.Output)
    # Forward activated outputs through layer2
    layer2.Forward(activation1.Output)
    # Get action (move) fro the most liked answer from layer2
    action = int(np.argmax(layer2.Output))
    return action

# Simulate one game and return score
def play_through(layer1, layer2, max_frames=2500):
    inputs = game_env.Reset()
    done = False

    catches = 0
    for _ in range(max_frames):
        action = GetAction(layer1, layer2, inputs)
        reward, done, inputs = game_env.Frame(action)
        if reward > 0:
            catches += 1
        if done:
            break

    return catches

# Get an average score from 'games' amout of games
def Evaluate(layer1, layer2, games=10, _tqdm=False):
    # No more Mutating inside evaluation, because w alredy doing it inside our training loop
    # _tqdm for last evakuation of 100 games
    if _tqdm:
        return sum(play_through(layer1, layer2) for _ in tqdm(range(games))) / games
    return sum(play_through(layer1, layer2) for _ in range(games)) / games

# Function to train the model
def SimulateGames():
    # Get, how much generations to train
    sessions = int(input("How much game to simulate? "))
    print("Starting Training")
    print("Last best score: ", save.best_score)
    # Load layers
    layers = save.layers
    layer1, layer2 = layers[0], layers[1]
    # Evaluate current best store
    best_score = Evaluate(layer1, layer2)
    # Start training loop
    for _ in tqdm(range(sessions)):
        # Mutate layers here
        child1, child2 = layer1.Mutated(), layer2.Mutated()
        score = Evaluate(child1, child2)
        # If childs are better, then parents - evolve and save
        if score > save.best_score:
            layer1, layer2, best_score = child1, child2, score
            save.UpdateAI(layer1, layer2)
            save.UpdateBestScore(best_score)
            save.Save(save_path)
            print("\nNew Best Score: ", best_score)
    # At the end, see average score in 100 games
    layers = save.layers
    print("Running evaluation on 100 games: ")
    score = Evaluate(layers[0], layers[1], 100, True)
    print("Average in 100 games: ", score)

# Function, to see loaded model play the game
def SeeItPlay():
    init_window(int(WindowSize.x), int(WindowSize.y), "Ai Plays Pong")
    set_target_fps(60)
    layers = save.layers
    layer1, layer2 = layers[0], layers[1]
    game_env.Reset()
    while not window_should_close():
        action = GetAction(layer1, layer2, game_env.State())
        _, done, _ = game_env.Frame(action)
        if done:
            game_env.Reset()
        begin_drawing()
        clear_background(BLACK)
        game_env.Draw()
        end_drawing()
    close_window()

# Main function, that is called with uv run catch
def main() -> None:
    global save_path 
    save_path = input("Enter model name: ")
    if not LoadModel():
        print("Aborting")
        return
    inp = input("What to do?\n\t1 - Train\n\t2 - See model play\n\t3 - Play yourself\n: ")
    if inp == "1":
        SimulateGames()
    if inp == "2":
        SeeItPlay()
    if inp == "3":
        PlayYourself()
