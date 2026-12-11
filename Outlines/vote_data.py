# vote_data.py - manipulates csv

import csv
import os # "In Python, import os loads the built-in os module"
# import pathlib as a backup is os somehow won't work

# Class: vote storage

# Constructor (takes file name, with default parameter like votes.csv) 
# store file name as a private attribute

# Has voted method (just the id, then return boolean)
# if the file doesn't exist yet, nobody's voted
# otherwise, read the rows, look for a matching ID
# compare IDs as strings, leading zeros stay

# Save vote method (Id, candidate, returns none)
# check if the file is new BEFORE you open
# open in append
# if new, write a header row. ID and Candidate
# write vote row too

# Count votes
# Return totals per candidate

# file errors should travel to logic.py to be shown on screen
# catch it in logic.py because that's the only file that can put something on screen