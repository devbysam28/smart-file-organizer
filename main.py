import sys
import os

# Ensure the project root is in the system path for seamless module imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from ui.app import SmartOrganizerApp

def main():
    """Application entry point."""
    app = SmartOrganizerApp()
    app.mainloop()

if __name__ == "__main__":
    main()