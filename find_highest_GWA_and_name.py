# # creates class
class GWAFinder:
    def __init__(self):
        # file name
        self.filename = "GWA.txt"

    # method
    def find_highest(self):
        # opens file
        GWA = open(self.filename, "r")

        # creates empty string
        highest_name = ""
        highest_gwa = 6

        # read and split each line
        for line in GWA:
            numbers = line.split()
            # values
            name = numbers[0]
            gwa = float(numbers[1])
            # check if this GWA is low
            if gwa < highest_gwa:
                highest_gwa = gwa
                highest_name = name

        # prints result
        print("Top student:", highest_name)
        print("GWA:", highest_gwa)

        # 🔒 closes file
        GWA.close()


# creates object and runs
finder = GWAFinder()
finder.find_highest()