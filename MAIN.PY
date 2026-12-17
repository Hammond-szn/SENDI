"""A simple local mobile-money demo built with Tkinter."""

import tkinter as tk
from tkinter import messagebox
from datetime import datetime


BG = "#F4F6FA"
WHITE = "#F3F5F6"
INK = "#31B023"
MUTED = "#7D899E"
PURPLE = "#0D0545"
PALE_PURPLE = "#F0EEFF"
GREEN = "#6EA62A"
RED = "#770D0D"
LINE = "#E8EBF2"
FONT = "Helvetica"


class SendiApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sendi | Mobile Money")
        self.root.geometry("1220x790")
        self.root.minsize(1000, 680)
        self.root.configure(bg=BG)

        self.balance = 5020.50
        self.balance_visible = True
        self.active_page = "Overview"
        self.transactions = [
            {"name": "Benjamin Hammond", "detail": "Money sent · Today, 10:42 AM", "amount": -85.00, "icon": "BH"},
            {"name": "Alfred Hammond", "detail": "Groceries · Today, 9:18 AM", "amount": -42.75, "icon": "AH"},
            {"name": "Salary payment", "detail": "Money received · Yesterday", "amount": 1250.00, "icon": "SP"},
            {"name": "Daniel Osei", "detail": "Money received · Yesterday", "amount": 120.00, "icon": "DO"},
            {"name": "City Water", "detail": "Bill payment · Nov 22", "amount": -18.40, "icon": "CW"},
        ]

        self.build_layout()
        self.show_page("Overview")

    def frame(self, parent, **options):
        return tk.Frame(parent, bg=options.pop("bg", WHITE), **options)

    def label(self, parent, text, **options):
        style = {
            "bg": options.pop("bg", WHITE),
            "fg": options.pop("fg", INK),
            "font": options.pop("font", (FONT, 10)),
        }
        style.update(options)
        return tk.Label(parent, text=text, **style)

    def card(self, parent, **options):
        return tk.Frame(
            parent,
            bg=WHITE,
            highlightthickness=1,
            highlightbackground=LINE,
            **options,
        )

    def button(self, parent, text, command, primary=True, **options):
        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=PURPLE if primary else WHITE,
            fg=WHITE if primary else INK,
            relief="flat",
            bd=0,
            cursor="hand2",
            padx=17,
            pady=10,
            font=(FONT, 9, "bold"),
            **options,
        )

    def build_layout(self):
        sidebar = self.frame(self.root, bg=WHITE)
        sidebar.pack(side="left", fill="y")
        sidebar.configure(width=225)
        sidebar.pack_propagate(False)

        brand = self.frame(sidebar)
        brand.pack(fill="x", padx=25, pady=(28, 38))
        self.label(brand, "◈", fg=PURPLE, font=(FONT, 23, "bold")).pack(side="left")
        self.label(brand, "sendi", font=(FONT, 23, "bold")).pack(side="left", padx=(8, 0))

        self.label(sidebar, "MENU", bg=WHITE, fg=MUTED, font=(FONT, 8, "bold"), anchor="w").pack(
            fill="x", padx=27, pady=(0, 12)
        )

        self.nav_buttons = {}
        for name, icon in (
            ("Overview", "⌂"),
            ("Transactions", "↔"),
            ("Recipients", "♙"),
            ("Settings", "⚙"),
        ):
            button = tk.Button(
                sidebar,
                text=f"  {icon}    {name}",
                command=lambda page=name: self.show_page(page),
                anchor="w",
                relief="flat",
                bd=0,
                padx=16,
                pady=12,
                cursor="hand2",
                font=(FONT, 10, "bold"),
                bg=WHITE,
                fg=MUTED,
            )
            button.pack(fill="x", padx=14, pady=2)
            self.nav_buttons[name] = button

        demo_card = self.frame(sidebar, bg=PALE_PURPLE)
        demo_card.pack(side="bottom", fill="x", padx=17, pady=20)
        for text, size, extra in (
            ("DEMO ACCOUNT", 8, {"fg": PURPLE, "font": (FONT, 8, "bold")}),
            ("This is a local preview.\nNo real payments are made.", 9, {"fg": MUTED, "justify": "left"}),
        ):
            self.label(demo_card, text, bg=PALE_PURPLE, padx=15, pady=14, **extra).pack(anchor="w")

        self.main = self.frame(self.root, bg=BG)
        self.main.pack(side="left", fill="both", expand=True)

        header = self.frame(self.main, bg=BG)
        header.pack(fill="x", padx=36, pady=(18, 8))
        header.pack_propagate(False)
        header.configure(height=86)
        self.page_title = self.label(header, "", bg=BG, font=(FONT, 22, "bold"))
        self.page_title.pack(side="left")

        profile = self.frame(header, bg=BG)
        profile.pack(side="right")
        self.label(profile, "●", bg=BG, fg=GREEN, font=(FONT, 10)).pack(side="left", padx=(0, 8))
        self.label(profile, "Maya Johnson", bg=BG, font=(FONT, 10, "bold")).pack(side="left")
        self.label(profile, "MJ", bg=PALE_PURPLE, fg=PURPLE, width=4, height=2, font=(FONT, 10, "bold")).pack(
            side="left", padx=(12, 0)
        )

        self.content = self.frame(self.main, bg=BG)
        self.content.pack(fill="both", expand=True, padx=36, pady=(0, 28))

    def show_page(self, page):
        self.active_page = page
        self.page_title.config(text=page)
        for name, button in self.nav_buttons.items():
            selected = name == page
            button.config(bg=PALE_PURPLE if selected else WHITE, fg=PURPLE if selected else MUTED)

        for widget in self.content.winfo_children():
            widget.destroy()

        pages = {
            "Overview": self.show_overview,
            "Transactions": self.show_transactions,
            "Recipients": self.show_recipients,
            "Settings": self.show_settings,
        }
        pages[page]()

    def show_overview(self):
        balance_card = self.card(self.content, padx=26, pady=22)
        balance_card.configure(bg="#EFF2FA")
        balance_card.pack(fill="x")

        top = self.frame(balance_card, bg="#EFF2FA")
        top.pack(fill="x")
        self.label(top, "Available balance", bg="#EFF2FA", fg=MUTED, font=(FONT, 10)).pack(side="left")
        self.label(top, "GHS  •••• 4821", bg="#EFF2FA", fg=MUTED, font=(FONT, 9)).pack(side="right")

        amount_row = self.frame(balance_card, bg="#EFF2FA")
        amount_row.pack(fill="x", pady=(8, 18))
        self.balance_label = self.label(amount_row, self.format_balance(), bg="#EFF2FA", font=(FONT, 29, "bold"))
        self.balance_label.pack(side="left")
        tk.Button(
            amount_row, text="◎", command=self.toggle_balance,
            bg="#EFF2FA", fg=INK, relief="flat", bd=0, cursor="hand2",
            font=(FONT, 13), padx=10,
        ).pack(side="left", padx=12)

        actions = self.frame(balance_card, bg="#EFF2FA")
        actions.pack(anchor="w")
        self.button(actions, "＋  Add money", lambda: self.open_transaction("Add money")).pack(side="left")
        self.button(actions, "↗  Send money", lambda: self.open_transaction("Send money"), False).pack(side="left", padx=10)
        self.button(actions, "▤  Pay a bill", lambda: self.open_transaction("Pay a bill"), False).pack(side="left")

        summary = self.frame(self.content, bg=BG)
        summary.pack(fill="x", pady=18)
        stats = (
            ("Money in", "₵1,370.00", "+12.8% this month", GREEN),
            ("Money out", "₵824.65", "Across 14 payments", INK),
            ("Saved this month", "₵545.35", "Great progress!", PURPLE),
        )
        for index, values in enumerate(stats):
            padx = (0, 8) if index == 0 else (8, 0) if index == 2 else 8
            self.stat_card(summary, *values).pack(side="left", fill="x", expand=True, padx=padx)

        lower = self.frame(self.content, bg=BG)
        lower.pack(fill="both", expand=True)
        activity = self.card(lower, padx=20, pady=17)
        activity.pack(side="left", fill="both", expand=True, padx=(0, 10))

        head = self.frame(activity)
        head.pack(fill="x", pady=(0, 8))
        self.label(head, "Recent activity", font=(FONT, 12, "bold")).pack(side="left")
        tk.Button(
            head, text="See all", command=lambda: self.show_page("Transactions"),
            bg=WHITE, fg=PURPLE, relief="flat", bd=0, cursor="hand2", font=(FONT, 9, "bold"),
        ).pack(side="right")
        self.transaction_list(activity, 4)

        chart = self.card(lower, width=245, padx=18, pady=17)
        chart.pack(side="right", fill="y")
        chart.pack_propagate(False)
        self.label(chart, "Spending overview", font=(FONT, 12, "bold")).pack(anchor="w")
        self.label(chart, "Your weekly activity", fg=MUTED, font=(FONT, 9)).pack(anchor="w", pady=(5, 0))
        self.label(chart, "₵386.40", font=(FONT, 22, "bold")).pack(anchor="w", pady=(15, 0))
        self.label(chart, "spent this week", fg=MUTED, font=(FONT, 9)).pack(anchor="w")

        bars = self.frame(chart)
        bars.pack(fill="x", side="bottom", pady=(20, 2))
        heights = (48, 76, 57, 98, 68, 112, 80)
        days = ("M", "T", "W", "T", "F", "S", "S")
        for index, (height, day) in enumerate(zip(heights, days)):
            column = self.frame(bars)
            column.pack(side="left", fill="y", expand=True, anchor="s")
            tk.Frame(column, bg=PURPLE if index == 5 else "#DCD9F8", height=height, width=17).pack(
                side="bottom", pady=(0, 8)
            )
            self.label(column, day, fg=MUTED, font=(FONT, 8)).pack(side="bottom")

    def stat_card(self, parent, title, amount, note, note_color):
        card = self.card(parent, padx=17, pady=14)
        self.label(card, title, fg=MUTED, font=(FONT, 9)).pack(anchor="w")
        self.label(card, amount, font=(FONT, 18, "bold")).pack(anchor="w", pady=(6, 2))
        self.label(card, note, fg=note_color, font=(FONT, 8, "bold")).pack(anchor="w")
        return card

    def transaction_list(self, parent, limit=None):
        rows = self.transactions if limit is None else self.transactions[:limit]
        for index, transaction in enumerate(rows):
            row = self.frame(parent)
            row.pack(fill="x", pady=8)
            self.label(
                row, transaction["icon"], bg=PALE_PURPLE, fg=PURPLE,
                width=4, height=2, font=(FONT, 8, "bold"),
            ).pack(side="left", padx=(0, 10))

            description = self.frame(row)
            description.pack(side="left", fill="x", expand=True)
            self.label(description, transaction["name"], font=(FONT, 9, "bold")).pack(anchor="w")
            self.label(description, transaction["detail"], fg=MUTED, font=(FONT, 8)).pack(anchor="w", pady=(3, 0))

            amount = transaction["amount"]
            sign = "+" if amount >= 0 else "-"
            self.label(
                row, f"{sign}₵{abs(amount):,.2f}",
                fg=GREEN if amount >= 0 else INK, font=(FONT, 9, "bold"),
            ).pack(side="right")

            if index < len(rows) - 1:
                tk.Frame(parent, bg=LINE, height=1).pack(fill="x")

    def show_transactions(self):
        card = self.card(self.content, padx=22, pady=20)
        card.pack(fill="both", expand=True)
        top = self.frame(card)
        top.pack(fill="x", pady=(0, 15))
        self.label(top, "All transactions", font=(FONT, 13, "bold")).pack(side="left")
        self.label(top, f"{len(self.transactions)} items", fg=MUTED, font=(FONT, 9)).pack(side="left", padx=10)
        self.transaction_list(card)

    def show_recipients(self):
        card = self.card(self.content, padx=22, pady=20)
        card.pack(fill="x")
        self.label(card, "Your recipients", font=(FONT, 13, "bold")).pack(anchor="w")
        self.label(
            card,
            "People you have sent money to will appear here. Start a transfer to add a recipient.",
            fg=MUTED, font=(FONT, 9), wraplength=680, justify="left",
        ).pack(anchor="w", pady=(8, 15))
        self.button(card, "Send money", lambda: self.open_transaction("Send money")).pack(anchor="w")

    def show_settings(self):
        card = self.card(self.content, padx=22, pady=20)
        card.pack(fill="x")
        self.label(card, "Account settings", font=(FONT, 13, "bold")).pack(anchor="w")
        settings = (
            ("Profile", "Maya Johnson · maya@example.com"),
            ("Wallet currency", "GHS (GHS)"),
            ("Security", "Your demo account is protected on this device"),
        )
        for title, detail in settings:
            row = self.frame(card)
            row.pack(fill="x", pady=14)
            self.label(row, title, font=(FONT, 10, "bold")).pack(anchor="w")
            self.label(row, detail, fg=MUTED, font=(FONT, 9)).pack(anchor="w", pady=(4, 0))
            tk.Frame(card, bg=LINE, height=1).pack(fill="x")

    def format_balance(self):
        return f"₵{self.balance:,.2f}" if self.balance_visible else "••••••"

    def toggle_balance(self):
        self.balance_visible = not self.balance_visible
        self.balance_label.config(text=self.format_balance())

    def open_transaction(self, kind):
        dialog = tk.Toplevel(self.root)
        dialog.title(kind)
        dialog.configure(bg=WHITE)
        dialog.resizable(False, False)
        dialog.transient(self.root)
        dialog.grab_set()
        dialog.geometry("410x440")

        self.label(dialog, kind, bg=WHITE, font=(FONT, 18, "bold")).pack(anchor="w", padx=28, pady=(24, 4))
        self.label(
            dialog, "Demo transaction · Nothing is sent to a real wallet",
            bg=WHITE, fg=MUTED, font=(FONT, 8), wraplength=350, justify="left",
        ).pack(anchor="w", padx=28, pady=(0, 18))

        field_labels = {
            "Send money": ("Recipient name", "Phone number", "Amount (GHS)"),
            "Pay a bill": ("Biller", "Account / reference", "Amount (GHS)"),
            "Add money": ("Payment method", "Amount (GHS)"),
        }
        keys = {
            "Send money": ("name", "phone", "amount"),
            "Pay a bill": ("name", "reference", "amount"),
            "Add money": ("name", "amount"),
        }[kind]
        fields = {}
        for label_text, key in zip(field_labels[kind], keys):
            self.label(dialog, label_text, bg=WHITE, fg=INK, font=(FONT, 9, "bold")).pack(
                anchor="w", padx=28, pady=(6, 5)
            )
            entry = tk.Entry(dialog, font=(FONT, 10), relief="solid", bd=1)
            entry.pack(fill="x", padx=28, ipady=8)
            fields[key] = entry

        if kind == "Add money":
            fields["name"].insert(0, "Bank transfer")

        error = self.label(dialog, "", bg=WHITE, fg=RED, font=(FONT, 8), wraplength=350)
        error.pack(anchor="w", padx=28, pady=(10, 0))

        def submit():
            amount_text = fields["amount"].get().strip()
            try:
                amount = float(amount_text)
            except ValueError:
                error.config(text="Enter a valid amount, for example 25.00.")
                return

            required = {key: entry.get().strip() for key, entry in fields.items()}
            if amount <= 0:
                error.config(text="Amount must be greater than zero.")
            elif amount > 100000:
                error.config(text="For this demo, amounts must be ₵100,000 or less.")
            elif kind != "Add money" and amount > self.balance:
                error.config(text="Not enough funds in your demo wallet.")
            elif not required["name"]:
                error.config(text="Please fill in the required details.")
            elif kind == "Send money" and not required["phone"]:
                error.config(text="Enter the recipient's phone number.")
            elif kind == "Pay a bill" and not required["reference"]:
                error.config(text="Enter the bill account or reference.")
            else:
                self.record_transaction(kind, required["name"], amount)
                dialog.destroy()
                messagebox.showinfo(
                    "Demo complete",
                    f"{kind} recorded locally for ₵{amount:,.2f}.\nNo real payment was made.",
                    parent=self.root,
                )

        footer = self.frame(dialog)
        footer.pack(side="bottom", fill="x", padx=28, pady=22)
        tk.Button(
            footer, text="Cancel", command=dialog.destroy,
            bg=WHITE, fg=MUTED, relief="flat", bd=0, cursor="hand2",
            font=(FONT, 9, "bold"), padx=12, pady=10,
        ).pack(side="left")
        self.button(footer, "Confirm demo transaction", submit).pack(side="right")
        fields["amount"].focus_set()

    def record_transaction(self, kind, name, amount):
        is_add = kind == "Add money"
        signed_amount = amount if is_add else -amount
        self.balance += signed_amount
        action = "Money received" if is_add else ("Money sent" if kind == "Send money" else "Bill payment")
        timestamp = datetime.now().strftime("%b %d, %I:%M %p")
        parts = name.split()
        icon = "".join(part[0].upper() for part in parts[:2]) or "SM"

        self.transactions.insert(0, {
            "name": name,
            "detail": f"{action} · {timestamp}",
            "amount": signed_amount,
            "icon": icon,
        })
        self.show_page(self.active_page)


def main():
    root = tk.Tk()
    SendiApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
