from tkinter import *
import tkinter as tk
import random

root = tk.Tk()

window_width = 700
window_height = 700

canvas = Canvas(root, bg="black", width=window_width, height=window_height)
canvas.pack(pady=20)

space_size = 20
pos_x = 150
pos_y = 100
width = 20
height = 20
score = 0
direction = "right"

score_label = tk.Label(root, text=f"Score: {score}", font=("JetBrainsMono", 14), fg="white", bg="black")
score_label.pack()

snake = []
snake_tuple = [(200, 200), (180, 200), (160, 200)]

for x, y in snake_tuple:
    segment = canvas.create_rectangle(x, y, x + space_size, y + space_size, fill="blue")
    snake.append(segment)

def generate_apple():
    apple_size = 10
    offset = (space_size - apple_size) // 2
    
    x = random.randint(0, (window_width // space_size) - 1) * space_size
    y = random.randint(0, (window_height // space_size) - 1) * space_size
    
    canvas.create_oval(x + offset, y + offset, x + apple_size + offset, y + apple_size + offset, fill="green", tags="apple")

def check_snake_collision():
    head = snake_tuple[0]
    body = snake_tuple[1:]
    
    if head in body:
        game_over()

def check_apple_collision():
    global new_head, score
   
    apple_coords = canvas.bbox("apple")
    collision = canvas.find_overlapping(*apple_coords)
   
    if snake[0] in collision:
        canvas.delete("apple")

        score += 1
        new_segment = canvas.create_rectangle(snake_tuple[-1][0], snake_tuple[-1][1], snake_tuple[-1][0] + space_size, snake_tuple[-1][1] + space_size, fill="blue")
        snake_tuple.append(snake_tuple[-1])
        snake.append(new_segment)
   
        generate_apple()
        update_score()

generate_apple()

def move_snake():
    global direction
   
    head_x, head_y = snake_tuple[0]
    new_x, new_y = head_x, head_y
   
    if direction == "right":
        new_x = head_x + space_size
    elif direction == "left":
        new_x = head_x - space_size
    elif direction == "up":
        new_y = head_y - space_size
    elif direction == "down":
        new_y = head_y + space_size

    if new_x > window_width - space_size:
        new_x = 0
    elif new_x < 0:
        new_x = window_width - space_size
    if new_y > window_height - space_size:
        new_y = 0
    elif new_y < 0:
        new_y = window_height - space_size

    new_head = (new_x, new_y)
    snake_tuple.insert(0, new_head)

    snake_tuple.pop()
    for square, pos in zip(snake, snake_tuple):
        canvas.coords(square, pos[0], pos[1], pos[0] + space_size, pos[1] + space_size)

    check_apple_collision()
    check_snake_collision()
    root.after(80, move_snake)

def change_direction(new_direction):
    global direction
    
    if new_direction == "right" and direction != "left":
        direction = new_direction
    elif new_direction == "up" and direction != "down":
        direction = new_direction
    elif new_direction == "left" and direction != "right":
        direction = new_direction
    elif new_direction == "down" and direction != "up":
        direction = new_direction

def game_over():
    canvas.delete("all")

    canvas.create_text(window_width // 2, window_height // 3, text="Game Over", fill="red", font=("JetBrainsMono", 48, "bold"))
    canvas.create_text(window_width // 2, window_height // 2.3, text=f"Final Score: {score}", fill="white",font=("JetBrainsMono", 20, "bold"))

    btn_restart = tk.Button(root, text="Jogar Novamente", font=("JetBrainsMono", 14, "bold"), bg="#222", fg="white", command=restart_game)
    canvas.create_window(window_width // 2, window_height // 1.5, window=btn_restart)

def restart_game():
    global snake, snake_tuple, direction, score
    
    canvas.delete("all")
    direction = "right"
    score = 0
    snake = []
    snake_tuple = [(200, 200), (180, 200), (160, 200)]
    
    for x, y in snake_tuple:
        segment = canvas.create_rectangle(x, y, x + space_size, y + space_size, fill="blue")
        snake.append(segment)
    
    update_score()
    generate_apple()
    move_snake()

def update_score():
    score_label.config(text=f"Score: {score}")

root.bind("<Right>", lambda event: change_direction("right"))
root.bind("<Left>", lambda event: change_direction("left"))
root.bind("<Down>", lambda event: change_direction("down"))
root.bind("<Up>", lambda event: change_direction("up"))

label = tk.Label(root, text="Snake Game :D")
label.pack()
root.resizable(False, False)
root.after(20, move_snake)
root.mainloop()
