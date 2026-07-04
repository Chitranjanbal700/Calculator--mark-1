# Python Calculator

## Overview

This is a simple command-line calculator built with Python. The program allows users to perform basic arithmetic operations by entering two numbers and selecting an operator. It continuously runs until the user chooses to exit.

This project is designed for beginners who are learning Python fundamentals such as loops, conditional statements, user input, and functions.

## Features

- Addition (`+`)
- Subtraction (`-`)
- Multiplication (`*`)
- Division (`/`)
- Modulus (`%`)
- Prevents division by zero
- Runs continuously until the user exits
- Simple and beginner-friendly interface

## Technologies Used

- Python 3.14

## Project Structure

```
Calculator.py
README.md
```

## How It Works

1. The program asks the user to enter two numbers.
2. The user selects an arithmetic operator:
   - `+` for Addition
   - `-` for Subtraction
   - `*` for Multiplication
   - `/` for Division
   - `%` for Modulus
3. The calculator performs the selected operation and displays the result.
4. The program continues running until the user enters `E` to exit.

## Example

```
Type here a number: 20
Type here a number: 5
Type here a operator (+,-,/,*,%): *

Answer is 100
```

## Error Handling

- Prevents division by zero by displaying an error message.
- Displays a warning if the user enters an invalid operator.

## Concepts Covered

This project demonstrates the following Python concepts:

- Functions
- While Loop
- Conditional Statements (`if`, `elif`, `else`)
- User Input
- Arithmetic Operators
- String Formatting using f-strings
- Basic Error Handling

## Future Improvements

- Add support for decimal numbers (`float`)
- Validate user input to prevent crashes
- Create a graphical user interface (GUI) using Tkinter
- Add scientific calculator operations
- Store calculation history
- Improve the user interface with a menu system
