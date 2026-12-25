
import matplotlib.pyplot as plt

print("Welcome to Pizza Nizar Engineering ♡")

g = 9.81
h0 = float(input("Initial height (m): "))

Times = []
Heights = []
Velocities = []

t = 0

if h0 <= 0:
    print("Invalid height")

else:
    while True:
        h = h0 - 0.5 * g * t**2
        v = g * t

        if h <= 0:
            break

        Times.append(t)
        Heights.append(h)
        Velocities.append(v)
        t = t + 0.01

    print("Times:", Times)
    print("Heights:", Heights)
    print("Velocities:", Velocities)

    plt.xlabel("Time (s)")
    plt.ylabel("Height (m)")
    plt.title("Pizza Nizar Engineering ♡")
    plt.grid(True)
    plt.plot(Times, Heights)
    plt.show()

    plt.figure()
    plt.xlabel("Time (s)")
    plt.ylabel("Speed (m/s)")
    plt.title("Pizza Nizar Engineering ♡")
    plt.grid(True)
    plt.plot(Times, Velocities)
    plt.show()
