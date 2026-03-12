

# ATM Simulator PythonDescription
This project is a Python-based ATM simulator that allows users to manage a bank account through a console interface. It features balance tracking, fund validation, and a session limit based on a pre-defined number of operations.

## How it works

   1. Initialization: The script sets a starting balance of 1000 and asks the user to input the maximum number of operations for the session.
   2. Main Menu: A loop displays a menu with four options: check balance, withdraw money, deposit money, or exit.
   3. Transaction Processing:
* Withdrawals: The system checks if the amount is positive and if there are sufficient funds available.
* Deposits: The system ensures the amount is greater than zero before updating the balance.
   4. Session Termination: The program ends automatically when the operation limit is reached or if the user selects the exit option.

## Status

Completed: The code is functional, handles basic logical errors (like negative amounts or over-drafting), and provides real-time balance updates.




