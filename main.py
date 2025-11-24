import math

vector = []
axis = {}
n = 0

def adding_axis(axis_data):
    """
    axis_data: list of axis names (strings)
    """
    global n, axis
    for name in axis_data:
        vector.append(0)
        axis[n] = name
        n += 1


def vector_addition(v1, v2):
    for i in range(len(v1)):
        v1[i] += v2[i]

def dot_product(v1, v2):
    return sum(a * b for a, b in zip(v1, v2))

def normal(v):
    return math.sqrt(sum(x**2 for x in v))

def angle(v1, axis_vector):
    dp = dot_product(v1, axis_vector)
    an = normal(v1)
    bn = normal(axis_vector)

    if an == 0 or bn == 0:
        raise ValueError("Angle with a zero-length vector is undefined")

    cos_val = dp / (an * bn)
    if cos_val > 1:
        cos_val = 1
    elif cos_val < -1:
        cos_val = -1

    ang = math.acos(cos_val)
    return math.degrees(ang)

def evaluate(change):
    """
    Apply 'change' to the global vector,
    then find the axis with the smallest angle to the new vector.
    Returns the axis *name*.
    """
    global axis

    vector_addition(vector, change)

    min_angle = 360.0
    best_axis_index = None

    for i in range(len(vector)):
        if vector[i] == 0:
            continue

        basis = [0] * len(vector)
        basis[i] = 1

        ang = angle(vector, basis)

        if ang < min_angle:
            min_angle = ang
            best_axis_index = i

    if best_axis_index is None:
        return None

    return axis[best_axis_index]

def LOAD(file):
    """
    LOAD [axis name file]
    """
    with open(file, "r") as f:
        data = f.read().splitlines()
    adding_axis(data)

def ADD(v):
    """
    ADD [vector]
    """
    return evaluate(v)

def main():
    while True:
        arg = input("> ")
        if not arg.strip():
            continue

        arg = arg.split()

        match arg[0]:
            case "LOAD":
                if len(arg) < 2:
                    print(LOAD.__doc__)
                    continue
                LOAD(arg[1])

            case "ADD":
                if len(arg) < 2:
                    print(ADD.__doc__)
                    continue
                change = [float(x) for x in arg[1:]]
                result = ADD(change)
                print(result)

            case "EXIT":
                break

            case _:
                print("Unknown command")

main()
