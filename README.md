# AlphaEngine

A Flask web application for experimenting with portfolio allocation using concepts from Modern Portfolio Theory. It retrieves historical market data, estimates portfolio risk and uses numerical optimization to search for asset weights that minimize portfolio variance.

## Demo

[▶ Watch the AlphaEngine screen recording](https://github.com/EventHorizon-dev/AlphaEngine/blob/main/Enregistrement%20de%20l'%C3%A9cran%202026-11-28%20120357.mp4)

The recording is stored in this repository and is linked here near the top so visitors can find it immediately.

## Features

- Historical market data retrieval with `yfinance`.
- Portfolio variance calculations using NumPy and Pandas.
- Constrained optimization with SciPy's SLSQP solver.
- Flask backend and browser-based interface.
- Interactive allocation chart rendered with Plotly.

## Technology stack

| Area | Tools |
| --- | --- |
| Backend | Python, Flask |
| Data processing | NumPy, Pandas |
| Optimization | SciPy |
| Market data | yfinance |
| Visualization | Plotly |
| Frontend | HTML, CSS, JavaScript |

## Requirements

- Python 3.10+
- Dependencies listed in `requirements.txt`

## Installation

Clone the repository and enter the project directory:

```bash
git clone https://github.com/EventHorizon-dev/AlphaEngine.git
cd AlphaEngine
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run locally

Start the Flask application:

```bash
python moteur.py
```

Then open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

## Method

The application uses historical price data to estimate returns and covariance. The optimizer then searches for asset weights that minimize estimated portfolio variance, subject to the constraints implemented in the project.

The output is an educational illustration of a quantitative method. It is not investment advice, and historical data or an optimized allocation does not guarantee future performance.

## Project structure

```text
AlphaEngine/
├── Enregistrement de l'écran 2026-11-28 120357.mp4
├── moteur.py
├── requirements.txt
└── templates/
    └── index.html
```

---
