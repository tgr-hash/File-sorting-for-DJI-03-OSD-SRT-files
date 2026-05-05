import os
import shutil

def get_file_number():
    while True:
        num = input("Enter 4-digit file number (e.g. 0002): ").strip()

        if num.isdigit() and len(num) == 4:
            return num
        else:
            print("Invalid input. Please enter exactly 4 digits.")

def find_and_copy(folder, number, dest_folder):
    if not os.path.exists(folder):
        print(f"Folder '{folder}' not found.")
        return

    found = False

    for file in os.listdir(folder):
        if number in file:
            src = os.path.join(folder, file)
            dst = os.path.join(dest_folder, file)

            shutil.copy2(src, dst)
            print(f"Copied: {file}")
            found = True

    if not found:
        print(f"No matching file in {folder}/")

def main():
    base_dir = os.getcwd()
    number = get_file_number()

    output_folder = os.path.join(base_dir, f"{number} collected")
    os.makedirs(output_folder, exist_ok=True)

    print(f"\nCollecting files for: {number}\n")

    # Folders to search
    folders = ["mp4", "osd", "srt"]

    for folder in folders:
        folder_path = os.path.join(base_dir, folder)
        find_and_copy(folder_path, number, output_folder)

    print("\nDone!")
    input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()