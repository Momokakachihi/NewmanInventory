import os
import socket
import sqlite3
import threading
import tkinter as tk
import webbrowser
from pathlib import Path
from tkinter import messagebox

from werkzeug.serving import make_server

from web_app import app, get_connection


LOCAL_URL = "http://127.0.0.1:5000/"


def main():
    window = tk.Tk()
    window.title("Newman Inventory")
    window.resizable(False, False)
    window.withdraw()

    try:
        data_dir = Path(os.environ["LOCALAPPDATA"]) / "NewmanInventory"
        data_dir.mkdir(parents=True, exist_ok=True)
        os.environ["NEWMAN_DATABASE_PATH"] = str(data_dir / "inventory.db")
        connection = get_connection()
        connection.close()
    except (KeyError, OSError, sqlite3.Error) as error:
        messagebox.showerror("Newman Inventory", f"Could not open the database:\n{error}")
        window.destroy()
        return

    try:
        server = make_server("0.0.0.0", 5000, app, threaded=True)
    except SystemExit:
        messagebox.showerror(
            "Newman Inventory",
            "Could not start the server on port 5000. Check whether another app is already using it.",
        )
        window.destroy()
        return

    threading.Thread(target=server.serve_forever, daemon=True).start()

    def open_browser():
        try:
            if not webbrowser.open(LOCAL_URL):
                messagebox.showwarning("Newman Inventory", f"Open this address in your browser:\n{LOCAL_URL}")
        except webbrowser.Error as error:
            messagebox.showwarning("Newman Inventory", f"Could not open the browser: {error}\n\nOpen {LOCAL_URL} manually.")

    def close_app():
        server.shutdown()
        server.server_close()
        window.destroy()

    window.protocol("WM_DELETE_WINDOW", close_app)
    tk.Label(window, text="Newman Inventory is running.", font=("Arial", 13, "bold")).pack(padx=24, pady=(20, 8))
    tk.Label(window, text="Keep this window open while using the app.").pack(padx=24)
    tk.Label(window, text=f"Other laptops can try: http://{socket.gethostname()}:5000").pack(padx=24, pady=8)
    tk.Button(window, text="Open Inventory", command=open_browser).pack(pady=(0, 20))
    window.deiconify()
    window.after(100, open_browser)
    window.mainloop()


if __name__ == "__main__":
    main()
