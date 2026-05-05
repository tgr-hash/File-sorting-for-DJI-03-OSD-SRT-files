import subprocess
import os

def run_program(path):
    if os.path.exists(path):
        print(f"\nLaunching {path}...\n")

        # If it's a .bat file, run through shell
        if path.endswith(".bat"):
            subprocess.run(path, shell=True)
        else:
            subprocess.run([path])
    else:
        print(f"\nERROR: {path} not found.\n")

def main():
    while True:
        print("\n=== DJI TOOL HUB ===")
        print("1 - Run Extracter (collect files)")
        print("2 - Run Sorter (organize files)")
        print("3 - Open VueOSD")
        print("0 - Exit")

        choice = input("\nEnter choice: ").strip()

        if choice == "1":
            subprocess.run(["py", "extracter.py"])   # or .exe if you switch later
        elif choice == "2":
            subprocess.run(["py", "sorter.py"])
        elif choice == "3":
            run_program(r".\Digital-FPV-OSD-Tool-main\VueOSD.bat")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")

    print("\nGoodbye!")

if __name__ == "__main__":
    main()