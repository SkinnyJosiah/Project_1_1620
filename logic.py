""" Connects the voting GUI to the vote data. No direct file editing or reading. """

from PyQt6.QtWidgets import QMainWindow

from gui import Ui_MainWindow
from vote_data import VoteStorage

IDLength = 5 # Made so that each ID MUST be 5 digits.

class VotingWindow(QMainWindow, Ui_MainWindow):
    """ Voting window. Reads the inputs, validates, and records them. """
    def __init__(self) -> None:
        """ Builds the window itself, vote storage, and then basically wires that to the submit button. """
        super().__init__() # "This allows a child class to invoke the constructor of its parent class."
        self.setupUi(self) # Builds widgets from gui.py
        self.__vote_storage = VoteStorage()
        self.submitButton.clicked.connect(self.submit_vote) # Similar to LuaU in a way
        
    def submit_vote(self) -> None:
        """ Validate and record votes. Run per submit. """
       voter_id = self.idInput.text().strip()
        
        if not self.__validate_id(voter_id):
            self.__show_message(f"ID must be exactly {IDLength} digits",  "red")
            return

        selected_button = self.candidateGroup.checkedButton() # None, if nothing is checked
        
        if selected_button is None:
            self.__show_message("Please select a candidate", "red")
            return
        candidate = selected_button.text() # Jane or John
        
        try:
            if self.__vote_storage.has_voted(voter_id):
                self.__show_message("Already voted.", "red")
                return
            self.__vote_storage.save_vote(voter_id, candidate)
        except OSError:
            # TODO: Red message: the vote file couldn't be read or saved
            #       (PermissionError is a kind of OSError, so this catches it too)
            #       then return

        # TODO: Success: green message, then clear the form
        
        def __validate_id(self, voter_id: str) -> bool:
            """ Checking that an ID follows the IDLength digits rule.
            :param voter_id: The ID typed by the voter, stripped.
            :return: True if the ID is valid, otherwise it is False. """
            # TODO: Digits only (isdigit) AND exactly ID_LENGTH long (len)
            #       This also rules out an empty ID
            return False # Placeholder
        
        def __show_message(self, text: str, color: str) -> None:
            """ Show the colored message under Submit.

            :param text: The message to show.
            :param color: Any CSS color name. This could be red, green, etc. """
            # TODO: Set the message label's text (self.messageLabel.setText)
            # TODO: Set its color with a style sheet
            #       hint: setStyleSheet takes CSS text like "color: red;"
            pass
        
        def __clear_form(self) -> None:
            """ Empty the ID box and uncheck the buttons. """
            # TODO: Empty the ID box and put the cursor back in it (setFocus)

            # Radio buttons in an exclusive group can't be unchecked (Qt silently ignores
            # setChecked(False)), so the last voter's choice would stay selected.
            # The fix: turn the group's exclusivity off, uncheck both, turn it back on.
            # TODO: self.candidateGroup.setExclusive(False)
            # TODO: uncheck janeRadio and johnRadio (setChecked)
            # TODO: self.candidateGroup.setExclusive(True)
            pass
