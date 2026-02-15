import os

OUTPUT_DIR = "output"

def get_output_path(filename):
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    return os.path.join(OUTPUT_DIR, f"{filename}.png")
