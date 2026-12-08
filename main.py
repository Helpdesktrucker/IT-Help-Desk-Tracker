import os
import json

from kivy.app import App
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner
from kivy.uix.popup import Popup
from kivy.core.window import Window
from kivy.utils import get_color_from_hex


Window.clearcolor = get_color_from_hex("#F1F5F9")


class HelpDeskApp(App):

    def build(self):
        self.title = "IT Help Desk Tracker"

        self.tickets = []
        self.load_tickets()

        main = BoxLayout(
            orientation="vertical",
            padding=dp(12),
            spacing=dp(10)
        )

        # Header
        header = Label(
            text="[b]IT HELP DESK[/b]\nTicket Tracker",
            markup=True,
            font_size=dp(24),
            color=get_color_from_hex("#FFFFFF"),
            size_hint_y=None,
            height=dp(85)
        )

        header_canvas = BoxLayout(size_hint_y=None, height=dp(85))
        with header_canvas.canvas.before:
            from kivy.graphics import Color, Rectangle
            Color(*get_color_from_hex("#1E3A8A"))
            self.header_bg = Rectangle(
                pos=header_canvas.pos,
                size=header_canvas.size
            )

        header_canvas.bind(
            pos=lambda obj, value: setattr(
                self.header_bg, "pos", value
            ),
            size=lambda obj, value: setattr(
                self.header_bg, "size", value
            )
        )

        header_canvas.add_widget(header)
        main.add_widget(header_canvas)

        # Dashboard
        self.stats = Label(
            text="Total: 0    Open: 0    Resolved: 0",
            color=get_color_from_hex("#1E293B"),
            size_hint_y=None,
            height=dp(35)
        )
        main.add_widget(self.stats)

        # Form
        form = BoxLayout(
            orientation="vertical",
            spacing=dp(8),
            size_hint_y=None,
            height=dp(235)
        )

        self.name_input = TextInput(
            hint_text="Enter user name",
            multiline=False,
            size_hint_y=None,
            height=dp(45)
        )

        self.problem_input = TextInput(
            hint_text="Describe the computer problem",
            size_hint_y=None,
            height=dp(65)
        )

        self.urgency_input = Spinner(
            text="Select Urgency",
            values=("Low", "Medium", "High", "Critical"),
            size_hint_y=None,
            height=dp(45)
        )

        add_button = Button(
            text="+ ADD TICKET",
            background_color=get_color_from_hex("#2563EB"),
            size_hint_y=None,
            height=dp(45)
        )
        add_button.bind(on_press=self.add_ticket)

        form.add_widget(self.name_input)
        form.add_widget(self.problem_input)
        form.add_widget(self.urgency_input)
        form.add_widget(add_button)

        main.add_widget(form)

        # Ticket list
        title = Label(
            text="[b]TICKET RECORDS[/b]",
            markup=True,
            color=get_color_from_hex("#1E293B"),
            size_hint_y=None,
            height=dp(35)
        )
        main.add_widget(title)

        scroll = ScrollView()

        self.ticket_list = GridLayout(
            cols=1,
            spacing=dp(8),
            size_hint_y=None,
            padding=dp(4)
        )
        self.ticket_list.bind(
            minimum_height=self.ticket_list.setter("height")
        )

        scroll.add_widget(self.ticket_list)
        main.add_widget(scroll)

        self.refresh_tickets()

        return main

    def load_tickets(self):
        path = os.path.join(
            self.user_data_dir, "tickets.json"
        )

        if os.path.exists(path):
            try:
                with open(path, "r") as file:
                    self.tickets = json.load(file)
            except (json.JSONDecodeError, OSError):
                self.tickets = []

    def save_tickets(self):
        path = os.path.join(
            self.user_data_dir, "tickets.json"
        )

        with open(path, "w") as file:
            json.dump(self.tickets, file, indent=4)

    def add_ticket(self, instance):
        name = self.name_input.text.strip()
        problem = self.problem_input.text.strip()
        urgency = self.urgency_input.text

        if not name or not problem or urgency == "Select Urgency":
            self.show_message(
                "Please complete all fields."
            )
            return

        next_id = max(
            (ticket["id"] for ticket in self.tickets),
            default=0
        ) + 1

        ticket = {
            "id": next_id,
            "name": name,
            "problem": problem,
            "urgency": urgency,
            "status": "Open"
        }

        self.tickets.append(ticket)
        self.save_tickets()

        self.name_input.text = ""
        self.problem_input.text = ""
        self.urgency_input.text = "Select Urgency"

        self.refresh_tickets()
        self.show_message("Ticket added successfully!")

    def refresh_tickets(self):
        self.ticket_list.clear_widgets()

        total = len(self.tickets)
        opened = sum(
            t["status"] == "Open" for t in self.tickets
        )
        resolved = sum(
            t["status"] == "Resolved" for t in self.tickets
        )

        self.stats.text = (
            f"Total: {total}    Open: {opened}    "
            f"Resolved: {resolved}"
        )

        for ticket in self.tickets:
            card = BoxLayout(
                orientation="vertical",
                padding=dp(10),
                spacing=dp(6),
                size_hint_y=None,
                height=dp(190)
            )

            with card.canvas.before:
                from kivy.graphics import Color, RoundedRectangle
                Color(*get_color_from_hex("#FFFFFF"))
                card.bg = RoundedRectangle(
                    pos=card.pos,
                    size=card.size,
                    radius=[dp(10)]
                )

            card.bind(
                pos=lambda obj, value: setattr(
                    obj.bg, "pos", value
                ),
                size=lambda obj, value: setattr(
                    obj.bg, "size", value
                )
            )

            info = Label(
                text=(
                    f"[b]Ticket #{ticket['id']} - "
                    f"{ticket['name']}[/b]\n"
                    f"Problem: {ticket['problem']}\n"
                    f"Urgency: {ticket['urgency']}\n"
                    f"Status: {ticket['status']}"
                ),
                markup=True,
                color=get_color_from_hex("#1E293B"),
                halign="left",
                valign="middle"
            )
            info.bind(
                size=lambda obj, value: setattr(
                    obj, "text_size", value
                )
            )

            card.add_widget(info)

            controls = BoxLayout(
                size_hint_y=None,
                height=dp(42),
                spacing=dp(8)
            )

            status = Spinner(
                text=ticket["status"],
                values=("Open", "In Progress", "Resolved")
            )

            status.bind(
                text=lambda spinner, value, tid=ticket["id"]:
                    self.change_status(tid, value)
            )

            delete = Button(
                text="DELETE",
                background_color=get_color_from_hex("#DC2626")
            )
            delete.bind(
                on_press=lambda btn, tid=ticket["id"]:
                    self.delete_ticket(tid)
            )

            controls.add_widget(status)
            controls.add_widget(delete)

            card.add_widget(controls)
            self.ticket_list.add_widget(card)

    def change_status(self, ticket_id, new_status):
        for ticket in self.tickets:
            if ticket["id"] == ticket_id:
                ticket["status"] = new_status
                break

        self.save_tickets()
        self.refresh_tickets()

    def delete_ticket(self, ticket_id):
        self.tickets = [
            t for t in self.tickets
            if t["id"] != ticket_id
        ]

        self.save_tickets()
        self.refresh_tickets()

    def show_message(self, message):
        popup = Popup(
            title="IT Help Desk",
            content=Label(text=message),
            size_hint=(0.8, 0.3)
        )
        popup.open()


if __name__ == "__main__":
    HelpDeskApp().run()
