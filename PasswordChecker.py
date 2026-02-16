import customtkinter as ctk
import hashlib
import requests
import math
import threading


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class PasswordStrengthChecker:
    def __init__(self, root):
        self.root = root
        self.root.title("🔐 Advanced Password Checker")
        self.root.geometry("500x650")
        self.root.resizable(False, False)

        self.frame = ctk.CTkFrame(root, corner_radius=15)
        self.frame.pack(padx=20, pady=20, fill="both", expand=True)

        self.title_label = ctk.CTkLabel(
            self.frame,
            text="Password Strength Analyzer",
            font=("Segoe UI", 22, "bold")
        )
        self.title_label.pack(pady=15)

        self.password_entry = ctk.CTkEntry(
            self.frame,
            placeholder_text="Enter your password",
            show="*",
            width=350,
            height=40,
            font=("Segoe UI", 14)
        )
        self.password_entry.pack(pady=10)
        self.password_entry.bind("<KeyRelease>", self.check_strength)

        self.show_var = ctk.BooleanVar()
        self.show_checkbox = ctk.CTkCheckBox(
            self.frame,
            text="Show Password",
            variable=self.show_var,
            command=self.toggle_password
        )
        self.show_checkbox.pack(pady=5)

        # Strength Label
        self.strength_label = ctk.CTkLabel(
            self.frame,
            text="Strength: N/A",
            font=("Segoe UI", 16, "bold")
        )
        self.strength_label.pack(pady=10)

        # Progress Bar
        self.progress = ctk.CTkProgressBar(
            self.frame,
            width=350,
            height=15,
            corner_radius=10
        )
        self.progress.set(0)
        self.progress.pack(pady=5)

        # Entropy Label
        self.entropy_label = ctk.CTkLabel(
            self.frame,
            text="Entropy: 0 bits",
            font=("Segoe UI", 12)
        )
        self.entropy_label.pack(pady=5)

        # Criteria Section
        self.criteria_frame = ctk.CTkFrame(self.frame, corner_radius=10)
        self.criteria_frame.pack(pady=15, padx=20, fill="x")

        self.criteria = {
            "At least 8 characters": lambda p: len(p) >= 8,
            "Uppercase letter": lambda p: any(c.isupper() for c in p),
            "Lowercase letter": lambda p: any(c.islower() for c in p),
            "Digit": lambda p: any(c.isdigit() for c in p),
            "Special character": lambda p: any(
                c in "!@#$%^&*()-_=+[]{}|;:'\",.<>?/`~" for c in p),
        }

        self.criteria_labels = {}
        for text in self.criteria:
            lbl = ctk.CTkLabel(self.criteria_frame, text=f"❌ {text}")
            lbl.pack(anchor="w", padx=10, pady=3)
            self.criteria_labels[text] = lbl

        # Buttons
        self.hibp_button = ctk.CTkButton(
            self.frame,
            text="Check Have I Been Pwned",
            command=self.run_hibp_thread,
            width=250,
            height=40,
            corner_radius=20
        )
        self.hibp_button.pack(pady=10)

        self.hibp_label = ctk.CTkLabel(
            self.frame,
            text="HIBP Result: N/A",
            font=("Segoe UI", 14)
        )
        self.hibp_label.pack(pady=5)

        self.reset_button = ctk.CTkButton(
            self.frame,
            text="Reset",
            fg_color="gray",
            command=self.reset_fields,
            width=150,
            corner_radius=20
        )
        self.reset_button.pack(pady=10)

    # -------------------------
    # Toggle Password
    # -------------------------
    def toggle_password(self):
        if self.show_var.get():
            self.password_entry.configure(show="")
        else:
            self.password_entry.configure(show="*")

    # -------------------------
    # Entropy
    # -------------------------
    def calculate_entropy(self, password):
        charset = 0
        if any(c.islower() for c in password):
            charset += 26
        if any(c.isupper() for c in password):
            charset += 26
        if any(c.isdigit() for c in password):
            charset += 10
        if any(c in "!@#$%^&*()-_=+[]{}|;:'\",.<>?/`~" for c in password):
            charset += 32
        if charset == 0:
            return 0
        return round(len(password) * math.log2(charset), 2)

    # -------------------------
    # Strength Check
    # -------------------------
    def check_strength(self, event=None):
        password = self.password_entry.get()
        passed = 0

        for text, check in self.criteria.items():
            if check(password):
                self.criteria_labels[text].configure(text=f"✅ {text}")
                passed += 1
            else:
                self.criteria_labels[text].configure(text=f"❌ {text}")

        entropy = self.calculate_entropy(password)
        self.entropy_label.configure(text=f"Entropy: {entropy} bits")

        progress_value = passed / 5
        self.progress.set(progress_value)

        if entropy > 60:
            self.strength_label.configure(text="Strength: Strong 💪", text_color="green")
        elif entropy > 40:
            self.strength_label.configure(text="Strength: Medium ⚠", text_color="orange")
        else:
            self.strength_label.configure(text="Strength: Weak ❌", text_color="red")

    # -------------------------
    # HIBP Thread
    # -------------------------
    def run_hibp_thread(self):
        threading.Thread(target=self.check_hibp, daemon=True).start()

    def check_hibp(self):
        password = self.password_entry.get()
        if not password:
            self.hibp_label.configure(text="Please enter password", text_color="red")
            return

        sha1 = hashlib.sha1(password.encode()).hexdigest().upper()
        prefix, suffix = sha1[:5], sha1[5:]

        try:
            response = requests.get(
                f"https://api.pwnedpasswords.com/range/{prefix}",
                timeout=5
            )

            for line in response.text.splitlines():
                hash_suffix, count = line.split(":")
                if hash_suffix == suffix:
                    self.hibp_label.configure(
                        text=f"Compromised {count} times ❌",
                        text_color="red"
                    )
                    return

            self.hibp_label.configure(
                text="Safe ✅",
                text_color="green"
            )

        except:
            self.hibp_label.configure(text="API Error", text_color="red")

    # -------------------------
    # Reset
    # -------------------------
    def reset_fields(self):
        self.password_entry.delete(0, "end")
        self.progress.set(0)
        self.entropy_label.configure(text="Entropy: 0 bits")
        self.strength_label.configure(text="Strength: N/A", text_color="white")
        self.hibp_label.configure(text="HIBP Result: N/A", text_color="white")

        for text in self.criteria_labels:
            self.criteria_labels[text].configure(text=f"❌ {text}")


if __name__ == "__main__":
    root = ctk.CTk()
    app = PasswordStrengthChecker(root)
    root.mainloop()
