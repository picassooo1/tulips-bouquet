import turtle
import math
import random
import time

# Animated tulip bouquet — standard Python (no extra packages needed)

WIDTH, HEIGHT = 900, 700
screen = turtle.Screen()
screen.setup(WIDTH, HEIGHT)
screen.bgcolor("#080a10")
screen.title("A bouquet growing 🌷")
screen.tracer(0)

pen = turtle.Turtle(visible=False)
pen.speed(0)
pen.pensize(2)

COLORS = [
    "#f28ba8", "#f6d65b", "#b99be8", "#f28b62",
    "#f4e8d8", "#dc79a9", "#a8c7dc"
]

# Each tulip has a position, height, color, and slight lean.
flowers = []
for i in range(15):
    x = -220 + (i % 5) * 110 + random.randint(-22, 22)
    y = 120 - (i // 5) * 65 + random.randint(-12, 12)
    height = random.randint(145, 220)
    flowers.append((x, y, height, COLORS[i % len(COLORS)], random.randint(-22, 22)))

def line(points, color, width=3):
    pen.penup()
    pen.goto(points[0])
    pen.pencolor(color)
    pen.pensize(width)
    pen.pendown()
    for point in points[1:]:
        pen.goto(point)
    pen.penup()

def leaf(x, y, direction, size=55):
    pen.penup()
    pen.goto(x, y)
    pen.setheading(direction)
    pen.pencolor("#397b50")
    pen.fillcolor("#24583c")
    pen.pensize(2)
    pen.pendown()
    pen.begin_fill()
    pen.circle(size, 65)
    pen.left(115)
    pen.circle(size, 65)
    pen.end_fill()
    pen.penup()

def stem(x, base_y, top_y, lean):
    line([(x, base_y), (x + lean * 0.45, (base_y + top_y) / 2),
          (x + lean, top_y)], "#438456", 5)
    leaf(x + lean * 0.25, base_y + 45, 35 if lean >= 0 else 145, 48)
    leaf(x + lean * 0.65, base_y + 85, 155 if lean >= 0 else 25, 42)

def tulip(x, y, color, scale=1.0):
    # Rounded cup-shaped tulip with three visible petal lobes.
    w = 28 * scale
    h = 48 * scale
    pen.pensize(2)
    pen.pencolor(color)
    pen.fillcolor(color)
    pen.penup()
    pen.goto(x - w, y)
    pen.pendown()
    pen.begin_fill()
    pen.goto(x - w * 0.9, y + h * 0.55)
    pen.circle(w * 0.62, 115)
    pen.goto(x, y + h * 0.78)
    pen.circle(w * 0.62, 115)
    pen.goto(x + w, y + h * 0.55)
    pen.goto(x + w * 0.85, y)
    pen.goto(x - w, y)
    pen.end_fill()
    pen.penup()
    # subtle center highlight
    pen.pencolor("#ffe6d8")
    pen.pensize(2)
    pen.goto(x, y + 7 * scale)
    pen.setheading(90)
    pen.pendown()
    pen.forward(12 * scale)
    pen.penup()

def wrap_bouquet():
    # Paper cone and tied ribbon
    line([(-270, -240), (-150, 60), (155, 60), (270, -240), (35, -315), (-270, -240)],
         "#b6bdc9", 3)
    line([(-245, -215), (0, -290), (245, -215)], "#697586", 2)
    line([(-75, -265), (-35, -325), (0, -275), (35, -325), (75, -265)],
         "#e28aa8", 5)
    line([(-35, -325), (-35, -390), (35, -390), (35, -325)], "#e28aa8", 5)

def text_label(message, y):
    pen.penup()
    pen.goto(0, y)
    pen.color("#d9dce6")
    pen.write(message, align="center", font=("Courier", 14, "normal"))

# Draw the bouquet gradually, one flower at a time.
base_y = -250
for index, (x, y, height, color, lean) in enumerate(flowers):
    top_y = y - 10
    stem(x, base_y, top_y, lean)
    screen.update()
    time.sleep(0.12)

    # Petals open from a small bud to a full tulip.
    for step in range(1, 9):
        pen.clear()
        # redraw all stems and leaves already grown
        for old_x, old_y, old_h, old_color, old_lean in flowers[:index + 1]:
            stem(old_x, base_y, old_y - 10, old_lean)
        scale = step / 8
        tulip(x + lean, top_y, color, scale)
        screen.update()
        time.sleep(0.055)

# Final full bouquet
pen.clear()
for x, y, height, color, lean in flowers:
    stem(x, base_y, y - 10, lean)
    tulip(x + lean, y - 10, color, 1.0)
wrap_bouquet()
text_label("a little bouquet, grown with code", -440)
screen.update()
screen.exitonclick()
