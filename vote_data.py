""" Reads and writes votes into a CSV file, vote_data.py """

import csv
import os

class VoteStorage:
    """ Stores votes in a CSV file and checks for duplicate voter IDs."""
    
    def __init__(self, file_name: str = "votes.csv") -> None:
        """ Sets up storage with the CSV file named. 
        
        :param file_name: Path of the CSV file the votes are saved to. """
        
        self.__file_name = file_name
        
    def has_voted(self, voter_id: str) -> bool:
        
        """ Check whether a voter ID already appears in the vote file.

        :param voter_id: The ID to look for, kept as a string.
        :return: True if that ID has already voted. Otherwise, False. """
        if not os.path.exists(self.__file_name):
           return False # Nobody has voted.
        
        with open(self.__file_name, "r", newline="") as vote_file:
            reader = csv.reader(vote_file)
            next(reader, None) # Skip the header. None is in place so an empty file doesn't crash the program.
            for row in reader:
                # "row and" skips rows that are blank, using thw two strings will KEEP leading zeros.
                if row and row[0] == voter_id:
                    return True
                
        return False
    
def save_vote(self, voter_id: str, candidate: str) -> None:
    """ Add one vote to the end of the vote file.

    :param voter_id: The voter's ID, stored as string.
    :param candidate: The name of the candidate that was voted for. """
    
    is_new_file = not os.path.exists(self.__file_name)
    
    with open(self.__file_name, "a", newline="") as vote_file:
        writer = csv.writer(vote_file)
        if is_new_file:
            writer.writerow(["ID", "Candidate"])
        writer.writerow([voter_id, candidate])
        
def count_votes(self) -> dict[str,int]:
    """ Counts the votes each candidate has.

    :return: A dictionary of candidate name to # of votes. """
    totals = {"Jane": 0, "John": 0} # Same idea as the old vote dictionary.
    
    if not os.path.exists(self.__file_name):
        return totals
    
    with open(self.__file_name, "r", newline="") as vote_file:
        reader = csv.reader(vote_file)
        next(reader, None) # Skip header.
        for row in reader:
            # ONLY count complete rows with a known candidate.
            if len(row) >= 2 and row[1] in totals:
                totals[row[1]] += 1
                
    return totals

# Note: File errors are not caught here and are instead caught in logic.py.
# Logic is the only file that can implement a message on the screen.
           