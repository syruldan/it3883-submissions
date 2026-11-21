# Program Name: Assignment5.py
# Course: IT3883/Section W01
# Student Name: Arvin Van
# Assignment Number: Lab 5
# Due Date: 11/20/2026
# Purpose: This program creates a SQLite database and a table for daily
# temperature readings. It reads the provided input file, stores each
# day and temperature in the table, and calculates the average temperatures
# for Sunday and Thursday.
# Resources Used: Python sqlite3 documentation, course assignment
# instructions, and Assignment5input.txt.

import sqlite3
from pathlib import Path

# Locate the input file and database in the same folder as this program.
folder = Path(__file__).resolve().parent
input_file = folder / "Assignment5input.txt"
database_file = folder / "temperatures.db"

# Connect to SQLite. The database is created if it does not already exist.
connection = sqlite3.connect(database_file)
cursor = connection.cursor()

# Create the temperature table with an auto-incrementing primary key.
cursor.execute("""
    CREATE TABLE IF NOT EXISTS Temperatures (
        ID INTEGER PRIMARY KEY AUTOINCREMENT,
        Day_Of_Week TEXT NOT NULL,
        Temperature_Value REAL NOT NULL
    )
""")

# Clear old rows so rerunning the program does not duplicate the readings.
cursor.execute("DELETE FROM Temperatures")

# Read each line of the input file and insert its day and temperature.
with input_file.open("r", encoding="utf-8") as file:
    for line in file:
        parts = line.split()
        if len(parts) == 2:
            day = parts[0]
            temperature = float(parts[1])
            cursor.execute(
                "INSERT INTO Temperatures (Day_Of_Week, Temperature_Value) "
                "VALUES (?, ?)",
                (day, temperature)
            )

# Save all inserted records before running the average queries.
connection.commit()

# Calculate and display the average temperature for Sunday and Thursday.
for day in ("Sunday", "Thursday"):
    cursor.execute(
        "SELECT AVG(Temperature_Value) FROM Temperatures "
        "WHERE Day_Of_Week = ?",
        (day,)
    )
    average = cursor.fetchone()[0]
    if average is not None:
        print(f"Average temperature for {day}: {average:.2f}")
    else:
        print(f"No temperature readings found for {day}.")

# Close the database connection when the program is finished.
connection.close()
