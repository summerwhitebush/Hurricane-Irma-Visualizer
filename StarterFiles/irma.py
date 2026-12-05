import turtle


def irma_setup():
    """Creates the Turtle and the Screen with the map background
       and coordinate system set to match latitude and longitude.

       :return: a tuple containing the Turtle and the Screen

       DO NOT CHANGE THE CODE IN THIS FUNCTION!
    """
    import tkinter
    turtle.setup(965, 600)  # set size of window to size of map

    wn = turtle.Screen()
    wn.title("Hurricane Irma")

    # kludge to get the map shown as a background image,
    # since wn.bgpic does not allow you to position the image
    canvas = wn.getcanvas()
    turtle.setworldcoordinates(-90, 0, -17.66, 45)  # set the coordinate system to match lat/long

    map_bg_img = tkinter.PhotoImage(file="images/atlantic-basin.png")

    # additional kludge for positioning the background image
    # when setworldcoordinates is used
    canvas.create_image(-1175, -580, anchor=tkinter.NW, image=map_bg_img)

    t = turtle.Turtle()
    wn.register_shape("images/hurricane.gif")
    t.shape("images/hurricane.gif")

    return (t, wn, map_bg_img)


def irma():
    """Animates the path of hurricane Irma
    """
    (t, wn, map_bg_img) = irma_setup()

    # your code to animate Irma here

    file = open("data/irma.csv", "r")
    
    # Skip the header row
    header = file.readline()
    
    first_point = True
    
    for line in file:
        row = line.strip().split(",")
        if len(row) < 5:
            continue
            
# Extract latitude, longitude, and wind speed from respective columns
        lat = float(row[2])
        lon = float(row[3])
        wind = float(row[4])

        # Determine category, color, and line thickness based on wind speed
        if wind >= 157:
            cat = "Cat 5"
            color = "red"
            size = 5

        elif wind >= 130:
            cat = "Cat 4"
            color = "orange"
            size = 4

        elif wind >= 111:
            cat = "Cat 3"
            color = "yellow"
            size = 3

        elif wind >= 96:
            cat = "Cat 2"
            color = "green"
            size = 2

        elif wind >= 74:
            cat = "Cat 1"
            color = "blue"
            size = 1

        else:
            cat = ""
            color = "white"
            size = 1
            
        # Update turtle pen color and size
        t.pencolor(color)
        t.pensize(size)
        
        # Move turtle to coordinates (longitude is X, latitude is Y)
        if first_point:
            t.penup()
            t.goto(lon, lat)
            t.pendown()
            first_point = False

        else:
            t.goto(lon, lat)
            
        # Display category text if it meets hurricane strength threshold
        if cat != "":
            t.write(" " + cat, font=("Arial", 10, "bold"))

    file.close()
    wn.mainloop()

if __name__ == "__main__":
    irma()
