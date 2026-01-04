import json
import os
from datetime import datetime, timedelta

class StudyPlanner:
    def __init__(self):
        self.tasks = []
        self.load_tasks()
    
    def load_tasks(self):
        if os.path.exists("tasks.json"):
            with open("tasks.json", "r") as f:
                data = json.load(f)
                self.tasks = data.get("tasks", [])
        else:
            self.tasks = []
            self.save_tasks()
    
    def save_tasks(self):
        with open("tasks.json", "w") as f:
            json.dump({"tasks": self.tasks}, f, indent=2)
    
    def add_task(self, subject, topic, deadline, priority="medium"):
        task = {
            "id": len(self.tasks) + 1,
            "subject": subject,
            "topic": topic,
            "deadline": deadline,
            "priority": priority,
            "completed": False
        }
        self.tasks.append(task)
        self.save_tasks()
        return f"Task added: {subject} - {topic}"
    
    def mark_complete(self, task_id):
        for task in self.tasks:
            if task["id"] == task_id:
                task["completed"] = True
                self.save_tasks()
                return f"Task {task_id} marked as complete"
        return "Task not found"
    
    def view_tasks(self, filter_completed=False):
        display_tasks = self.tasks
        if filter_completed:
            display_tasks = [t for t in self.tasks if not t["completed"]]
        
        if not display_tasks:
            print("No tasks found")
            return
        
        print("\nStudy Tasks:")
        print("=" * 60)
        for task in display_tasks:
            status = "Done" if task["completed"] else "Pending"
            print(f"ID: {task['id']} | {task['subject']} - {task['topic']}")
            print(f"  Deadline: {task['deadline']} | Priority: {task['priority']} | Status: {status}")
            print()
    
    def get_upcoming_deadlines(self):
        today = datetime.now()
        upcoming = []
        for task in self.tasks:
            if not task["completed"]:
                try:
                    deadline = datetime.strptime(task["deadline"], "%Y-%m-%d")
                    days_left = (deadline - today).days
                    if days_left >= 0:
                        upcoming.append((task, days_left))
                except:
                    pass
        
        upcoming.sort(key=lambda x: x[1])
        return upcoming

def main():
    planner = StudyPlanner()
    
    print("Tiffin Study Planner")
    print("=" * 40)
    
    while True:
        print("\nOptions:")
        print("1. Add task")
        print("2. View all tasks")
        print("3. View pending tasks")
        print("4. Mark task as complete")
        print("5. View upcoming deadlines")
        print("6. Exit")
        
        choice = input("\nEnter choice: ").strip()
        
        if choice == "1":
            subject = input("Subject: ").strip()
            topic = input("Topic: ").strip()
            deadline = input("Deadline (YYYY-MM-DD): ").strip()
            priority = input("Priority (high/medium/low): ").strip() or "medium"
            result = planner.add_task(subject, topic, deadline, priority)
            print(result)
        
        elif choice == "2":
            planner.view_tasks()
        
        elif choice == "3":
            planner.view_tasks(filter_completed=True)
        
        elif choice == "4":
            try:
                task_id = int(input("Enter task ID: ").strip())
                result = planner.mark_complete(task_id)
                print(result)
            except ValueError:
                print("Invalid task ID")
        
        elif choice == "5":
            upcoming = planner.get_upcoming_deadlines()
            if upcoming:
                print("\nUpcoming Deadlines:")
                for task, days in upcoming[:5]:
                    print(f"{task['subject']} - {task['topic']}: {days} days")
            else:
                print("No upcoming deadlines")
        
        elif choice == "6":
            break
        
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()

