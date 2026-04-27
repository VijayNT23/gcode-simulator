import matplotlib.pyplot as plt

def plot_path(path):
    for start, end, command in path:
        x = [start["X"], end["X"]]
        y = [start["Y"], end["Y"]]

        if command == "G0":
            # Rapid move → dashed line
            plt.plot(x, y, linestyle="dashed", label="G0 (Rapid Move)")
        else:
            # Cutting move → solid line
            plt.plot(x, y, linestyle="solid", label="G1 (Linear Move)")

    # Remove duplicate labels in legend
    handles, labels = plt.gca().get_legend_handles_labels()
    unique = dict(zip(labels, handles))
    plt.legend(unique.values(), unique.keys())

    plt.title("G-Code Toolpath Simulation")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")

    # 🚀 IMPORTANT: Fix shape distortion
    plt.axis("equal")

    plt.grid()

    # Save output
    plt.savefig("output.png")

    plt.show()