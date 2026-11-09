GIDEON — Intelligent Task Management Assistant

Version: 0.4 Portfolio Edition
Language: Python
Development Status: Active Development
Project Type: Harvard CS50P Final Project / Software Development Portfolio

## Overview

GIDEON stands for Guided Intelligence for Decision, Execution, and Operational Navigation.

GIDEON is a Python-based personal task management assistant designed to help users organize responsibilities, evaluate priorities, and make informed decisions about what to accomplish next.

Rather than simply storing a list of tasks, GIDEON uses a rule-based recommendation engine to evaluate tasks according to their assigned priority and deadlines. It identifies the highest-scoring active tasks and provides explanations for its recommendations.

The current portfolio edition focuses on reliable task management, modular software architecture, persistent data storage, and automated testing.

This project represents an early foundation for a larger personal AI assistant currently under separate development.

## Current Features

Create tasks with names, priorities, categories, and optional deadlines.

View existing tasks and their current status.

Mark tasks as completed.

Validate task names, priorities, and deadline formats.

Save and load tasks using JSON.

Generate task recommendations based on priority and deadline urgency.

Explain recommendation scores.

Exclude completed tasks from recommendations.

Handle invalid task IDs and user input.

Protect existing task data using atomic file-saving operations.

Recover in-memory task changes when saving fails.

Run automated tests using pytest.

## Recommendation Engine

GIDEON's recommendation engine evaluates active tasks using a weighted scoring system.

### Priority Scoring

Priority

Points

High

3

Medium

2

Low

1

Deadline Scoring

### Deadline Status

Points

Overdue

5

Due Today

4

Due Tomorrow

3

Due Soon (within 7 days)

2

Upcoming

1

No Deadline

0

The total recommendation score is calculated using:

Total Score = Priority Points + Deadline Points

For example, a high-priority task that is overdue receives:

3 + 5 = 8 points

GIDEON identifies the active task or tasks with the highest recommendation score.

If multiple tasks share the highest score, GIDEON can recommend them together.

Completed tasks are excluded from recommendation calculations.

The engine also generates explanations describing how each recommendation score was determined.

This system is deterministic and rule-based. It does not currently use machine learning or a large language model.

## Project Architecture

GIDEON uses a modular architecture to separate application behavior, recommendation logic, and persistent storage.

project.py

The main entry point for the CS50P portfolio application.

Responsible for:

Displaying the command-line interface.

Managing user interaction.

Creating and completing tasks.

Requesting recommendations.

Coordinating task persistence.

recommendations.py

Contains the task evaluation and recommendation algorithms.

Responsible for:

Determining deadline status.

Calculating task scores.

Comparing active tasks.

Selecting the highest-scoring tasks.

Explaining recommendations.

storage.py

Handles persistent task storage using JSON.

Responsible for:

Loading saved tasks.

Saving updated task data.

Validating basic stored-data structure.

Writing changes through temporary files before replacing the original database.

test_project.py

Contains automated tests for core project functionality, including task validation, completion, recommendation behavior, persistence, and save-failure recovery.

Tests/test_recommendations.py

Contains automated tests for the recommendation engine and scoring behavior.

Technologies Used

Python

JSON

Python Standard Library

pytest

Git and GitHub

Visual Studio Code

Getting Started

Requirements

Python 3.10 or newer

pytest for running the automated test suite

Installation

Clone the repository:

git clone https://github.com/KmoLowrie/GIDEON-Task-Assistant.git

Navigate into the project directory:

cd GIDEON-Task-Assistant

Running GIDEON

Start the portfolio application:

python project.py

The command-line interface provides options to:

View tasks.

Add a task.

Complete a task.

Get recommendations.

Exit the application.

Follow the prompts to interact with GIDEON.

Running Automated Tests

Install pytest if necessary:

python -m pip install pytest

Run the test suite:

python -m pytest -v

At the time of this documentation update, the project has successfully passed 22 automated tests.

The tests cover core functionality, recommendation scoring, task persistence, validation, and simulated file-saving failures.

Data Persistence and Reliability

GIDEON stores task information in a local JSON file.

Each task includes information such as:

Unique task ID

Task name

Priority

Category

Optional deadline

Creation timestamp

Completion status

To reduce the risk of corrupting existing task data during a failed save, GIDEON writes updated information to a temporary file before replacing the original JSON file.

The application also includes recovery logic for task creation and completion when a save operation fails.

These measures improve reliability but do not eliminate every possible storage or hardware failure.

Design Decisions

Several design decisions shaped the development of this project.

Modular architecture: Separating the recommendation engine, storage system, and user interface makes the application easier to maintain, test, and expand.

Explainable recommendations: Rather than providing a recommendation without justification, GIDEON shows how task priority and deadline urgency contribute to its decision.

Persistent storage: JSON provides a lightweight storage format suitable for the current command-line application without requiring an external database.

Reliability and testing: Automated tests and simulated failure scenarios help verify that the application behaves predictably under both normal and error conditions.

Extensibility: The portfolio edition establishes a foundation for future assistant capabilities while keeping the current implementation focused and understandable.

Future Development

Planned improvements include:

More advanced recommendation and scheduling algorithms.

Natural language command processing.

Persistent contextual memory.

Expanded task history and analytics.

Enhanced graphical and conversational interfaces.

Integration with external applications and services.

Additional privacy and security controls.

Exploration of machine learning and AI-assisted decision support.

These features are planned for future development and are not represented as existing functionality in the current portfolio edition.

Project Purpose

GIDEON was created to explore how software engineering can solve a practical problem: helping people manage responsibilities and determine which tasks deserve their attention.

Developing GIDEON has provided hands-on experience with Python programming, modular application design, algorithms, file handling, exception management, Git version control, automated testing, and debugging.

The project also serves as an evolving software engineering portfolio and a foundation for continued development of a more capable personal assistant.

Disclaimer

This repository represents the portfolio edition of GIDEON.

The larger GIDEON personal assistant system remains under separate development.

The current recommendation engine is rule-based and should not be confused with an autonomous artificial intelligence system.