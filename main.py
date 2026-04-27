from src.parser import parse_file
from src.simulator import Simulator
from src.visualizer import plot_path


def print_toolpath(path):
    print("\n--- Toolpath Execution ---")
    for i, (start, end, command) in enumerate(path):
        print(f"Step {i+1}: {command} | {start} → {end}")


def main():
    try:
        # 📂 Load G-code file
        file_path = "sample/sample.gcode"
        commands = parse_file(file_path)

        if not commands:
            print("No valid G-code commands found.")
            return

        # ⚙️ Run simulation
        simulator = Simulator()
        path = simulator.run(commands)

        if not path:
            print("No movement detected.")
            return

        # 🖨️ Print output
        print_toolpath(path)

        # 📊 Visualize path
        plot_path(path)

    except FileNotFoundError:
        print("Error: G-code file not found. Check the file path.")

    except Exception as e:
        print(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()