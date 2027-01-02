from flask import Flask, render_template, request
import yfinance as yf
import numpy as np
from scipy.optimize import minimize
import plotly.express as px
import plotly.io as pio

app = Flask(__name__)


def portfolio_variance(weights, covariance_matrix):
    return np.dot(weights.T, np.dot(covariance_matrix, weights))


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        asset_tickers = request.form.getlist("asset_ticker[]")
        asset_count = len(asset_tickers)

        if asset_count < 2:
            return render_template(
                "index.html",
                error_msg="Enter at least 2 assets to optimize a portfolio."
            )

        price_data = yf.download(asset_tickers, period="max")["Close"]
        price_data = price_data.tail(20)

        if price_data.empty or (
            len(asset_tickers) > 1
            and price_data.dropna(axis=1).shape[1] < len(asset_tickers)
        ):
            return render_template(
                "index.html",
                error_msg=(
                    "One or more ticker symbols are invalid. "
                    "Check the symbols (e.g. AAPL, MSFT)."
                )
            )

        # Calculate daily returns.
        daily_returns = price_data.pct_change().dropna()

        # Estimate annualized average returns (252 trading days per year).
        annual_returns = daily_returns.mean() * 252

        # Calculate the annualized covariance matrix.
        annual_covariance_matrix = daily_returns.cov() * 252

        asset_count = len(asset_tickers)
        initial_weights = [1.0 / asset_count] * asset_count
        bounds = [(0, 1) for _ in range(asset_count)]
        constraints = ({"type": "eq", "fun": lambda weights: np.sum(weights) - 1})

        # Run the optimizer.
        optimization_result = minimize(
            portfolio_variance,
            initial_weights,
            args=(annual_covariance_matrix,),
            method="SLSQP",
            bounds=bounds,
            constraints=constraints
        )

        optimal_weights = optimization_result.x

        visual_results = {}
        for ticker, weight in zip(asset_tickers, optimal_weights):
            visual_results[ticker] = round(weight * 100, 2)

        figure = px.pie(
            names=list(visual_results.keys()),
            values=list(visual_results.values()),
            hole=0.4  # Creates a donut chart.
        )

        # Convert the chart into HTML/JavaScript for the browser.
        graph_html = pio.to_html(
            figure,
            full_html=False,
            include_plotlyjs="cdn",
            config={
                "displayModeBar": True,
                "displaylogo": False,
                # Keep the camera button and remove the other mode-bar controls.
                "modeBarButtonsToRemove": [
                    "zoom2d", "pan2d", "select2d", "lasso2d",
                    "zoomIn2d", "zoomOut2d", "autoScale2d", "resetScale2d"
                ]
            }
        )

        return render_template(
            "index.html",
            results=visual_results,
            graph_html=graph_html
        )

    return render_template("index.html", results=None, graph_html=None)


if __name__ == "__main__":
    app.run(debug=True)
