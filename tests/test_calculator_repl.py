import pytest
from unittest.mock import patch, MagicMock
from decimal import Decimal
from app.calculator_repl import calculator_repl
from app.exceptions import ValidationError, OperationError


# ---------------------------
# HELP & UNKNOWN
# ---------------------------

def test_help_command():
    mock_calc = MagicMock()

    with patch("app.calculator_repl.Calculator", return_value=mock_calc), \
         patch("app.calculator_repl.LoggingObserver", lambda: MagicMock()), \
         patch("app.calculator_repl.AutoSaveObserver", lambda calc: MagicMock()), \
         patch("builtins.input", side_effect=["help", "exit"]), \
         patch("builtins.print") as mock_print:

        calculator_repl()

    printed = [args[0] for args, _ in mock_print.call_args_list]
    assert any("Available commands:" in line for line in printed)


def test_unknown_command():
    mock_calc = MagicMock()

    with patch("app.calculator_repl.Calculator", return_value=mock_calc), \
         patch("app.calculator_repl.LoggingObserver", lambda: MagicMock()), \
         patch("app.calculator_repl.AutoSaveObserver", lambda calc: MagicMock()), \
         patch("builtins.input", side_effect=["foobar", "exit"]), \
         patch("builtins.print") as mock_print:

        calculator_repl()

    printed = [args[0] for args, _ in mock_print.call_args_list]
    assert any("Unknown command: foobar" in line for line in printed)


# ---------------------------
# EXIT / SAVE
# ---------------------------

def test_exit_save_success():
    mock_calc = MagicMock()

    with patch("app.calculator_repl.Calculator", return_value=mock_calc), \
         patch("app.calculator_repl.LoggingObserver", lambda: MagicMock()), \
         patch("app.calculator_repl.AutoSaveObserver", lambda calc: MagicMock()), \
         patch("builtins.input", side_effect=["exit"]), \
         patch("builtins.print"):

        calculator_repl()

    mock_calc.save_history.assert_called_once()


def test_exit_save_failure():
    mock_calc = MagicMock()
    mock_calc.save_history.side_effect = Exception("Fail")

    with patch("app.calculator_repl.Calculator", return_value=mock_calc), \
         patch("app.calculator_repl.LoggingObserver", lambda: MagicMock()), \
         patch("app.calculator_repl.AutoSaveObserver", lambda calc: MagicMock()), \
         patch("builtins.input", side_effect=["exit"]), \
         patch("builtins.print") as mock_print:

        calculator_repl()

    printed = [args[0] for args, _ in mock_print.call_args_list]
    assert any("Warning: Could not save hsitory: Fail" in line for line in printed)


def test_save_command_success_and_failure():
    mock_calc = MagicMock()

    # success
    with patch("app.calculator_repl.Calculator", return_value=mock_calc), \
         patch("app.calculator_repl.LoggingObserver", lambda: MagicMock()), \
         patch("app.calculator_repl.AutoSaveObserver", lambda calc: MagicMock()), \
         patch("builtins.input", side_effect=["save", "exit"]), \
         patch("builtins.print"):

        calculator_repl()

    assert mock_calc.save_history.call_count == 2  # save + exit

    # failure
    mock_calc = MagicMock()
    mock_calc.save_history.side_effect = Exception("Boom")

    with patch("app.calculator_repl.Calculator", return_value=mock_calc), \
         patch("app.calculator_repl.LoggingObserver", lambda: MagicMock()), \
         patch("app.calculator_repl.AutoSaveObserver", lambda calc: MagicMock()), \
         patch("builtins.input", side_effect=["save", "exit"]), \
         patch("builtins.print") as mock_print:

        calculator_repl()

    printed = [args[0] for args, _ in mock_print.call_args_list]
    assert any("Error saving history: Boom" in line for line in printed)


# ---------------------------
# LOAD
# ---------------------------

