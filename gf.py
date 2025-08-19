import turtle
import random
import math

# Inisialisasi layar
screen = turtle.Screen()
screen.setup(800, 600)
screen.bgcolor("lightskyblue")
screen.title("Happy Girlfriend Day!")
screen.tracer(0)  # Mematikan animasi default untuk animasi yang lebih halus

# Fungsi untuk membuat turtle baru
def create_turtle():
    t = turtle.Turtle()
    t.hideturtle()
    t.speed(0)
    return t

# Fungsi untuk menggambar hati
def draw_heart(t, x, y, size, color):
    t.penup()
    t.goto(x, y - size * 0.5)
    t.color(color)
    t.begin_fill()
    t.left(140)
    t.forward(size)
    for _ in range(200):
        t.right(1)
        t.forward(size * 0.01)
    t.left(120)
    for _ in range(200):
        t.right(1)
        t.forward(size * 0.01)
    t.forward(size)
    t.end_fill()
    t.setheading(0)

# Fungsi untuk menggambar bunga
def draw_flower(t, x, y, size):
    colors = ["pink", "purple", "yellow", "red", "orange"]
    t.penup()
    t.goto(x, y)
    for _ in range(6):
        t.color(random.choice(colors))
        t.begin_fill()
        t.circle(size, 60)
        t.left(120)
        t.circle(size, 60)
        t.left(120)
        t.end_fill()
        t.left(60)
    t.color("green")
    t.pensize(3)
    t.goto(x, y - 50)

# Fungsi untuk menulis teks dengan efek ketikan
def type_text(t, text, x, y, font_size, color):
    t.penup()
    t.goto(x, y)
    t.color(color)
    for char in text:
        t.write(char, align="center", font=("Arial", font_size, "bold"))
        t.forward(font_size / 2)
        screen.update()
        turtle.time.sleep(0.05)  # Dipercepat
    t.goto(x, y)

# Kelas untuk hati yang bergerak
class MovingHeart:
    def __init__(self, x, y, size, color):
        self.turtle = create_turtle()
        self.x = x
        self.y = y
        self.size = size
        self.color = color
        self.speed = random.uniform(3, 7)  # Kecepatan yang lebih tinggi
        self.angle = random.uniform(0, 2 * math.pi)
        draw_heart(self.turtle, x, y, size, color)
    
    def move(self):
        self.x += math.cos(self.angle) * self.speed
        self.y += math.sin(self.angle) * self.speed
        if abs(self.x) > 400 or abs(self.y) > 300:
            self.angle = random.uniform(0, 2 * math.pi)
        self.turtle.clear()
        draw_heart(self.turtle, self.x, self.y, self.size, self.color)

# Fungsi untuk menangani klik
def on_click(x, y):
    hearts.append(MovingHeart(x, y, 20, random.choice(["red", "pink", "purple"])))

# Membuat turtle untuk elemen-elemen berbeda
background = create_turtle()
text_turtle = create_turtle()
flower_turtle = create_turtle()

# Menggambar latar belakang
background.penup()
background.goto(-400, -300)
background.color("lightgreen")
background.begin_fill()
for _ in range(2):
    background.forward(800)
    background.left(90)
    background.forward(150)
    background.left(90)
background.end_fill()

# Menggambar bunga-bunga
for _ in range(10):
    draw_flower(flower_turtle, random.randint(-350, 350), random.randint(-250, -100), random.randint(10, 20))

# Membuat hati-hati yang bergerak
hearts = [MovingHeart(random.randint(-350, 350), random.randint(0, 250), 30, "red") for _ in range(5)]

# Menulis pesan dengan efek ketikan
type_text(text_turtle, "Happy Girlfriend Day!", 0, 220, 36, "deeppink")
type_text(text_turtle, "Para jones", 0, 170, 24, "purple")
type_text(text_turtle, "Love you!", 0, -220, 18, "blue")

# Mengatur fungsi klik
screen.onclick(on_click)

# Animasi utama
while True:
    for heart in hearts:
        heart.move()
    screen.update()
    turtle.time.sleep(0.01)  # Waktu delay yang lebih pendek untuk animasi yang lebih cepat

screen.mainloop()