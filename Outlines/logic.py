#logic.py, this connects GUI to data

import QMainWindow from PyQt6.QtWidgets
# import ui class from gui
# import data class from voting data

#window class inherits from QMainWindow and the generated Ui class

    # Constructing

        #	call parent constructor
        #	call setup method that builds designer widgets
        #	create data object and store as private attribute
        #	connect submit button to the method

    # Submit vote (runs per click replaces the old menus too)

        # Read ID text strip extra spaces
        # Validate the ID, if it's bad implement a red message saying stop, essentially
        # Find which radio button is checked, if neither stop
        # inside, try: ask the data whether this ID voted or not. If yes, red "already voted" message, stop
        # otherwise save ID and candidate

        # in exept, show a red message if the file can't be edited or read in order to catch odd errors (usually this can be like a permission error)
        # Green message and clear the form on success

    # Private method validating ID (string and returns boolean)

        # Not empty, digits only. Make it 5 digits long because 5 is cool
        
    # Private method show message (takes text and color)
    
        # Set label text, set color with style sheet
        
    # Private method clear form
    
        # Empty the ID box. Uncheck both radio buttons.
        # Auto exclusive buttons resist unchecking.
        # QButtonGroup is a non-visual container in Qt (available in C++, PyQt, and PySide) that groups button widgets together to manage their states and emit group-level signals
        # setExclusive: controls whether only one option, button, or connection can be active at a time
        # Qt (QActionGroup / QButtonGroup): Sets whether checkable actions or buttons in a group behave exclusively (only one checked at a time)
        
        # basically what all of that means: When clear form is hit there will be a bug: in Qt radio buttons that share a parent are automatically exclusive by default. Checking one unchecks the other. Qt won't let you uncheck the selected one. If you call setChecked(False) on the checked radio button, Qt ignores it silently. After a successful vote, the form would clear the ID box, and the previous voters candidate would stay selected. The next person could hut submit without picking anyone and get the previous choice.
        # so the fix is to put them both in a QButtonGroup. 