"""
Para Po! Jeepney Route Finder entry point. Runs the program only;
the actual code lives under src/.
"""

from src.lib.constants import DATA_DIR
from src.features.menu import show_main_menu, show_setup_header

REQUIRED_DATA_FILES = ["routes.csv", "members.csv", "stops.csv"]

def main():

    missing_files = [name for name in REQUIRED_DATA_FILES if not (DATA_DIR / name).exists()]
    if missing_files:
        for name in missing_files:
            print(f"Missing required file: data/{name}")
        return

    # Once loaded, display setup menu header
    show_setup_header()

    
    # Displaying the main menu interface
    show_main_menu()



if __name__ == "__main__":
    main()    
