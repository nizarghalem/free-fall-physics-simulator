# Free Fall Physics Simulator

Pizza Nizar Engineering ♡ | Version 2.0

A Python simulator that shows how gravity and quadratic air resistance affect a falling object.

## Live Application

[Launch the interactive simulator](https://pizza-nizar-engineering.streamlit.app/)

## Project Overview

I built this project on my own to connect the physics and math I study with programming.

The simulator compares free fall with and without quadratic air resistance. You can change the initial height, mass and drag coefficient to see how they affect fall time, impact speed and terminal velocity.

## Features

- Web interface built with Streamlit
- Explicit Euler method for numerical integration
- Results that update when you change the inputs
- Height and speed graphs made with Matplotlib
- Theoretical terminal velocity
- Convergence test for the Euler method
- Input limits and numerical safeguards

## Mathematical Model

Acceleration without air resistance:

$$a=g$$

Acceleration with quadratic air resistance:

$$a=g-\frac{k}{m}v^2$$

Terminal velocity:

$$v_{\mathrm{terminal}}=\sqrt{\frac{mg}{k}}$$

The explicit Euler method approximates height and speed step by step:

$$h_{n+1}=h_n-v_n\Delta t$$

$$v_{n+1}=v_n+a_n\Delta t$$

## Simulation Results

Parameters:

- Initial height: 20 m
- Mass: 0.1 kg
- Drag coefficient: 0.02 kg/m
- Gravitational acceleration: 9.81 m/s²

| Metric | Without air resistance | With air resistance |
|---|---:|---:|
| Fall time | 2.03 s | 3.36 s |
| Impact speed | 19.914 m/s | 7.003 m/s |

The theoretical terminal velocity is about 7.004 m/s.

In this example, air resistance increases the fall time by about 65.52% and reduces the impact speed by 64.83%.

## Numerical Convergence Analysis

To check the accuracy of the Euler method, I compare the simulated fall time without air resistance with the exact solution:

$$t_{\mathrm{exact}}=\sqrt{\frac{2h_0}{g}}$$

Relative error in percent:

$$E=\frac{|t_{\mathrm{numerical}}-t_{\mathrm{exact}}|}{t_{\mathrm{exact}}}\times100$$

The test uses five time steps, from 0.5 s down to 0.0001 s. A smaller time step generally gives a more accurate result but needs more calculations.

## Technologies

- Python
- Matplotlib
- Streamlit
- GitHub
- LaTeX

## Installation and Usage

Clone the repository:

```bash
git clone https://github.com/nizarghalem/free-fall-physics-simulator.git
cd free-fall-physics-simulator
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Launch the interactive application:

```bash
streamlit run app.py
```

Run the convergence analysis:

```bash
python convergence_test.py
```

## Limitations

- Gravitational acceleration is constant.
- The drag coefficient is constant.
- Motion is vertical only.
- Objects start from rest.
- Ground impact is approximated numerically.
- The results have not been compared with real measurements.

## Future Improvements

- Test the model against recorded falling objects
- Use higher-order integration methods
- Compare analytical and numerical solutions automatically
- Detect the impact more precisely with interpolation

## Author

Nizar Ghalem

I am a Moroccan high school student interested in applied mathematics, physics, computational modeling and engineering.

## License

This project is licensed under the MIT License.
