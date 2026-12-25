
# Free Fall Physics Simulator

A Python-based physics simulator exploring free-fall motion through classical mechanics, mathematical modeling, and scientific visualization.

Developed by Nizar Ghalem — Pizza Nizar Engineering.

## Overview

This project investigates the motion of an object released from rest under the influence of gravity. It combines fundamental physics equations with Python programming to simulate and visualize the evolution of height and speed over time.

## Features

- User-defined initial height
- Automatic simulation termination near ground level
- Height and speed calculations
- Time step of 0.01 seconds
- Scientific visualization using Matplotlib
- Basic input validation

## Mathematical Model

The simulation uses the following kinematic equations:

$$h(t) = h_0 - \frac{1}{2}gt^2$$

$$v(t) = gt$$

Where:

- h(t): height at time t (m)
- h₀: initial height (m)
- g: gravitational acceleration (9.81 m/s²)
- t: elapsed time (s)
- v(t): speed (m/s)

The theoretical time required to reach the ground is:

$$t_f = \sqrt{\frac{2h_0}{g}}$$

## Installation

Clone the repository:

```bash
git clone https://github.com/nizarghalem/free-fall-physics-simulator.git
cd free-fall-physics-simulator
```

Install the required dependency:

```bash
pip install -r requirements.txt
```

Run the simulation:

```bash
python simulator.py
```

## Example

For an initial height of 5 meters, the theoretical fall duration is approximately 1.01 seconds.

The program generates two graphs:

- Height versus time
- Speed versus time

## Assumptions and Limitations

- Air resistance is neglected.
- Gravitational acceleration is constant.
- Initial speed is zero.
- Motion is restricted to one vertical dimension.
- The exact ground-contact point is not included.
- Non-numeric and non-finite inputs are not yet handled.

## Learning Objectives

This project was developed as an independent learning exercise to connect high school physics and mathematics with computational modeling.

Skills developed include:

- Python programming
- Conditional statements and loops
- Data storage and manipulation
- Mathematical modeling
- Scientific data visualization
- GitHub project documentation

## Future Improvements

- Experimental validation using a falling ball
- Comparison between theoretical and experimental results
- Exact ground-contact calculation
- Improved input validation
- Interactive graphical interface

## License

This project is released under the MIT License.

## Author

Nizar Ghalem

Pizza Nizar Engineering ♡
