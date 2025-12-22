from PyQt6 import QtCore, QtWidgets
import sys
import docstrings

##I Used chatgpt to modify this code in order to make it work
##I also had help from a friend of mine, Ethan Funke, a graduate of UNO.

class Ui_Dialog(object):

    def __init__(self) -> None:
        """
        Creates 3 class varriables that will be used throughout the entire code
        param: Self so that it works
        Returns: None
        """
        self.votes = []
        self.names = []
        self.tally = 0
        

        

    def setupUi(self, dialog: QtWidgets.QWidget) -> None:
        """
        
        creates a gui
        param: Self, so that the innit method works
        Param: dialog, so the Class works
        Returns: None
        
        """
        ##dialog.setWindowTitle("Voting App")
        dialog.resize(400, 300)

        self.totalLabel = QtWidgets.QLabel("Total:", dialog)
        self.totalLabel.setGeometry(40, 10, 55, 16)

        self.totalEntry = QtWidgets.QLineEdit(dialog)
        self.totalEntry.setGeometry(80, 10, 113, 22)

        self.nameLabel = QtWidgets.QLabel("Voter Name:", dialog)
        self.nameLabel.setGeometry(40, 40, 121, 16)

        self.nameEntry = QtWidgets.QLineEdit(dialog)
        self.nameEntry.setGeometry(120, 40, 113, 22)

        self.voteLabel = QtWidgets.QLabel("Vote:", dialog)
        self.voteLabel.setGeometry(40, 80, 55, 16)

        self.voteEntry = QtWidgets.QLineEdit(dialog)
        self.voteEntry.setGeometry(70, 80, 113, 22)

        self.instructions = QtWidgets.QTextEdit(dialog)
        self.instructions.setGeometry(250, 40, 141, 141)
        self.instructions.setReadOnly(True)
        self.instructions.setText(
            "Choices:\n"
            "1. Isabella\n"
            "2. Genji\n"
            "3. Hannah\n\n"
            "Enter the number of your vote."
        )

        self.resultScreen = QtWidgets.QTextEdit(dialog)
        self.resultScreen.setGeometry(30, 126, 211, 101)
        self.resultScreen.setReadOnly(True)

        self.submitButton = QtWidgets.QPushButton("Submit", dialog)
        self.submitButton.setGeometry(50, 240, 93, 28)
        self.submitButton.clicked.connect(self.tallyMarker)

        self.saveButton = QtWidgets.QPushButton("Save Vote", dialog)
        self.saveButton.setGeometry(160, 240, 93, 28)
        self.saveButton.clicked.connect(self.voteBuilder)
        return None




    def tallyMarker(self) -> None:
        """
        
        keeps a tally of how many times the button must be pressed
        param: Self, so that the innit method works
        Returns: None
        
        """
        try:
            self.tally = int(self.totalEntry.text())
            self.resultScreen.setText(f"Votes remaining: {self.tally}")
        except ValueError:
            self.resultScreen.setText("Enter a valid total number.")
        return None

    def voteBuilder(self) -> None:

        
        """
        
        The primary function used by the project, it's main job is to get the input values of vote and name and input them into two lists before tallying up the votes and confirming who won
        param: Self, so that the innit method works
        Returns: None
        
        """
        if self.tally <= 0:
            self.showResults()
            return

        name = self.nameEntry.text().strip()
        vote = self.voteEntry.text().strip()

        if vote not in {"1", "2", "3"}:
            self.resultScreen.setText("Vote must be 1, 2, or 3.")
            return 

        self.names.append(name)
        self.votes.append(vote)
        self.tally -= 1

        self.nameEntry.clear()
        self.voteEntry.clear()
        self.resultScreen.setText(f"Votes remaining: {self.tally}")

        if self.tally == 0:
            self.showResults()

    def voteCounter(self) -> tuple[int, int, int]:
        """
        
        counts the votes
        param: Self, so that the innit method works
        Returns: Tuple[int, int, int](Isabella count, Genji Count, Hannah Count)
        
        """
        I = self.votes.count("1")
        G = self.votes.count("2")
        H = self.votes.count("3")
        return I, G, H

    def showResults(self) -> None:
        """
        
        outputs the results to the results screen 
        param: Self, so that the innit method works
        Returns: None
        
        """
        i, g, h = self.voteCounter()
        self.resultScreen.setText(
            f"Isabella: {i}\nGenji: {g}\nHannah: {h}\n"
        )

        if h > g and h > i:
            self.resultScreen.append("Hannah wins")
        elif g > h and g > i:
            self.resultScreen.append("Genji wins")
        elif i > h and i > g:
            self.resultScreen.append("Isabella wins")
        else:
            self.resultScreen.append("It's a tie!")

        return None













