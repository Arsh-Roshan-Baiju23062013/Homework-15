import math

def ctf():
    print("Trigonometric Calculator")

    while True:
        try:
            angle_degrees = float(input("Enter the angle in degrees (e.g., 90, 45.5): "))
            angle_radians = math.radians(angle_degrees)
            sine_value = round(math.sin(angle_radians), 4)
            cosine_value = round(math.cos(angle_radians), 4)
            tangent_value = round(math.tan(angle_radians), 4)
            print("\nResults for Angle: {} degrees".format(angle_degrees))
            print("Sine (sin) value:   {}".format(sine_value))
            print("Cosine (cos) value: {}".format(cosine_value))
            if abs(angle_degrees % 180 - 90) < 0.0001 or abs(angle_degrees % 180 + 90) < 0.0001:
                print("Tangent (tan) value: Undefined (approaches infinity)")
            else:
                print("Tangent (tan) value:  {}".format(tangent_value))
            break
        except ValueError:
            print("Invalid input. Please enter a valid number for the angle.")
        except Exception as e:
            print("An unexpected error occurred: {}".format(e))
            break
if __name__ == "__main__":
    ctf()