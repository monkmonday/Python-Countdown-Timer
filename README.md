⏳ Python Countdown Timer

This Python program creates a simple countdown timer that runs for a specified number of seconds.

It converts total seconds into:

Hours

Minutes

Seconds

and updates the display every second until the timer reaches zero.

📄 File Structure
main.py
README.md

🚀 What This Program Does

Asks the user to enter time in seconds

Counts down to zero

Displays time in HH:MM:SS format

Waits one second between each update

Prints a completion message when finished

🛠️ How It Works

range(my_time, 0, -1)
→ Counts backward from input time to 1

Time conversion logic:

sec = x % 60

minutes = int(x / 60) % 60

hrs = int(x / 3600)

time.sleep(1) pauses the program for one second between updates

:02 in formatting ensures two-digit display (e.g., 01:05:09)

📄 Code Example
import time

my_time = int(input("Enter Your Time In Seconds : "))

for x in range(my_time, 0, -1):
    sec = x % 60
    minutes = int(x / 60) % 60
    hrs = int(x / 3600)
    print(f"{hrs:02}:{minutes:02}:{sec:02}")
    time.sleep(1)

print("Hello Again")

▶️ How to Run

Make sure Python is installed

Open a terminal in the project folder

Run:

python main.py

📌 Example Output
Enter Your Time In Seconds : 5
00:00:05
00:00:04
00:00:03
00:00:02
00:00:01
Hello Again

🎯 Learning Objectives

This project helps practice:

for loops

Time calculations

Modulus operator (%)

Integer division

Using Python’s time module

Output formatting with leading zeros
