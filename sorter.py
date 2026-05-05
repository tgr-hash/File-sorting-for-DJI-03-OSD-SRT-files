import os
import shutil
import sys

FILE_TYPES = {
    ".osd": "osd",
    ".mp4": "mp4",
    ".srt": "srt"
}

def get_target_directory():
    # Drag-and-drop support
    if len(sys.argv) > 1:
        path = sys.argv[1]
        if os.path.isdir(path):
            return path

    # Ask user manually (fallback)
    print("Enter folder path (or press Enter to use current folder):")
    user_input = input("> ").strip()

    if user_input and os.path.isdir(user_input):
        return user_input

    return os.getcwd()

def sort_files(base_dir):
    print(f"\nSorting files in: {base_dir}\n")

    moved = 0

    for file in os.listdir(base_dir):
        file_path = os.path.join(base_dir, file)

        if not os.path.isfile(file_path):
            continue

        _, ext = os.path.splitext(file)
        ext = ext.lower()

        if ext in FILE_TYPES:
            folder_name = FILE_TYPES[ext]
            folder_path = os.path.join(base_dir, folder_name)

            os.makedirs(folder_path, exist_ok=True)

            destination = os.path.join(folder_path, file)

            print(f"Moving: {file} -> {folder_name}/")
            shutil.move(file_path, destination)
            moved += 1

    if moved == 0:
        print("No matching files found.")
    else:
        print(f"\nMoved {moved} files.")

if __name__ == "__main__":
    try:
        target_dir = get_target_directory()
        sort_files(target_dir)
    except Exception as e:
        print("\nERROR:", e)

    input("\nPress Enter to exit...")