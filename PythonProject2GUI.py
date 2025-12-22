import tkinter as tk
from tkinter import messagebox
import docstrings
##Had help with Chatgpt for the code
class GUI:
    tally = 0
    names = []
    scores = []

   
    def __init__(self, window: tk.Tk) -> None:
        """ 
        Designed to created a GUI 
        param: self so that it can work with the class
        param: window, so that the gui functions
        Returns: None
        """
        self.window = window
        
        self.total_label = tk.Label(self.window, text="Total Number of Scores: ")
        self.total_label.grid(row=0, column=0, padx=10, pady=10, sticky="w")
        self.total_entry = tk.Entry(self.window)
        self.total_entry.grid(row=0, column=1, padx=10, pady=10)
        self.name_label = tk.Label(self.window, text="Name")
        self.name_label.grid(row=1, column=0, padx=10, pady=10, sticky="w")
        self.name_entry = tk.Entry(self.window)
        self.name_entry.grid(row=1, column=1, padx=10, pady=10)
        self.score_label = tk.Label(self.window, text="Score")
        self.score_label.grid(row=2, column=0, padx=10, pady=10, sticky="w")
        self.instructions_label = tk.Label(self.window, text = "press the submit button first")
        self.instructions_label.grid(row=3, column = 0, padx=10, pady=10)
        self.score_entry = tk.Entry(self.window)
        self.score_entry.grid(row=2, column=1, padx=10, pady=10)
        self.textbox = tk.Listbox(self.window, height = 12, width = 40)
        self.textbox.grid(row=4, column = 0, padx = 10, pady = 10)
        
      
        
        self.save_button = tk.Button(self.window, text="SAVE", command= self.save_data)
        self.save_button.grid(row=5, column=1, pady=10)
        self.submit_button = tk.Button(self.window, text="Submit", command= self.submit_data)
        self.submit_button.grid(row=4, column=1, pady=10)
        

    
        return None

    
    def submit_data(self) -> None:
        """ 
        Designed to lock in the number of times a grade must be gotten
        param: self so that it can work with the class
        Returns: None
        """
        total = int(self.total_entry.get().strip())
        print(total)
        
        
        self.tally = total
        print(self.tally)
        return None
    
    
    def totalNum(self) -> float:
        """ 
        
        Designed to count the total number of scores and to turn it into a float
        param: self so that it can work with the class
        Returns: float (Total number of scores)
        
        """
        tot = 0
        i = 0
        lengthScores = len(self.scores)
        while i != lengthScores:
            tot += float(self.scores[i])
            i += 1
        return tot 
    
   
        
    def gradeCalculator(self) -> list[str]:
        """ 
        
        appends the grade list with the letter grade of each of the scores inputed
        param: self so that it can work with the class
        Returns: list[str](Grade values for each score)
        
        """     
        grades = []
        i = 0
        lengthScores = len(self.scores)
        maximumScore = max(self.scores)
        while i != lengthScores:
            if self.scores[i] < (maximumScore - 40):
                grades.append("F")
            elif self.scores[i] >= (maximumScore - 40) and self.scores[i] < (maximumScore - 30):
                grades.append("D")
            elif self.scores[i] >= (maximumScore - 30) and self.scores[i] < (maximumScore - 20):
                grades.append("C")
            elif self.scores[i] >= (maximumScore - 20) and self.scores[i] < (maximumScore - 10):
                grades.append("B")
            else:
                grades.append("A")
            i += 1
        return grades
            
   
    def save_data(self) -> None:
        """ 
        
        primary function, computes the inputs of both scores and names, and then shows the results of the calculation 
        param: self so that it can work with the class
        Returns: None
        
        """

        
        name = self.name_entry.get().strip()
        print(name)
        score = self.score_entry.get().strip()
        print(score)
        
        if self.tally > 0:
            print(self.tally)
            self.names.append(name)
            self.scores.append(float(score))
            self.name_entry.delete(0, tk.END)
            self.score_entry.delete(0, tk.END)
            self.tally -= 1
            
        else:
            maxScore = max(self.scores)
            grades = self.gradeCalculator()
            print(grades[0])
            
            print(self.tally)
            scoreTotal = len(self.scores)
            i = 0
            while i < scoreTotal:
                self.textbox.insert(i, F"student {self.names[i]} score is {self.scores[i]} and grade is {grades[i]}")
        
                i += 1
            total = self.totalNum()
            scoreAverage = total/scoreTotal
            gradeAverage = " "
            if scoreAverage < (maxScore - 40):
                gradeAverage = "F"
            elif scoreAverage >= (maxScore - 40) and scoreAverage < (maxScore - 30):
                gradeAverage = "D"
            elif scoreAverage >= (maxScore - 30) and scoreAverage < (maxScore - 20):
                gradeAverage = "C"
            elif scoreAverage >= (maxScore - 20) and scoreAverage < (maxScore - 10):
                gradeAverage = "B"
            else:
                gradeAverage = "A"
            self.textbox.insert(scoreTotal, f"The Average score was {scoreAverage} a grade of {gradeAverage} ")
                
            
           
        
        
        
        
        
        
        
      
        
            

        
        if name == "":
            name = "Anonymous"

        
        try:
            if score == "":
                raise ValueError("No score entered")
            score_int = int(score)
            if score_int < 0:
                raise ValueError("Negative score")
            score_int *= 10  

        except ValueError:
            self.textbox.insert(0, text="Enter correct score value")
        return None
            

        
        

        
        
       
        

        
        
        


##How to add a loop to make sure the data is valid here?








