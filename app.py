import math
import matplotlib.pyplot as plt
import streamlit as st

st.title("Pizza Nizar Engineering ♡")
st.subheader("Free Fall Physics Simulator")

g = 9.81

h0 = st.number_input("Initial height (m)", min_value=0.1, max_value=100.0, value=20.0)
m = st.number_input("Mass (kg)", min_value=0.01, max_value=10.0, value=0.1)
k = st.number_input("Drag coefficient (kg/m)", min_value=0.001, max_value=1.0,
                    value=0.02, step=0.001, format="%.3f")

v_limit = math.sqrt(m * g / k)
st.metric("Terminal speed (m/s)", round(v_limit, 3))

dt = min(0.01, 0.1 * math.sqrt(m / (g * k)))


def simulate(h0, m, k, drag):

    h = h0
    v = 0
    t = 0
    steps = 0

    Times = []
    Heights = []
    Velocities = []

    while h > 0:

        Times.append(t)
        Heights.append(h)
        Velocities.append(v)

        if drag:
            a = g - (k / m) * v**2
        else:
            a = g

        h = h - v * dt
        v = v + a * dt
        t = t + dt

        steps += 1

        if steps >= 1000000:
            raise RuntimeError("Simulation step limit exceeded.")

    return Times, Heights, Velocities, t, v


T1, H1, V1, t1, v1 = simulate(h0, m, k, False)
T2, H2, V2, t2, v2 = simulate(h0, m, k, True)

st.header("Simulation Results")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Without air resistance")
    st.metric("Fall time (s)", round(t1, 3))
    st.metric("Impact speed (m/s)", round(v1, 3))

with col2:
    st.subheader("With air resistance")
    st.metric("Fall time (s)", round(t2, 3))
    st.metric("Impact speed (m/s)", round(v2, 3))

st.header("Height Comparison")

fig1, ax1 = plt.subplots()
ax1.plot(T1, H1, label="Without air resistance")
ax1.plot(T2, H2, label="With air resistance")
ax1.set_xlabel("Time (s)")
ax1.set_ylabel("Height (m)")
ax1.grid(True)
ax1.legend()
st.pyplot(fig1)
plt.close(fig1)

st.header("Speed Comparison")

fig2, ax2 = plt.subplots()
ax2.plot(T1, V1, label="Without air resistance")
ax2.plot(T2, V2, label="With air resistance")
ax2.axhline(y=v_limit, linestyle="--", label="Terminal speed")
ax2.set_xlabel("Time (s)")
ax2.set_ylabel("Speed (m/s)")
ax2.grid(True)
ax2.legend()
st.pyplot(fig2)
plt.close(fig2)
