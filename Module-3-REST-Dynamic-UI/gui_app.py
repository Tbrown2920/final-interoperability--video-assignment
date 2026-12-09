# app.py
import tkinter as tk
from tkinter import ttk, messagebox
import json
import urllib.request

API_URL = "http://localhost:5000/submit"

root = tk.Tk()
root.title("Mini Form App")

# ---------- FORM VARIABLES ----------
name_var = tk.StringVar()
email_var = tk.StringVar()
age_var = tk.IntVar(value=0)
newsletter = tk.BooleanVar()

# ---------- LAYOUT ----------
frame = ttk.Frame(root, padding="10")
frame.grid(row=0, column=0, sticky=(tk.W, tk.E))

# Name
ttk.Label(frame, text="Name:").grid(column=0, row=0, sticky=tk.W)
name_entry = ttk.Entry(frame, width=30, textvariable=name_var)
name_entry.grid(column=1, row=0)

# Email
ttk.Label(frame, text="Email:").grid(column=0, row=1, sticky=tk.W)
email_entry = ttk.Entry(frame, width=30, textvariable=email_var)
email_entry.grid(column=1, row=1)

# Age
ttk.Label(frame, text="Age:").grid(column=0, row=2, sticky=tk.W)
age_spinbox = ttk.Spinbox(frame, from_=0, to=120, textvariable=age_var, width=5)
age_spinbox.grid(column=1, row=2, sticky=tk.W)

# Newsletter checkbox
newsletter_cb = ttk.Checkbutton(
    frame, text="Subscribe to newsletter", variable=newsletter
)
newsletter_cb.grid(columnspan=2, row=3, sticky=tk.W)


# ---------- LOGIC / VALIDATION ----------
def validate() -> bool:
  """Return True if all fields are valid; otherwise show an error."""
  if not name_var.get().strip():
    messagebox.showerror("Validation Error", "Name cannot be empty.")
    return False

  email = email_var.get().strip()
  if not email or "@" not in email:
    messagebox.showerror("Validation Error", "Enter a valid email address.")
    return False

  age = age_var.get()
  if age < 0 or age > 120:
    messagebox.showerror(
        "Validation Error", "Age must be between 0 and 120."
    )
    return False

  return True


def collect_data() -> dict:
  """Return a dictionary that represents the form."""
  return {
      "name": name_var.get().strip(),
      "email": email_var.get().strip(),
      "age": age_var.get(),
      "newsletter": newsletter.get(),
  }


def submit_form() -> None:
  """Validate, serialize data to JSON, and POST to Flask server."""
  if not validate():
    return

  payload = collect_data()
  json_data = json.dumps(payload).encode("utf-8")

  req = urllib.request.Request(
      API_URL, data=json_data, headers={"Content-Type": "application/json"}
  )

  try:
    with urllib.request.urlopen(req) as response:
      resp_body = response.read().decode("utf-8")
      result = json.loads(resp_body)
      messagebox.showinfo(
          "Success", f"Server response:\n{result.get('status', 'OK')}"
      )
  except urllib.error.HTTPError as e:
    messagebox.showerror("HTTP Error", f"Server returned error code: {e.code}")
  except urllib.error.URLError:
    messagebox.showerror(
        "Connection Error",
        f"Could not reach the API at {API_URL}.\nIs api.py running?",
    )


# Submit button layout
submit_btn = ttk.Button(frame, text="Submit", command=submit_form)
submit_btn.grid(row=4, columnspan=2, pady=(10, 0))

# Start the Tkinter visual window loop
root.mainloop()
