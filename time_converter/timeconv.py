#Time converter from hours and minutes converting to seconds

#making a function

def convert():
    hours = hours_to_float(input("Amount of hours "))
    minutes = minutes_to_float(input("Amount of minutes "))
    conversion = hours + minutes #formula: 36000 times hours, 60 times minutes
    print(f"Total time converted is {conversion:,}s")


#users can input different kinds of expressing the time by automatically removing those said characters to be functional
def hours_to_float(h):
    h = float(h.rstrip("h" "hr" "hrs" "hours"))
    return h * 3600


def minutes_to_float(m):
    m = float(m.rstrip("m" "minutes"))
    return m * 60

#print output

convert()


