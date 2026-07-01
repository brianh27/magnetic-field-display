import pandas as pd
import matplotlib.pyplot as plt


def main():
    df = pd.read_csv("sample_data.csv")
    x = df["x"].to_numpy()
    y = df["y"].to_numpy()
    field_strength = df["field_strength"].to_numpy()

    plt.figure(figsize=(7, 5))
    plt.scatter(x, y, c=field_strength, cmap="viridis", s=80)
    plt.colorbar(label="Magnetic field strength")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title("Magnetic field display")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
