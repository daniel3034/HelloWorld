#!/usr/bin/env python3
"""
Hello World Program
Python Programming Practice
Author: Daniel Holguin
Date: October 28, 2025

A simple Hello World program that demonstrates basic programming concepts
and serves as an introduction to software development practices.
"""

def main():
    """
    Main function that prints Hello World message
    """
    print("=" * 50)
    print("🌍 Hello World! 🌍")
    print("Welcome to Python Programming!")
    print("This is my Hello World implementation.")
    print("=" * 50)
    
    # Add some personality to the program
    name = input("What's your name? ")
    if name.strip():
        print(f"Nice to meet you, {name}! 👋")
        print("Hope you have a great day learning to code!")
    else:
        print("Nice to meet you, anonymous coder! 👋")

if __name__ == "__main__":
    main()
