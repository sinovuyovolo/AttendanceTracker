# ─────────────────────────────────────────────
# Student Attendance Tracker
# Built by: Sinovuyo Volo
# Project 1 — Python Beginner Portfolio
# ─────────────────────────────────────────────

import csv
import os
from datetime import date

# Attendace data will be saved here
FILE_NAME = "attendance.csv"

# SETUP
# This runs once to create the CSV file
# if it doesn't already exist
def setup_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Date", "Student Name", "Status"])
        print("Attendance file created.")

# MARK ATTENDANCE
# Ask the user to enter learner names
# then mark each one as present or absent
def mark_attendance():
    today = date.today().strftime("%Y-%m-%d")
    print(f"\n📋 Marking attendance for {today}")
    print("Type student names one by one.")
    print("When done, type 'done' and press Enter.\n")

    records = []

    while True:
        name = input("Student name: ").strip()

        # Stop the loop when user types 'done'
        if name.lower() == "done":
            break

        if not name:
            print("Please enter a name.")
            continue

        # Ask if they are present or absent
        status = input(f"Is {name} present? (y/n): ").strip().lower()

        if status == "y":
            records.append([today, name, "Present"])
        elif status == "n":
            records.append([today, name, "Absent"])
        else:
            print("Please enter y or n. Skipping this student.")

    # Sav all records to the CSV file
    with open(FILE_NAME, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(records)

    print(f"\n✅ Saved {len(records)} records for {today}.")

# VIEW REPORT
# Read the CSV and print a summary
# showing present vs absent for each date
def view_report():
    print("\n📊 Attendance Report\n")
    print(f"{'Date':<15} {'Name':<25} {'Status'}")
    print("-" * 50)

    with open(FILE_NAME, "r") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    if not rows:
        print("No attendance records yet.")
        return

    present_count = sum(1 for r in rows if r["Status"] == "Present")
    absent_count = sum(1 for r in rows if r["Status"] == "Absent")

    for row in rows:
        print(f"{row['Date']:<15} {row['Student Name']:<25} {row['Status']}")

    print("-" * 50)
    print(f"\nTotal Present : {present_count}")
    print(f"Total Absent  : {absent_count}")

# MAIN MENU
def main():
    setup_file()
    print("\n👋 Welcome to the Student Attendance Tracker")

    while True:
        print("\nWhat would you like to do?")
        print("1. Mark today's attendance")
        print("2. View attendance report")
        print("3. Exit")

        choice = input("\nEnter 1, 2 or 3: ").strip()

        if choice == "1":
            mark_attendance()
        elif choice == "2":
            view_report()
        elif choice == "3":
            print("\nGoodbye! 👋")
            break
        else:
            print("Please enter 1, 2 or 3.")

# Run the program
if __name__ == "__main__":
    main()