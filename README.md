Task Manager – Python

A simple command-line To-Do List application built using Python. This project allows users to manage their daily tasks, track completion status and store task data permanently using JSON.

Features

* Add Tasks: Add new tasks to your task list.
* Display Tasks: View all existing tasks with numbered listings.
* Mark Tasks as Completed: Update the status of individual tasks.
* Delete Tasks: Remove tasks from the list.
* Task Statistics: View the total number of tasks, completed tasks and pending tasks.
* Data Persistence: Automatically save and load tasks using JSON, so your tasks remain available between sessions.
* Duplicate Prevention: Prevent adding tasks that already exist.

Technologies Used

* Python 3
* JSON
* pathlib
* Python Modules and Functions

Project Structure

taskmanager/
│
├── main.py
├── task_manager.py
├── storage.py
├── tasks.json
└── README.md

File Descriptions

File	Responsibility
main.py	Main application and user interface
task_manager.py	Task management operations and business logic
storage.py	Loading and saving task data using JSON
tasks.json	Persistent task storage

Installation and Usage

1. Clone the repository

git clone https://github.com/Akhilcheeran/taskmanager.git

2. Navigate to the project directory

cd taskmanager

3. Run the application

python3 main.py

Learning Objectives

This project was developed as a hands-on Python learning exercise to practise:

* Functions and modular programming
* Dictionaries and data manipulation
* Loops and conditional statements
* List comprehensions
* File handling and JSON
* Importing and working with Python modules
* Basic application architecture
* Debugging and problem-solving

Future Improvements

Potential enhancements for future versions:

* Edit and rename existing tasks.
* Select tasks using their assigned numbers.
* Add due dates and priority levels.
* Improve input validation and error handling.
* Introduce a graphical user interface.

⸻

Project Status: Completed – Initial Version

Built as part of my journey towards improving my Python programming and software development skills.
