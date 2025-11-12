# --- Acknowledgement ---
# The base structure for this application (Tkinter windows, API connection, event handling, and image loading) was by me. Some instances like API checking was further assisted with the help of AI.

import requests
import tkinter as tk
from tkinter import messagebox
import io
from PIL import ImageTk, Image

# Virtual Identity
USERS = {
    "student": "pass123",
    "tutor": "banana"
}

# API
API_URL = "https://marcconrad.com/uob/banana/api.php"

# Global variables
current_solution = None
solution_entry = None

# --- API Function (Interoperability) ---


def fetch_new_puzzle(puzzle_label):

    # updating the  global variable
    global current_solution

    try:
        response = requests.get(API_URL)  # getting JSON from the API

        if response.status_code == 200:
            data = response.json()
            image_url_text = data['question']

            # saving solution as a string for checking later
            current_solution = str(data['solution'])

            # getting the  image from the  url
            image_response = requests.get(image_url_text)

            if image_response.status_code == 200:
                # reading and displaying the image
                image_data = image_response.content
                image_file = io.BytesIO(image_data)
                pil_image = Image.open(image_file)
                tk_photo = ImageTk.PhotoImage(pil_image)

                puzzle_label.config(text="", image=tk_photo)
                puzzle_label.image = tk_photo

            else:
                messagebox.showerror(
                    "Image Error", "Could not download the puzzle image.")

        else:
            messagebox.showerror(
                "API Error", f"Could not fetch puzzle. Status code: {response.status_code}")

    except requests.exceptions.RequestException as e:
        messagebox.showerror("Network Error", f"A network error occurred: {e}")

# --- NEW: Function to check the user's answer ---


def check_solution():
    """
    Gets the user's guess and checks it against the stored solution.
    This is an EVENT HANDLER for the 'Check Answer' button.
    """
    global current_solution, solution_entry

    user_guess = solution_entry.get()

    # Check if a puzzle has been loaded
    if current_solution is None:
        messagebox.showerror("Error", "Please get a new puzzle first!")
        return

    # Compare the user's guess to the solution
    if user_guess == current_solution:
        messagebox.showinfo(
            "Correct!", f"Well done! The answer is {current_solution}.")
    else:
        messagebox.showwarning(
            "Incorrect", f"'{user_guess}' is not the right answer. Try again!")
# --- END OF NEW FUNCTION ---

# --- Game Window ---


def open_game_window(username):
    """
    Creates the main game window after login is successful.
    """
    # --- CHANGED: Need to access the global variable ---
    global solution_entry

    game_window = tk.Toplevel(login_window)
    game_window.title("Banana Puzzle Game")
    # --- CHANGED: Made window taller for new widgets ---
    game_window.geometry("600x450")

    welcome_label = tk.Label(
        game_window, text=f"Welcome, {username}!", font=("Arial", 12))
    welcome_label.pack(pady=5)

    puzzle_label = tk.Label(
        game_window, text="Click the button to get a puzzle!")
    puzzle_label.pack(pady=10)

    get_puzzle_button = tk.Button(
        game_window,
        text="Get New Puzzle",
        font=("Arial", 14),
        command=lambda: fetch_new_puzzle(puzzle_label)
    )
    get_puzzle_button.pack(pady=10)

    # --- NEW: A frame to hold the input box and check button ---
    input_frame = tk.Frame(game_window)

    answer_label = tk.Label(
        input_frame, text="Your Answer:", font=("Arial", 12))
    # 'side=tk.LEFT' puts widgets side-by-side
    answer_label.pack(side=tk.LEFT, padx=5)

    # Assign the global Entry widget
    solution_entry = tk.Entry(input_frame, font=("Arial", 12), width=5)
    solution_entry.pack(side=tk.LEFT, padx=5)

    check_button = tk.Button(
        input_frame,
        text="Check Answer",
        font=("Arial", 12),
        command=check_solution  # --- NEW: Links to our new function ---
    )
    check_button.pack(side=tk.LEFT, padx=10)

    input_frame.pack(pady=20)  # Pack the whole frame into the window
    # --- END OF NEW WIDGETS ---

    def on_game_close():
        login_window.destroy()

    game_window.protocol("WM_DELETE_WINDOW", on_game_close)

# --- Login Window (Virtual Identity & Authentication) ---


def login():
    """
    Checks the username and password.
    This is the EVENT HANDLER for the login button.
    """
    username = username_entry.get()
    password = password_entry.get()

    if username in USERS and USERS[username] == password:
        login_window.withdraw()
        open_game_window(username)
    else:
        messagebox.showerror("Login Failed", "Invalid username or password")


# --- Create the main login window (THE ROOT) ---
login_window = tk.Tk()
login_window.title("Login")
login_window.geometry("300x150")

tk.Label(login_window, text="Username:").pack()
username_entry = tk.Entry(login_window)
username_entry.pack()

tk.Label(login_window, text="Password:").pack()
password_entry = tk.Entry(login_window, show="*")
password_entry.pack()

login_button = tk.Button(
    login_window,
    text="Login",
    command=login
)
login_button.pack(pady=20)

login_window.mainloop()
