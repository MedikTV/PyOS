# Velikost "plochy"
width = 20
height = 10

# Vytvoření textové mřížky
for y in range(height):
    line = ""
    for x in range(width):
        if x == y:       # podmínka pro úhlopříčku
            line += "\\"
        else:
            line += " "
    print(line)
