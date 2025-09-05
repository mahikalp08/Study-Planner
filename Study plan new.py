import tkinter as tk
import random

# Constants
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
TIME_SLOTS = ["4pm-5pm", "5pm-6pm", "6pm-7pm"]
class StudyPlannerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Study Planner with Priority")
        self.subjects = []  
        tk.Label(root, text="Enter subject:").pack()
        self.subject_entry = tk.Entry(root, width=30)
        self.subject_entry.pack()
        tk.Label(root, text="Enter priority (1 = low, 3 = high):").pack()
        self.priority_entry = tk.Entry(root, width=5)
        self.priority_entry.pack()
        tk.Button(root, text="Add Subject", command=self.add_subject).pack()
        self.subject_listbox = tk.Listbox(root, height=5)
        self.subject_listbox.pack()
        tk.Button(root, text="Generate Timetable", command=self.generate_timetable).pack(pady=10)
        self.output_text = tk.Text(root, height=15, width=50)
        self.output_text.pack()
    def add_subject(self):
        name = self.subject_entry.get().strip()
        try:
            priority = int(self.priority_entry.get().strip())
            if not name or priority not in [1, 2, 3]:
                raise ValueError
        except ValueError:
            self.output_text.insert(tk.END, "Enter a valid subject and priority (1–3).\n")
            return
        self.subjects.append((name, priority))
        self.subject_listbox.insert(tk.END, f"{name} (Priority {priority})")
        self.subject_entry.delete(0, tk.END)
        self.priority_entry.delete(0, tk.END)
    def generate_timetable(self):
        if not self.subjects:
            self.output_text.delete("1.0", tk.END)
            self.output_text.insert(tk.END, "Add at least one subject.\n")
            return
        self.output_text.delete("1.0", tk.END)
        weighted_subjects = []
        for name, priority in self.subjects:
            weighted_subjects.extend([name] * priority)
        for day in DAYS:
            self.output_text.insert(tk.END, f"{day}:\n")
            for slot in TIME_SLOTS:
                subject = random.choice(weighted_subjects)
                self.output_text.insert(tk.END, f"  {slot} - {subject}\n")
            self.output_text.insert(tk.END, "\n")
root = tk.Tk()
app = StudyPlannerApp(root)
root.mainloop()
