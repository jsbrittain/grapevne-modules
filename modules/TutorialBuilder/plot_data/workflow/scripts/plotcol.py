import argparse

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


def PlotColumn(source: str, col_x: str, col_y: str, dest: str) -> None:
    df = pd.read_csv(source)
    df.index = df[col_x]
    series = df[col_y]

    fig, ax = plt.subplots()
    ax.plot(series)
    if len(series) > 12:
        ax.xaxis.set_major_locator(plt.MaxNLocator(12))
    ax.set(xlabel=col_x, ylabel=col_y)
    plt.xticks(rotation=45)
    fig.savefig(dest, bbox_inches="tight")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=str, default="")
    parser.add_argument("--col_x", type=str, default="")
    parser.add_argument("--col_y", type=str, default="")
    parser.add_argument("--dest", type=str, default="")
    args = parser.parse_args()
    PlotColumn(args.source, args.col_x, args.col_y, args.dest)