def test_load_success_and_failure():
    mock_calc = MagicMock()

    # success
    with patch("app.calculator_repl.Calculator", return_value=mock_calc), \
         patch("app.calculator_repl.LoggingObserver", lambda: MagicMock()), \
         patch("app.calculator_repl.AutoSaveObserver", lambda calc: MagicMock()), \
         patch("builtins.input", side_effect=["load", "exit"]), \
         patch("builtins.print"):

        calculator_repl()

    mock_calc.load_history.assert_called_once()

    # failure
    mock_calc = MagicMock()
    mock_calc.load_history.side_effect = Exception("LoadFail")

    with patch("app.calculator_repl.Calculator", return_value=mock_calc), \
         patch("app.calculator_repl.LoggingObserver", lambda: MagicMock()), \
         patch("app.calculator_repl.AutoSaveObserver", lambda calc: MagicMock()), \
         patch("builtins.input", side_effect=["load", "exit"]), \
         patch("builtins.print") as mock_print:

        calculator_repl()

    printed = [args[0] for args, _ in mock_print.call_args_list]
    assert any("Error loading history: LoadFail" in line for line in printed)


# ---------------------------
# HISTORY
# ---------------------------

def test_history_empty_and_nonempty():
    mock_calc = MagicMock()
    mock_calc.show_history.return_value = []

    with patch("app.calculator_repl.Calculator", return_value=mock_calc), \
         patch("builtins.input", side_effect=["history", "exit"]), \
         patch("builtins.print") as mock_print:

        calculator_repl()

    printed = [args[0] for args, _ in mock_print.call_args_list]
    assert any("No calculations in history" in line for line in printed)

    # non-empty
    mock_calc = MagicMock()
    mock_calc.show_history.return_value = ["2 + 3 = 5"]

    with patch("app.calculator_repl.Calculator", return_value=mock_calc), \
         patch("builtins.input", side_effect=["history", "exit"]), \
         patch("builtins.print") as mock_print:

        calculator_repl()

    printed = [args[0] for args, _ in mock_print.call_args_list]
    assert any("1. 2 + 3 = 5" in line for line in printed)


# ---------------------------
# CANCEL CASES
# ---------------------------

def test_first_input_cancel():
    mock_calc = MagicMock()

    with patch("app.calculator_repl.Calculator", return_value=mock_calc), \
         patch("builtins.input", side_effect=["add", "cancel", "exit"]), \
         patch("builtins.print"):

        calculator_repl()

    mock_calc.set_operation.assert_not_called()


def test_second_input_cancel():
    mock_calc = MagicMock()

    with patch("app.calculator_repl.Calculator", return_value=mock_calc), \
         patch("builtins.input", side_effect=["add", "2", "cancel", "exit"]), \
         patch("builtins.print"):

        calculator_repl()

    mock_calc.set_operation.assert_not_called()


# ---------------------------
# EXCEPTIONS
# ---------------------------

def test_validation_and_operation_error():
    mock_calc = MagicMock()
    mock_operation = MagicMock()
    mock_calc.perform_operation.side_effect = ValidationError("Invalid")

    with patch("app.calculator_repl.Calculator", return_value=mock_calc), \
         patch("app.calculator_repl.OperationFactory.create_operation", return_value=mock_operation), \
         patch("builtins.input", side_effect=["add", "2", "3", "exit"]), \
         patch("builtins.print") as mock_print:

        calculator_repl()

    assert any("Error: Invalid" in args[0] for args, _ in mock_print.call_args_list)

    # OperationError
    mock_calc.perform_operation.side_effect = OperationError("OpFail")

    with patch("app.calculator_repl.Calculator", return_value=mock_calc), \
         patch("app.calculator_repl.OperationFactory.create_operation", return_value=mock_operation), \
         patch("builtins.input", side_effect=["add", "2", "3", "exit"]), \
         patch("builtins.print") as mock_print2:

        calculator_repl()

    assert any("Error: OpFail" in args[0] for args, _ in mock_print2.call_args_list)


def test_unexpected_operation_exception():
    mock_calc = MagicMock()
    mock_operation = MagicMock()
    mock_calc.perform_operation.side_effect = Exception("Unexpected")

    with patch("app.calculator_repl.Calculator", return_value=mock_calc), \
         patch("app.calculator_repl.OperationFactory.create_operation", return_value=mock_operation), \
         patch("builtins.input", side_effect=["add", "2", "3", "exit"]), \
         patch("builtins.print") as mock_print:

        calculator_repl()

    assert any("Unexpected error: Unexpected" in args[0]
               for args, _ in mock_print.call_args_list)


# ---------------------------
# LOOP BREAK EXCEPTIONS
# ---------------------------

