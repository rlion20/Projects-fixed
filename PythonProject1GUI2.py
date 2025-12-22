from PyQt6 import QtCore, QtWidgets
import sys
import docstrings

"""I Used chatgpt to modify this code in order to make it work"""
"""I also had help from a friend of mine, Ethan Funke, a graduate of UNO."""

class Ui_Dialog(object):

    def __init__(self):
        self.votes = []
        self.names = []
        self.tally = 0
"""gui code"""
    def setupUi(self, dialog):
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
        return none
"""Code for program functionality"""
    def tallyMarker(self):
        try:
            self.tally = int(self.totalEntry.text())
            self.resultScreen.setText(f"Votes remaining: {self.tally}")
        except ValueError:
            self.resultScreen.setText("Enter a valid total number.")
        return none

    def voteBuilder(self):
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

    def voteCounter(self):
        I = self.votes.count("1")
        G = self.votes.count("2")
        H = self.votes.count("3")
        return I, G, H
"""Results screen"""
    def showResults(self):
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

        return none







