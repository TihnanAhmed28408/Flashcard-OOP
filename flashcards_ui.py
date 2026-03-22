"""
This code was "written" by a GTA - that used ai to generate.
In general, it "works" but needs an major overhaul. 

Flashcards Project - Tkinter UI
Layout:
    Question
    -> Answer widget (entry / MC / T/F)
    -> Submit Answer
    -> Feedback (Correct / Incorrect)
    -> Review (at the end of the session)
"""

import tkinter as tk
from tkinter import ttk, messagebox
from itertools import cycle

from flashcard import Flashcard
from card_fill_in_blank import FillInTheBlank
from card_multiple_choice import MultipleChoiceCard
from card_true_false import TrueFalseCard
from study_session import StudySession

class FlashcardsApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Flashcards Study Session")
        self.geometry("800x520")
        self.configure(bg="#f4f4fb")
        self.colors = {
            "bg": "#f4f4fb",
            "panel": "#e6eefc",
            "card": "#eef3ff",
            "accent": "#4a90e2",
            "accent_dark": "#2d6fb3",
            "success": "#2f9e44",
            "error": "#d9534f",
            "muted_text": "#555555",
            "text": "#003366",
        }

        self.session: StudySession | None = None
        self.current_card: Flashcard | None = None

        self.mc_choice_var = tk.StringVar(value="")
        self.text_answer_var = tk.StringVar(value="")

        # history per card (for review, including unanswered)
        # card_order: list of cards in the order they were shown
        # card_info[card] = {
        #   "question", "correct_answer", "user_answer", "correct", "answered"
        # }
        self.card_order: list[Flashcard] = []
        self.card_info: dict[Flashcard, dict] = {}

        self.session_finished = False

        # for TF buttons (tk.Button, so we can color them)
        self.btn_true: tk.Button | None = None
        self.btn_false: tk.Button | None = None

        self._build_layout()
        self._start_new_session()

    # ------------------------------------------------------------------
    # UI Layout
    # ------------------------------------------------------------------
    def _build_layout(self):
        style = ttk.Style(self)
        self.option_add("*Font", ("Segoe UI", 12))
        style.theme_use("clam")
        style.configure("Top.TFrame", background=self.colors["panel"])
        style.configure("Main.TFrame", background=self.colors["bg"])
        style.configure("Card.TFrame", background=self.colors["card"])
        style.configure(
            "Question.TLabel",
            font=("Segoe UI", 21, "bold"),
            foreground=self.colors["text"],
            background=self.colors["card"],
            padding=8,
        )
        style.configure(
            "Status.TLabel",
            foreground=self.colors["accent_dark"],
            background=self.colors["panel"],
        )
        style.configure(
            "Feedback.TLabel",
            font=("Segoe UI", 12, "bold"),
            foreground=self.colors["accent_dark"],
            background=self.colors["bg"],
        )
        style.configure(
            "Accent.TButton",
            background=self.colors["accent"],
            foreground="white",
            padding=6,
        )
        style.map(
            "Accent.TButton",
            background=[("active", self.colors["accent_dark"])],
        )
        style.configure(
            "Choice.TRadiobutton",
            background=self.colors["card"],
            foreground=self.colors["text"],
            font=("Segoe UI", 12),
        )
        style.configure(
            "Hint.TLabel",
            background=self.colors["card"],
            foreground=self.colors["muted_text"],
        )
        style.configure(
            "Answer.TEntry",
            fieldbackground="#f7fbff",
            bordercolor=self.colors["accent"],
        )

        # Top bar
        top = ttk.Frame(self, padding=10, style="Top.TFrame")
        top.pack(fill="x")
        self.lbl_status = ttk.Label(top, text="Status", style="Status.TLabel")
        self.lbl_status.pack(side="left")

        ttk.Button(
            top,
            text="New Session",
            style="Accent.TButton",
            command=self._start_new_session,
        ).pack(side="right")
        ttk.Button(
            top,
            text="Next Card",
            style="Accent.TButton",
            command=self._next_card,
        ).pack(side="right", padx=5)

        # Main area
        main = ttk.Frame(self, padding=10, style="Main.TFrame")
        main.pack(fill="both", expand=True)
        self.main = main

        # 1) Question
        question_box = ttk.Frame(main, padding=4, style="Card.TFrame")
        question_box.pack(anchor="w", fill="x", pady=(0, 10))
        self.lbl_question = ttk.Label(
            question_box,
            text="Question here",
            wraplength=700,
            style="Question.TLabel",
        )
        self.lbl_question.pack(anchor="w", fill="x")
        # ensure the question font always uses the larger size even if theme defaults shift
        self.lbl_question.configure(font=("Segoe UI", 21, "bold"))

        # 2) Answer container
        self.answer_container = ttk.Frame(main, style="Main.TFrame")
        self.answer_container.pack(anchor="w", fill="x", pady=(0, 5))

        self.frame_mc = ttk.Frame(self.answer_container, style="Card.TFrame")      # MC
        self.frame_tf = ttk.Frame(self.answer_container, style="Card.TFrame")      # T/F
        self.frame_entry = ttk.Frame(self.answer_container, style="Card.TFrame")   # text

        ttk.Label(self.frame_entry, text="Your answer:", style="Hint.TLabel").pack(side="left")
        self.entry_answer = ttk.Entry(
            self.frame_entry,
            textvariable=self.text_answer_var,
            width=40,
            style="Answer.TEntry",
        )
        self.entry_answer.pack(side="left", padx=5)

        # 3) Submit button
        self.btn_submit = ttk.Button(
            main,
            text="Submit Answer",
            style="Accent.TButton",
            command=self._submit_answer,
        )
        self.btn_submit.pack(anchor="w", pady=(5, 5))

        # 4) Feedback
        self.lbl_feedback = ttk.Label(main, text="", style="Feedback.TLabel")
        self.lbl_feedback.pack(anchor="w", pady=(5, 5))

        # 5) Review box (only at end)
        self.review_box = tk.Text(
            main,
            wrap="word",
            height=12,
            bg="#fdf7ff",
            fg=self.colors["text"],
            relief="flat",
            highlightthickness=1,
            highlightbackground=self.colors["accent"],
        )

    # ------------------------------------------------------------------
    def _start_new_session(self):
        self.session = StudySession()
        self.cards = cycle(self.session.cards)
        self.current_card = self.session.cards[0]
        self.session_finished = False

        # reset review structures
        self.card_order = []
        self.card_info = {}

        self.review_box.pack_forget()
        self.review_box.config(state="normal")
        self.review_box.delete("1.0", "end")

        # ensure answer container & submit & feedback are visible again
        if not self.answer_container.winfo_ismapped():
            self.answer_container.pack(anchor="w", fill="x", pady=(0, 5))
        if not self.btn_submit.winfo_ismapped():
            self.btn_submit.pack(anchor="w", pady=(5, 5))
        if not self.lbl_feedback.winfo_ismapped():
            self.lbl_feedback.pack(anchor="w", pady=(5, 5))

        self.lbl_feedback.config(text="", foreground="#000000")
        self._update_status()
        self._next_card()

    def _update_status(self):
        if not self.session:
            return
        total = self.session.total_answered
        correct = self.session.num_correct
        acc = (correct / total) * 100 if (correct + total) else 0.0
        self.lbl_status.config(
            text=f"Answered: {total}   Correct: {correct}   Accuracy: {acc:.1f}%"
        )

    # ------------------------------------------------------------------
    def _clear_answer_widgets(self):
        for w in self.frame_mc.winfo_children():
            w.destroy()
        for w in self.frame_tf.winfo_children():
            w.destroy()

        self.frame_mc.pack_forget()
        self.frame_tf.pack_forget()
        self.frame_entry.pack_forget()

        self.text_answer_var.set("")
        self.mc_choice_var.set("")
        self.btn_true = None
        self.btn_false = None

    def _next_card(self):
        if not self.cards or self.session_finished:
            return

        self._clear_answer_widgets()
        card = next(self.cards)
        self.current_card = card

        if card is None:
            # Session finished
            self.session_finished = True
            self.lbl_question.config(
                text="Session complete - review below:",
                foreground="#800020",
            )
            # hide answer area + submit + feedback so review is emphasized
            self.answer_container.pack_forget()
            self.btn_submit.pack_forget()
            self.lbl_feedback.pack_forget()
            self._show_review()
            return

        # record card in order if first time seen
        if card not in self.card_info:
            self.card_order.append(card)
            self.card_info[card] = {
                "question": card.question,
                "correct_answer": card.answer,
                "user_answer": None,
                "correct": False,
                "answered": False,
            }

        self.lbl_question.config(text=card.question, foreground=self.colors["text"])
        self.btn_submit.config(state="normal")
        self.lbl_feedback.config(text="", foreground="#000000")

        # Show appropriate answer widget
        # this does not work because isinstance allows for subclass equivalence
        #  TFcard is a subclass of MCC
        if isinstance(card, MultipleChoiceCard):
            self._show_mc(card)
        elif isinstance(card, TrueFalseCard):
            self._show_tf()
        else:
            self.frame_entry.pack(anchor="w", pady=(0, 5))

    def _show_mc(self, card: MultipleChoiceCard):
        self.frame_mc.pack(anchor="w", pady=(0, 5))
        for k, v in card.options.items():
            # letter = chr(ord("A") + i)
            ttk.Radiobutton(
                self.frame_mc,
                text=f"{k}. {v}",
                value=k,
                variable=self.mc_choice_var,
                style="Choice.TRadiobutton",
            ).pack(anchor="w")

    def _show_tf(self):
        self.frame_tf.pack(anchor="w", pady=(0, 5))
        neutral_bg = "#e8f0ff"
        # use tk.Button so we can change background color clearly
        self.btn_true = tk.Button(
            self.frame_tf,
            text="True",
            width=10,
            bg=neutral_bg,
            relief="raised",
            command=lambda: self._select_tf("true"),
        )
        self.btn_true.pack(side="left", padx=5)

        self.btn_false = tk.Button(
            self.frame_tf,
            text="False",
            width=10,
            bg=neutral_bg,
            relief="raised",
            command=lambda: self._select_tf("false"),
        )
        self.btn_false.pack(side="left", padx=5)

    def _select_tf(self, v: str):
        """Select True/False visually and store the answer (requires Submit)."""
        self.text_answer_var.set(v)

        if self.btn_true and self.btn_false:
            if v == "true":
                self.btn_true.config(
                    bg=self.colors["accent"], fg="white", relief="sunken"
                )
                self.btn_false.config(
                    bg="#e8f0ff", fg="black", relief="raised"
                )
            else:
                self.btn_false.config(
                    bg=self.colors["error"], fg="white", relief="sunken"
                )
                self.btn_true.config(
                    bg="#e8f0ff", fg="black", relief="raised"
                )

    # ------------------------------------------------------------------
    def _submit_answer(self):
        if not self.current_card or not self.session:
            return

        # Determine response
        if isinstance(self.current_card, MultipleChoiceCard):
            ans = self.mc_choice_var.get()
            if not ans:
                messagebox.showinfo("No answer", "Please select an option.")
                return
        else:
            ans = self.text_answer_var.get().strip()
            if not ans:
                messagebox.showinfo(
                    "No answer",
                    "Please enter an answer or click True/False.",
                )
                return

        # correct = self.session.ask_one(self.current_card, ans)
        correct = self.current_card.check_answer(ans)

        # update per-card info
        info = self.card_info.get(self.current_card)
        if info is not None:
            info["user_answer"] = ans
            info["correct"] = correct
            info["answered"] = True

        if correct:
            self.lbl_feedback.config(
                text="Correct!", foreground=self.colors["success"]
            )
            self.session.num_correct += 1
        else:
            self.lbl_feedback.config(
                text=f"Incorrect. Correct answer: {self.current_card.answer}",
                foreground=self.colors["error"],
            )
        self.session.total_answered += 1
            

        self._update_status()
        # here is the auto advance
        # self.after(3000, self._next_card)  # next card after 3 seconds

    # ------------------------------------------------------------------
    def _show_review(self):
        """Show review text (all cards, including unanswered)."""
        if not self.card_order:
            return

        self.review_box.config(state="normal")
        self.review_box.delete("1.0", "end")

        for i, card in enumerate(self.card_order, start=1):
            info = self.card_info[card]
            if info["answered"]:
                status = "Correct" if info["correct"] else "Incorrect"
                tag = "ok" if info["correct"] else "bad"
                ua = info["user_answer"]
            else:
                status = "Not answered"
                tag = "na"
                ua = "(no answer)"

            self.review_box.insert(
                "end",
                f"Card {i}:\n"
                f"  Question: {info['question']}\n"
                f"  Your answer: {ua}\n"
                f"  Correct answer: {info['correct_answer']}\n"
                f"  Result: ",
            )
            start = self.review_box.index("insert")
            self.review_box.insert("end", f"{status}\n\n")
            end = self.review_box.index("insert")
            self.review_box.tag_add(tag, start, end)

        self.review_box.tag_config("ok", foreground=self.colors["success"])
        self.review_box.tag_config("bad", foreground=self.colors["error"])
        self.review_box.tag_config("na", foreground="#888888")
        self.review_box.config(state="disabled")

        # show review text
        self.review_box.pack(fill="both", expand=True, pady=(5, 0))


def main():
    app = FlashcardsApp()
    app.mainloop()


if __name__ == "__main__":
    main()
