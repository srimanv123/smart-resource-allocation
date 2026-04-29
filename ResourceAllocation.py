import heapq

# =========================
# SMART RESOURCE ALLOCATION SYSTEM
# Corrected Version
# =========================

tasks = []          # Max Priority Queue
resources = {}      # Resource storage
timer = 0           # Arrival order


# -------------------------
# Add Resource
# -------------------------
def add_resource():
    try:
        rid = int(input("Enter Resource ID: "))
    except ValueError:
        print("Invalid ID!")
        return

    name = input("Enter Resource Name: ")
    rtype = input("Enter Type (CPU/LAB/STAFF): ").upper()

    resources[rid] = {
        "id": rid,
        "name": name,
        "type": rtype,
        "available": True,
        "load": 0,
        "completed": 0
    }

    print("Resource Added Successfully!")


# -------------------------
# Add Task
# -------------------------
def add_task():
    global timer

    try:
        tid = int(input("Enter Task ID: "))
        priority = int(input("Enter Priority (1-10): "))
        duration = int(input("Enter Duration (hours): "))
    except ValueError:
        print("Invalid input!")
        return

    name = input("Enter Task Name: ")
    ttype = input("Enter Required Type (CPU/LAB/STAFF): ").upper()

    timer += 1

    heapq.heappush(tasks, (-priority, timer, {
        "id": tid,
        "name": name,
        "priority": priority,
        "duration": duration,
        "type": ttype
    }))

    print("Task Added Successfully!")


# -------------------------
# Best Resource
# -------------------------
def best_resource(req_type):
    selected = None
    min_load = float("inf")

    for r in resources.values():
        if r["available"] and r["type"] == req_type:
            if r["load"] < min_load:
                min_load = r["load"]
                selected = r

    return selected


# -------------------------
# Allocate Task
# -------------------------
def allocate_task():
    global timer

    if not tasks:
        print("No Pending Tasks!")
        return

    _, _, task = heapq.heappop(tasks)

    resource = best_resource(task["type"])

    if not resource:
        print("No Matching Resource Available!")

        # FIX: increment timer before reinsert
        timer += 1
        heapq.heappush(tasks, (-task["priority"], timer, task))
        return

    # Assign resource
    resource["load"] += task["duration"]
    resource["completed"] += 1
    resource["available"] = False  # FIX: mark busy

    print("\n===== ALLOCATION SUCCESS =====")
    print("Task:", task["name"])
    print("Priority:", task["priority"])
    print("Assigned To:", resource["name"])
    print("Type:", resource["type"])

    with open("history.txt", "a") as file:
        file.write(
            f'Task {task["name"]} -> {resource["name"]} ({task["duration"]} hrs)\n'
        )


# -------------------------
# Release Resource
# -------------------------
def release_resource():
    try:
        rid = int(input("Enter Resource ID: "))
    except ValueError:
        print("Invalid ID!")
        return

    if rid in resources:
        resources[rid]["available"] = True

        # Optional: simulate load reduction
        resources[rid]["load"] = max(0, resources[rid]["load"] - 1)

        print("Resource Released Successfully!")
    else:
        print("Resource Not Found!")


# -------------------------
# Maintenance Mode
# -------------------------
def maintenance():
    try:
        rid = int(input("Enter Resource ID: "))
    except ValueError:
        print("Invalid ID!")
        return

    if rid in resources:
        resources[rid]["available"] = False
        print("Marked Under Maintenance!")
    else:
        print("Resource Not Found!")


# -------------------------
# Show Tasks
# -------------------------
def show_tasks():
    if not tasks:
        print("No Pending Tasks!")
        return

    print("\n===== TASK QUEUE =====")

    for item in sorted(tasks):
        task = item[2]
        print(
            f'ID:{task["id"]} '
            f'Name:{task["name"]} '
            f'Priority:{task["priority"]} '
            f'Type:{task["type"]} '
            f'Duration:{task["duration"]} hrs'
        )


# -------------------------
# Show Resources
# -------------------------
def show_resources():
    print("\n===== RESOURCES =====")

    for r in resources.values():
        status = "Free" if r["available"] else "Busy/Maintenance"

        print(
            f'ID:{r["id"]} '
            f'Name:{r["name"]} '
            f'Type:{r["type"]} '
            f'Load:{r["load"]} '
            f'Completed:{r["completed"]} '
            f'Status:{status}'
        )


# -------------------------
# Analytics
# -------------------------
def analytics():
    total_load = sum(r["load"] for r in resources.values())
    total_completed = sum(r["completed"] for r in resources.values())

    print("\n===== ANALYTICS =====")
    print("Total Resources:", len(resources))
    print("Pending Tasks:", len(tasks))
    print("Total Load Hours:", total_load)
    print("Completed Tasks:", total_completed)


# -------------------------
# Main Menu
# -------------------------
def main():
    while True:
        print("\n====== SMART RESOURCE ALLOCATION SYSTEM ======")
        print("1. Add Resource")
        print("2. Add Task")
        print("3. Allocate Task")
        print("4. Release Resource")
        print("5. Maintenance Mode")
        print("6. Show Tasks")
        print("7. Show Resources")
        print("8. Analytics Dashboard")
        print("9. Exit")

        choice = input("Enter Choice: ")

        if choice == "1":
            add_resource()
        elif choice == "2":
            add_task()
        elif choice == "3":
            allocate_task()
        elif choice == "4":
            release_resource()
        elif choice == "5":
            maintenance()
        elif choice == "6":
            show_tasks()
        elif choice == "7":
            show_resources()
        elif choice == "8":
            analytics()
        elif choice == "9":
            print("Thank You!")
            break
        else:
            print("Invalid Choice!")


if __name__ == "__main__":
    main()