"""Opérations comme VRAIES machines de Turing. À COMPLÉTER : tables ADD, SUB.
-> Jour 4 (E4.3)."""
from formlang.turing import TuringMachine

ADD = TuringMachine(
    transitions={
        ("q0", "1"): ("q0", "1", "R"),
        ("q0", "+"): ("q1", "1", "R"), 
        
        ("q1", "1"): ("q1", "1", "R"),
        ("q1", "_"): ("q2", "_", "L"),  
        
        ("q2", "1"): ("qf", "_", "S"),
    },
    start="q0", accept={"qf"},
)

SUB = TuringMachine(
    transitions={
        ("q0", "1"): ("q0", "1", "R"),
        ("q0", "X"): ("q0", "X", "R"),
        ("q0", "-"): ("q1", "-", "R"),
        
        ("q1", "X"): ("q1", "X", "R"),
        ("q1", "1"): ("q2", "X", "L"),
        ("q1", "_"): ("q4", "_", "L"),
        
        ("q2", "X"): ("q2", "X", "L"),
        ("q2", "-"): ("q3", "-", "L"),
        
        ("q3", "X"): ("q3", "X", "L"),
        ("q3", "1"): ("q0", "X", "R"),
        
        ("q4", "X"): ("q4", "_", "L"),
        ("q4", "-"): ("q4", "_", "L"),
        ("q4", "1"): ("q4", "1", "L"),
        ("q4", "_"): ("qf", "_", "R"),  
    },
    start="q0", accept={"qf"},
)

MUL = TuringMachine(
    transitions={

        ("q0", "1"): ("q0", "1", "R"),
        ("q0", "*"): ("q1", "*", "R"),
        

        ("q1", "Y"): ("q1", "Y", "R"),      
        ("q1", "1"): ("q2_init", "Y", "L"), 
        ("q1", "_"): ("q_clean", "_", "L"), 
        
       
        ("q2_init", "Y"): ("q2_init", "Y", "L"),
        ("q2_init", "*"): ("q3", "*", "L"),
        

        ("q3", "X"): ("q3", "X", "L"),     
        ("q3", "1"): ("q4", "X", "R"),     
        ("q3", "_"): ("q5", "_", "R"),      
        

        ("q4", "X"): ("q4", "X", "R"),
        ("q4", "1"): ("q4", "1", "R"),
        ("q4", "*"): ("q4", "*", "R"),
        ("q4", "Y"): ("q4", "Y", "R"),
        ("q4", "_"): ("q4_res", "_", "R"),  
        

        ("q4_res", "1"): ("q4_res", "1", "R"),
        ("q4_res", "_"): ("q2_res", "1", "L"), 
        

        ("q2_res", "1"): ("q2_res", "1", "L"),
        ("q2_res", "_"): ("q2_back", "_", "L"), 
        

        ("q2_back", "1"): ("q2_back", "1", "L"),
        ("q2_back", "Y"): ("q2_back", "Y", "L"),
        ("q2_back", "*"): ("q3", "*", "L"),    
        

        ("q5", "X"): ("q5", "1", "R"),
        ("q5", "*"): ("q1", "*", "R"),       
        
    
        ("q_clean", "Y"): ("q_clean", "_", "L"),
        ("q_clean", "1"): ("q_clean", "_", "L"),
        ("q_clean", "*"): ("q_clean", "_", "L"),
        ("q_clean", "_"): ("qf", "_", "R"),   
    },
    start="q0",
    accept={"qf"},
)