import math

g = 9.81
h0 = 20

t_exact = math.sqrt(2 * h0 / g)

for dt in [0.5, 0.1, 0.01, 0.001, 0.0001]:

    h = h0
    v = 0
    t = 0

    while h > 0:
        h = h - v * dt
        v = v + g * dt
        t = t + dt

    error = abs(t - t_exact) / t_exact * 100

    print("Time step:", dt)
    print("Fall time:", t)
    print("Relative error:", error, "%")
    print("--------------------")
