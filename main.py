import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from scanner import scan_folder
import csv

selected_folder = ""
duplicates = []


def browse_folder():
    global selected_folder

    folder = filedialog.askdirectory()

    if folder:
        selected_folder = folder
        folder_label.config(text=folder)


def find_duplicates():
    global duplicates

    if not selected_folder:
        messagebox.showwarning("Warning", "Please select a folder first.")
        return

    result_box.delete(*result_box.get_children())

    status_label.config(text="Scanning files...")
    root.update_idletasks()

    total, unique, duplicate_count, duplicates = scan_folder(selected_folder)

    total_label.config(text=str(total))
    unique_label.config(text=str(unique))
    duplicate_label.config(text=str(duplicate_count))

    for item in duplicates:
        result_box.insert(
            "",
            "end",
            values=(item["original"], item["duplicate"])
        )

    status_label.config(
        text=f"Scan completed! {duplicate_count} duplicates found."
    )


def export_report():

    if not duplicates:
        messagebox.showinfo("Information", "No duplicate files to export.")
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".csv",
        filetypes=[("CSV Files", "*.csv")]
    )

    if file_path:
        with open(file_path, "w", newline="", encoding="utf-8") as file:

            writer = csv.writer(file)
            writer.writerow(["Original File", "Duplicate File"])

            for item in duplicates:
                writer.writerow([
                    item["original"],
                    item["duplicate"]
                ])

        messagebox.showinfo("Success", "Report exported successfully!")


root = tk.Tk()
root.title("Duplicate File Finder")
root.geometry("1000x650")
root.configure(bg="#eef2f7")


title = tk.Label(
    root,
    text="DUPLICATE FILE FINDER",
    font=("Arial", 23, "bold"),
    bg="#eef2f7",
    fg="#183153"
)
title.pack(pady=15)


# Statistics section

stats_frame = tk.Frame(root, bg="#eef2f7")
stats_frame.pack(pady=15)


def create_stat(parent, heading, color):
    frame = tk.Frame(parent, bg="white", padx=30, pady=15)
    frame.pack(side="left", padx=12)

    tk.Label(
        frame,
        text=heading,
        font=("Arial", 12, "bold"),
        bg="white",
        fg=color
    ).pack()

    number = tk.Label(
        frame,
        text="0",
        font=("Arial", 24, "bold"),
        bg="white",
        fg=color
    )
    number.pack()

    return number


total_label = create_stat(stats_frame, "TOTAL FILES", "#2563eb")
unique_label = create_stat(stats_frame, "UNIQUE FILES", "#16a34a")
duplicate_label = create_stat(stats_frame, "DUPLICATES", "#dc2626")


browse_button = tk.Button(
    root,
    text="Step1:Browse Folder",
    command=browse_folder,
    bg="#2563eb",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=15
)
browse_button.pack(pady=8)


folder_label = tk.Label(
    root,
    text="No folder selected",
    bg="#eef2f7",
    wraplength=900
)
folder_label.pack(pady=5)


scan_button = tk.Button(
    root,
    text="Step3:Find Duplicates",
    command=find_duplicates,
    bg="#16a34a",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=15
)
scan_button.pack(pady=10)


status_label = tk.Label(
    root,
    text="Step4:Ready to scan",
    bg="#eef2f7",
    fg="#183153",
    font=("Arial", 11, "bold")
)
status_label.pack(pady=5)


columns = ("Original File", "Duplicate File")

result_box = ttk.Treeview(
    root,
    columns=columns,
    show="headings"
)

result_box.heading("Original File", text="Original File")
result_box.heading("Duplicate File", text="Duplicate File")

result_box.column("Original File", width=450)
result_box.column("Duplicate File", width=450)

result_box.pack(fill="both", expand=True, padx=15, pady=10)


export_button = tk.Button(
    root,
    text="Step5:Export Report",
    command=export_report,
    bg="#7c3aed",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=15
)
export_button.pack(pady=10)


root.mainloop()