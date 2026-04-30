# Optimal Task Scheduler using Greedy Algorithm (GUI)

## 📌 Project Overview

This project is a **GUI-based Task Scheduling System** developed in Python using Tkinter.
It demonstrates how a **Greedy Algorithm** can be used to select the **maximum number of non-overlapping tasks** from a given set.

---

## 🎯 Objective

To design an efficient scheduling system that:

* Accepts multiple tasks with start and end times
* Selects the maximum number of compatible (non-overlapping) tasks
* Displays results using a simple graphical interface

---

## 🧠 Algorithm Used

### Greedy Algorithm (Activity Selection Problem)

The greedy approach works by always choosing the task that finishes earliest.

### Steps:

1. Take input of tasks (start time, end time)
2. Sort all tasks based on **end time**
3. Select the first task
4. For each next task:

   * If `start time ≥ last selected task’s end time`, select it
5. Repeat until all tasks are processed

---

## 💻 Tech Stack

* **Programming Language:** Python
* **GUI Library:** Tkinter
* **Concepts Used:**

  * Greedy Algorithm
  * Sorting
  * Lists & Functions
  * Event-driven programming

---

## 🖥️ Features

* Simple and user-friendly GUI
* Add multiple tasks dynamically
* Displays selected optimal tasks
* Error handling for invalid inputs
* Clear/reset functionality

---

## ▶️ How to Run the Project

### Step 1: Install Python

Make sure Python is installed on your system.

### Step 2: Save the file

Save the code as:

```
scheduler_gui.py
```

### Step 3: Run the program

```
python scheduler_gui.py
```

---

## 📊 Sample Input

```
Task 1: (1, 3)
Task 2: (2, 5)
Task 3: (4, 6)
Task 4: (6, 7)
```

---

## 📊 Sample Output

```
Selected Tasks:
Task 1: (1, 3)
Task 3: (4, 6)
Task 4: (6, 7)

Total Tasks Selected: 3
```

---

## 📈 Applications

* Event scheduling
* Meeting room allocation
* CPU task scheduling
* Resource optimization systems

---

## 🚀 Future Enhancements

* Add file save/load functionality
* Improve GUI design (colors, layout)
* Add graphical timeline visualization
* Convert into a web-based application

---

## 📌 Conclusion

This project successfully demonstrates how a **Greedy Algorithm** can be applied to solve real-world scheduling problems efficiently.
The GUI makes it easy to interact with the system and visualize the results.

---
