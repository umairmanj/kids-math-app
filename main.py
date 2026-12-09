import random
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.spinner import Spinner


class KidsMathGame(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=20, spacing=15, **kwargs)
        self.score = 0
        self.correct_answer = None
        self.table_num = 2
        self.table_step = 1

        # Top mode bar
        top_bar = BoxLayout(size_hint_y=None, height=60, spacing=10)
        quiz_btn = Button(text="Quiz Mode", font_size="20sp")
        quiz_btn.bind(on_press=self.start_quiz_mode)

        tables_btn = Button(text="Tables Mode", font_size="20sp")
        tables_btn.bind(on_press=self.start_tables_mode)

        self.score_label = Label(text="Stars: 0", font_size="22sp", size_hint_x=0.6)
        top_bar.add_widget(quiz_btn)
        top_bar.add_widget(tables_btn)
        top_bar.add_widget(self.score_label)
        self.add_widget(top_bar)

        # Table selector (used in Tables Mode)
        self.table_spinner = Spinner(
            text="Table of 2",
            values=[f"Table of {i}" for i in range(1, 13)],
            size_hint_y=None,
            height=55,
            font_size="20sp",
        )
        self.table_spinner.bind(text=self.on_table_select)
        self.add_widget(self.table_spinner)

        # Main question / table display
        self.question_label = Label(
            text="Tap Quiz Mode or Tables Mode!",
            font_size="34sp",
            halign="center",
            valign="middle",
        )
        self.question_label.bind(size=self.question_label.setter("text_size"))
        self.add_widget(self.question_label)

        # Feedback banner
        self.feedback_label = Label(
            text="", font_size="24sp", size_hint_y=None, height=50
        )
        self.add_widget(self.feedback_label)

        # Answer buttons grid (Quiz Mode)
        self.choices_grid = GridLayout(cols=2, spacing=15, size_hint_y=0.45)
        self.choice_buttons = []
        for _ in range(4):
            btn = Button(text="", font_size="28sp")
            btn.bind(on_press=self.check_answer)
            self.choice_buttons.append(btn)
            self.choices_grid.add_widget(btn)
        self.add_widget(self.choices_grid)

        # Next button (Tables Mode)
        self.next_table_btn = Button(
            text="Next Multiplication ->",
            font_size="24sp",
            size_hint_y=None,
            height=70,
        )
        self.next_table_btn.bind(on_press=self.show_next_table_row)
        self.add_widget(self.next_table_btn)

        self.start_quiz_mode(None)

    def start_quiz_mode(self, _instance):
        self.choices_grid.opacity = 1
        self.choices_grid.disabled = False
        self.next_table_btn.opacity = 0
        self.next_table_btn.disabled = True
        self.feedback_label.text = ""
        self.next_question()

    def next_question(self):
        mode = random.choice(["add", "mul"])
        if mode == "add":
            a = random.randint(1, 15)
            b = random.randint(1, 15)
            self.question_label.text = f"{a} + {b} = ?"
            self.correct_answer = a + b
        else:
            a = random.randint(2, 10)
            b = random.randint(1, 10)
            self.question_label.text = f"{a} x {b} = ?"
            self.correct_answer = a * b

        options = {self.correct_answer}
        while len(options) < 4:
            offset = random.choice([-3, -2, -1, 1, 2, 3, 5, 10])
            candidate = self.correct_answer + offset
            if candidate > 0:
                options.add(candidate)

        shuffled = list(options)
        random.shuffle(shuffled)
        for btn, val in zip(self.choice_buttons, shuffled):
            btn.text = str(val)

    def check_answer(self, instance):
        if not instance.text:
            return
        chosen = int(instance.text)
        if chosen == self.correct_answer:
            self.score += 1
            self.score_label.text = f"Stars: {self.score}"
            self.feedback_label.text = "Great job!"
            self.next_question()
        else:
            self.feedback_label.text = "Try again!"

    def start_tables_mode(self, _instance):
        self.choices_grid.opacity = 0
        self.choices_grid.disabled = True
        self.next_table_btn.opacity = 1
        self.next_table_btn.disabled = False
        self.table_step = 1
        self.feedback_label.text = ""
        self.render_table_row()

    def on_table_select(self, _spinner, text):
        self.table_num = int(text.split()[-1])
        self.table_step = 1
        self.render_table_row()

    def render_table_row(self):
        result = self.table_num * self.table_step
        self.question_label.text = f"{self.table_num} x {self.table_step} = {result}"

    def show_next_table_row(self, _instance):
        self.table_step += 1
        if self.table_step > 12:
            self.table_step = 1
        self.render_table_row()


class KidsMathApp(App):
    kv_directory = ""

    def build(self):
        return KidsMathGame()


if __name__ == "__main__":
    KidsMathApp().run()