def test_eof_keyboard_and_generic_exception():
    mock_calc = MagicMock()

    # EOF
    with patch("app.calculator_repl.Calculator", return_value=mock_calc), \
         patch("builtins.input", side_effect=EOFError), \
         patch("builtins.print") as mock_print:

        calculator_repl()

    assert any("Exiting calculator. Goodbye!" in args[0]
               for args, _ in mock_print.call_args_list)

    # KeyboardInterrupt
    with patch("app.calculator_repl.Calculator", return_value=mock_calc), \
         patch("builtins.input", side_effect=KeyboardInterrupt), \
         patch("builtins.print") as mock_print2:

        calculator_repl()

    assert any("Exiting calculator. Goodbye!" in args[0]
               for args, _ in mock_print2.call_args_list)

    # Generic exception (no infinite loop)
    with patch("app.calculator_repl.Calculator", return_value=mock_calc), \
         patch("builtins.input", side_effect=[Exception("Err"), EOFError]), \
         patch("builtins.print") as mock_print3:

        calculator_repl()

    assert any("Error: Err" in args[0]
               for args, _ in mock_print3.call_args_list)


# ---------------------------
# FATAL OUTER EXCEPTION
# ---------------------------

def test_fatal_outer_exception():
    with patch("app.calculator_repl.Calculator", side_effect=Exception("Fatal")), \
         patch("builtins.print") as mock_print:

        calculator_repl()

    assert any("Fatal error: Fatal" in args[0]
               for args, _ in mock_print.call_args_list)

def test_clear_history_branch():
    mock_calc = MagicMock()

    with patch("app.calculator_repl.Calculator", return_value=mock_calc), \
         patch("app.calculator_repl.LoggingObserver", lambda: MagicMock()), \
         patch("app.calculator_repl.AutoSaveObserver", lambda calc: MagicMock()), \
         patch("builtins.input", side_effect=["clear", "exit"]), \
         patch("builtins.print") as mock_print:

        calculator_repl()

    mock_calc.clear_history.assert_called_once()

    printed = [args[0] for args, _ in mock_print.call_args_list]
    assert any("History cleared" in line for line in printed)

def test_undo_true_branch():
    mock_calc = MagicMock()
    mock_calc.undo.return_value = True

    with patch("app.calculator_repl.Calculator", return_value=mock_calc), \
         patch("app.calculator_repl.LoggingObserver", lambda: MagicMock()), \
         patch("app.calculator_repl.AutoSaveObserver", lambda calc: MagicMock()), \
         patch("builtins.input", side_effect=["undo", "exit"]), \
         patch("builtins.print") as mock_print:

        calculator_repl()

    mock_calc.undo.assert_called_once()

    printed = [args[0] for args, _ in mock_print.call_args_list]
    assert any("Operation undone" in line for line in printed)

def test_undo_false_branch():
    mock_calc = MagicMock()
    mock_calc.undo.return_value = False

    with patch("app.calculator_repl.Calculator", return_value=mock_calc), \
         patch("app.calculator_repl.LoggingObserver", lambda: MagicMock()), \
         patch("app.calculator_repl.AutoSaveObserver", lambda calc: MagicMock()), \
         patch("builtins.input", side_effect=["undo", "exit"]), \
         patch("builtins.print") as mock_print:

        calculator_repl()

    printed = [args[0] for args, _ in mock_print.call_args_list]
    assert any("Nothing to undo" in line for line in printed)

def test_redo_true_branch():
    mock_calc = MagicMock()
    mock_calc.redo.return_value = True

    with patch("app.calculator_repl.Calculator", return_value=mock_calc), \
         patch("app.calculator_repl.LoggingObserver", lambda: MagicMock()), \
         patch("app.calculator_repl.AutoSaveObserver", lambda calc: MagicMock()), \
         patch("builtins.input", side_effect=["redo", "exit"]), \
         patch("builtins.print") as mock_print:

        calculator_repl()

    mock_calc.redo.assert_called_once()

    printed = [args[0] for args, _ in mock_print.call_args_list]
    assert any("Operation redone" in line for line in printed)

def test_redo_false_branch():
    mock_calc = MagicMock()
    mock_calc.redo.return_value = False

    with patch("app.calculator_repl.Calculator", return_value=mock_calc), \
         patch("app.calculator_repl.LoggingObserver", lambda: MagicMock()), \
         patch("app.calculator_repl.AutoSaveObserver", lambda calc: MagicMock()), \
         patch("builtins.input", side_effect=["redo", "exit"]), \
         patch("builtins.print") as mock_print:

        calculator_repl()

    printed = [args[0] for args, _ in mock_print.call_args_list]
    assert any("Nothing to redo" in line for line in printed)