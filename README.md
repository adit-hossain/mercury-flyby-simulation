# Mercury Flyby Simulation

I built a Python simulation of a spacecraft passing Mercury for UBC EOSC 211. I implemented the trajectory calculation and tested how the time step affected the estimated closest approach.

![Independent example showing the simulated trajectory and how the closest approach varies across time steps](flyby-demo.png)

## Run the portfolio example

Install the dependencies with `python -m pip install -r requirements.txt`. Open [the notebook](flyby-demo.ipynb) and Run All, or run [the Python script](simulate_flyby.py) with `python simulate_flyby.py`. The script recreates the chart and [comparison table](time-step-comparison.csv).

This independently written, AI-assisted post-course demonstration uses illustrative Mercury-like inputs and a velocity Verlet integrator. Its 18,000-second scenario produced a minimum sampled altitude of 1,593.936 km at a 5-second time step. The estimate was 18.347 km higher at 300 seconds. The finest run is the numerical reference for this comparison. Gravity comes from a stationary central mass, and the simulated minimum can fall between samples.

The original EOSC 211 work used a different fixed-step method and scenario. The submitted code, course instructions, and original lab outputs are kept outside this repository. I credit UBC EOSC 211 for the original lab context.

[Original portfolio case study and explorer](https://kaziadithossain.com/projects/spacecraft-flybys) · [UBC EOSC 211](https://www.eoas.ubc.ca/node/261)
