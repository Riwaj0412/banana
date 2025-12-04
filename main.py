import tkinter as tk
from tkinter import messagebox
import io
from PIL import ImageTk, Image

# other files
import auth_manager
import game_manager

# global vars to keep track of things
answer = None
login_win = None
user_entry = None
pass_entry = None


def load_puzzle(label):
    global answer
    img_data, sol = game_manager.fetch_puzzle_data()

    if img_data and sol:
        answer = sol

        try:
            f = io.BytesIO(img_data)
            img = Image.open(f)
            photo = ImageTk.PhotoImage(img)

            label.config(text="", image=photo)
            label.image = photo
        except:
            messagebox.showerror("Error", "Bad image data")
    else:
        messagebox.showerror("Error", "API request failed")


def check_ans(entry):
    global answer

    val = entry.get()

    if not answer:
        messagebox.showerror("Error", "Get a puzzle first")
        return

    if game_manager.is_answer_correct(val, answer):
        messagebox.showinfo("Nice!", f"Correct! The answer was {answer}")
        answer = None
        entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Wrong", "Not quite, try again")


def show_game_window(user):
    global login_win

    if login_win:
        login_win.withdraw()

    # setup main game screen
    win = tk.Toplevel()
    win.title("Banana Game")
    win.geometry("600x450")

    tk.Label(win, text=f"Hi, {user}!", font=("Arial", 12)).pack(pady=5)

    lbl_puzzle = tk.Label(win, text="Press button for puzzle")
    lbl_puzzle.pack(pady=10)

    btn_load = tk.Button(win, text="New Puzzle", font=("Arial", 14),
                         command=lambda: load_puzzle(lbl_puzzle))
    btn_load.pack(pady=10)

    # answer section
    frame = tk.Frame(win)
    tk.Label(frame, text="Answer:", font=(
        "Arial", 12)).pack(side=tk.LEFT, padx=5)

    ans_entry = tk.Entry(frame, font=("Arial", 12), width=5)
    ans_entry.pack(side=tk.LEFT, padx=5)

    btn_check = tk.Button(frame, text="Check", font=("Arial", 12),
                          command=lambda: check_ans(ans_entry))
    btn_check.pack(side=tk.LEFT, padx=10)

    frame.pack(pady=20)

    # close everything if this window closes
    def on_exit():
        if login_win:
            login_win.destroy()
    win.protocol("WM_DELETE_WINDOW", on_exit)


def try_login():
    global user_entry, pass_entry

    if user_entry and pass_entry:
        u = user_entry.get()
        p = pass_entry.get()

        if auth_manager.verify_credentials(u, p):
            show_game_window(u)
        else:
            messagebox.showerror("Fail", "Wrong username or password")


if __name__ == "__main__":
    login_win = tk.Tk()
    login_win.title("Login")
    login_win.geometry("300x150")

    tk.Label(login_win, text="Username:").pack()
    user_entry = tk.Entry(login_win)
    user_entry.pack()

    tk.Label(login_win, text="Password:").pack()
    pass_entry = tk.Entry(login_win, show="*")
    pass_entry.pack()

    tk.Button(login_win, text="Login", command=try_login).pack(pady=20)

    login_win.mainloop()
