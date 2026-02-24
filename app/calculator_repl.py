from decimal import Decimal
import logging

from app.calculator import Calculator
from app.exceptions import OperationError, ValidationError
from app.history import AutoSaveObserver, LoggingObserver
from app.operations import OperationFactory



def calculator_repl():

    try:
        calc = Calculator()
        calc.add_observer(LoggingObserver())
        calc.add_observer(AutoSaveObserver(calc))

        print("Welcome to the Calculator. Type 'help' for commands.")
        while True:
            try:
                command =input("\nEnter command: ").lower().strip()
                if (command == "help"):
                    print("\nAvailable commands:")
                    print("add, subtract, multiply, divide, power, root - Perform calculations")
                    print("history - View calculation history")
                    print("exit - Exit the calculator")
                    print("clear - Clear the screen")
                    print("save - Save calculation history to a file")
                    print("load - Load calculation history from a file")
                    print("undo - Undo the last calculation")
                    print("redo - Redo the last undone calculation")

                valid_commands = {
                                "help", "exit", "clear", "history",
                                "save", "load", "undo", "redo",
                                "add", "subtract", "multiply", "divide", "power", "root"
                                }
                if command not in valid_commands:
                    print(f"Unknown command: {command}. Type 'help' for available commands.")
                    continue
                
                if(command == "exit"):
                    try:
                        calc.save_history()
                        print("History saved successfully.")
                    except Exception as e:
                        print(f"Warning: Could not save hsitory: {e}")
                    print("Goodbye!")
                    break

                if(command == "clear"):
                    calc.clear_history()
                    print("History cleared")
                    continue

                if(command == "history"):
                    history = calc.show_history()
                    
                    if not history:
                        print("No calculations in history")
                    else:
                        print("\nCalculation History:")
                        for i, entry in enumerate(history, 1):
                            print(f"{i}. {entry}")
                    continue

                if(command == "save"):
                    try:
                        calc.save_history()
                        print("History saved successfully")
                    except Exception as e:
                        print(f"Error saving history: {e}")
                    continue

                if(command == "load"):
                    try:
                        calc.load_history()
                        print("History loaded successfully")
                    except Exception as e:
                        print(f"Error loading history: {e}")
                    continue

                if(command == "undo"):
                    if calc.undo():
                        print("Operation undone")
                    else: 
                        print("Nothing to undo")
                    continue

                if(command == "redo"):
                    if calc.redo():
                        print("Operation redone")
                    else: 
                        print("Nothing to redo")
                    continue

                if command in ["add", "subtract", "multiply", "divide", "power", "root"]:
                    try:
                        print("\n Enter numbers (or 'cancel' to abort):")
                        a = input("First number: ")
                        if a.lower() == 'cancel':
                            print("Operation cancelled")
                            continue
                        b = input("Second number: ")
                        if b.lower() == 'cancel':
                            print("Operation cancelled")
                            continue
                        
                        operation = OperationFactory.create_operation(command)
                        calc.set_operation(operation)

                        result = calc.perform_operation(a,b)

                        if isinstance(result, Decimal):
                            result = result.normalize()

                        print(f"\nResult: {result}")
                        
                    except (ValidationError, OperationError) as e:
                        print(f"Error: {e}")

                    except Exception as e:
                        print(f"Unexpected error: {e}")
                    continue


            except EOFError:
                print("\nExiting calculator. Goodbye!")
                break

            except KeyboardInterrupt: 
                print("\nExiting calculator. Goodbye!")
                break
            except Exception as e:
                print(f"Error: {e}")

    except Exception as e:
        print(f"Fatal error: {e}")          
        logging.error(f"An unexpected error occurred in Calculation REPL: {e}")