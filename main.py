""" Runs the voting app. """

import sys
from PyQt6.QtWidgets import QApplication
from logic import VotingWindow

def main() -> None:
    """ Creates the application, showing the voting window, and starting the event loop. """
    application = QApplication(sys.argv)
    window = VotingWindow()
    window.show()
    application.exec() # The event loop. Replaces "while True" loop previously.
    
if __name__ == "__main__":
    main()