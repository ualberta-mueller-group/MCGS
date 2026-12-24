'''
MCGS utility.
Plots the runtime of test cases in a csv file
against a best-fit growth model "FIT_MODEL".
Uses the "Case" and "Time (ms)" fields written by MCGS
with the --run-tests option.
'''

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import sys

# Options: "ax^2+c", "ax^2+bx+c", "ax^2", "ax^2_logx", "a(x_logx)^2", or None
FIT_MODEL = "a(x_logx)^2"


def _fit_proportional(x, y, basis_fn, x_min=None):
    """Fit y = a * basis_fn(x) via least squares through the origin."""
    f = basis_fn(x)
    a = np.sum(f * y) / np.sum(f**2)
    start = x_min if x_min is not None else x.min()
    x_fit = np.linspace(start, x.max(), 200)
    return x_fit, a * basis_fn(x_fit), a


def fit_curve(model, x, y):
    """Return (x_fit, y_fit, label) for the selected model."""
    x_fit = np.linspace(x.min(), x.max(), 200)

    if model == "ax^2+c":
        a, c = np.polyfit(x**2, y, 1)
        return x_fit, a * x_fit**2 + c, f"Fit: {a:.2e}x² + {c:.2e}"

    if model == "ax^2+bx+c":
        coeffs = np.polyfit(x, y, 2)
        return (
            x_fit,
            np.polyval(coeffs, x_fit),
            f"Fit: {coeffs[0]:.2e}x² + {coeffs[1]:.2e}x + {coeffs[2]:.2e}",
        )

    if model == "ax^2":
        x_fit, y_fit, a = _fit_proportional(x, y, lambda t: t**2)
        return x_fit, y_fit, f"Fit: {a:.2e}x²"

    if model == "ax^2_logx":
        mask = x > 0
        x_m, y_m = x[mask], y[mask]
        x_fit, y_fit, a = _fit_proportional(
            x_m, y_m, lambda t: t**2 * np.log(t), x_min=max(x_m.min(), 1.01)
        )
        return x_fit, y_fit, f"Fit: {a:.2e}x² log(x)"

    if model == "a(x_logx)^2":
        # Shift x so the first point is 1; start x_fit > 1 to avoid log(1) = 0
        x_shifted = x - x.iloc[0] + 1 if hasattr(x, "iloc") else x - x[0] + 1
        x_fit, y_fit, a = _fit_proportional(
            x_shifted, y, lambda t: (t * np.log(t)) ** 2, x_min=1.01
        )
        return x_fit, y_fit, f"Fit: {a:.2e}(x log(x))²"

    raise ValueError(f"Unknown FIT_MODEL: {model!r}")


def plot_log_column(csv_path, y_col, x_col=None, fit_model=FIT_MODEL):
    df = pd.read_csv(csv_path)
    df = df[df[y_col] > 0]  # Filter out non-positive values since log(<=0) is undefined

    x = df[x_col] if x_col else pd.Series(df.index, index=df.index)
    y = df[y_col]

    plt.figure(figsize=(8, 5))
    plt.plot(x, y, marker="o", linestyle="-", label="Data")

    if fit_model:
        x_fit, y_fit, label = fit_curve(fit_model, x, y)
        plt.plot(x_fit, y_fit, "r--", label=label)

    plt.yscale("log")
    plt.xlabel(x_col if x_col else "Index")
    plt.ylabel(f"{y_col} (log scale)")
    plt.title(f"Log Plot of {y_col}")
    plt.grid(True, which="both", linestyle="--", alpha=0.6)
    plt.legend()
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(f"Usage: python {sys.argv[0]} <filename>[.csv]")
        sys.exit(1)

    arg = sys.argv[1]
    csv_path = arg if arg.endswith(".csv") else f"{arg}.csv"
    plot_log_column(csv_path, y_col="Time (ms)", x_col="Case")