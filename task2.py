import turtle

def draw_koch_curve(turtle_obj, length, level):
    # Рекурсивно малює криву Коха.
    if level == 0:
        turtle_obj.forward(length)
        return

    segment_length = length / 3
    next_level = level - 1

    draw_koch_curve(turtle_obj, segment_length, next_level)
    turtle_obj.left(60)

    draw_koch_curve(turtle_obj, segment_length, next_level)
    turtle_obj.right(120)

    draw_koch_curve(turtle_obj, segment_length, next_level)
    turtle_obj.left(60)

    draw_koch_curve(turtle_obj, segment_length, next_level)

def draw_koch_snowflake(turtle_obj, length, level):
    # Малює сніжинку Коха.
    for _ in range(3):
        draw_koch_curve(turtle_obj, length, level)
        turtle_obj.right(120)

def setup_turtle():
    # Налаштовує вікно та черепашку.
    screen = turtle.Screen()
    screen.title("Сніжинка Коха")

    turtle_obj = turtle.Turtle()
    turtle_obj.speed(0)

    return turtle_obj

def get_recursion_level():
    # Отримує рівень рекурсії від користувача.
    return int(input("Введіть рівень рекурсії: "))

def main():
    level = get_recursion_level()
    turtle_obj = setup_turtle()

    turtle_obj.penup()
    turtle_obj.goto(-200, 100)
    turtle_obj.pendown()

    draw_koch_snowflake(turtle_obj, 400, level)

    turtle.done()

if __name__ == "__main__":
    main()
