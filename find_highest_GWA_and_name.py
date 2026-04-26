# opens the GWA file
GWA = open("GWA.txt", "r")

# creates empty string
highest_name = ""
highest_gwa = 6

for line in GWA:
    numbers = line.split()
    name = numbers[0]
    gwa = float(numbers[1])

    if gwa < highest_gwa:
        highest_gwa = gwa
        highest_name = name

print(highest_name,highest_gwa)

GWA.close()