import customtkinter as ctk

import database
from theme import BG, TEXT, BTN_TEXT, CARD, HOVER, SELECTED, TIME_SLOTS
from calendar_view import CalendarView


# --------------- THE ENTIRE SCHEDULE WINDOW --------------

""" paidia sorry kourastika gia shmera kai den katafera na to kanw comment kai auto, tha to kanw
    kapoia allh stigmh aurio isws, forgive me :(  
"""

class SchedulePage(ctk.CTkFrame):
    def __init__(self, parent, app):
        super().__init__(parent, fg_color=BG)
        self.app = app


        ctk.CTkButton(self,
                      text="← Back",
                      width=80,
                      text_color=BTN_TEXT,
                      command=lambda: app.show_page("main")).pack(anchor="w", padx=15, pady=15)

        ctk.CTkLabel(self,
                     text="Our schedule",
                     font=("Arial", 25, "bold"),
                     text_color=TEXT).pack(pady=(0, 10))

        

        self.booking_search_frame = ctk.CTkFrame(self,                              # we will pack this down below, when the user signs in the app
                                                   fg_color= "transparent",)


        self.booking_search_entry = ctk.CTkEntry(self.booking_search_frame,
                                                 placeholder_text="Input customer name to see bookings",
                                                 width= 250,)
        self.booking_search_entry.pack(side="left", pady=5)

        self.booking_search_btn = ctk.CTkButton(self.booking_search_frame,
                                                text="Search",
                                                width=80,
                                                text_color=BTN_TEXT,
                                                command= self.search_single_user_booking)
        self.booking_search_btn.pack(side="left", pady=5, padx=(10,0))



        self.calendar = CalendarView(self,
                                     app.bookings,
                                     on_select=self.show_day)
        self.calendar.pack(padx=20)

        info_frame = ctk.CTkFrame(self,
                                  fg_color=CARD,
                                  corner_radius=12)
        info_frame.pack(fill="x", padx=50, pady=15)


        self.date_lbl = ctk.CTkLabel(info_frame,
                                     text="Pick a day to see its classes.",
                                     font=("Arial", 16, "bold"),
                                     text_color=TEXT)
        self.date_lbl.pack(padx=15, pady=(10, 0))


        self.classes_lbl = ctk.CTkLabel(info_frame,
                                        text="",
                                        font=("Arial", 14),
                                        text_color=TEXT,
                                        justify="left",
                                        wraplength=450)
        self.classes_lbl.pack(padx=15, pady=(0, 10))


        # not packed yet: an empty CTkFrame is 200x200, so it only shows up once a day is picked (in show_day)
        self.slots_frame = ctk.CTkFrame(info_frame, fg_color="transparent")
        self.slot_buttons = {}
        self.booked_times = set()
        self.selected_day = None
        self.selected_time = None

        self.button_frame = ctk.CTkFrame(info_frame, fg_color="transparent")
        self.button_frame.pack(pady=(0, 5))

        self.book_button = ctk.CTkButton(
            self.button_frame,
            text="Book selected time",
            width=200,
            text_color=BTN_TEXT,
            state="disabled",
            command=self.book_selected_time,
        )

        self.book_button.pack(side="left", padx=5)


        self.unbook_button = ctk.CTkButton(
            self.button_frame,
            text="Cancel booking",
            width=200,
            text_color=BTN_TEXT,
            state="disabled",
            command=self.cancel_booking,
        )

        self.unbook_button.pack(side="left", padx=5)

        self.booking_message = ctk.CTkLabel(info_frame, text="", text_color=TEXT)
        self.booking_message.pack(padx=10, pady=(0, 8))

        # everything about signing in goes in this frame, so we can hide it all at once when the user is signed in
        self.account_text_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.account_text_frame.pack()

        self.account_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.account_frame.pack()

        ctk.CTkLabel(self.account_text_frame,
                     text="Sign in to book a time.",
                     font=("Arial", 15),
                     text_color=TEXT).pack(side="left", pady=(10, 5), padx=(50,30))

        ctk.CTkButton(self.account_frame,
                      text="Sign up",
                      font=("Arial", 20),
                      text_color=BTN_TEXT,
                      width=200,
                      height=45,
                      command=lambda: app.show_page("signup")).pack(side="left",padx=15)

        


        ctk.CTkLabel(self.account_text_frame,
                    text="Already have an account? Sign in!",
                    font=("Arial", 15),
                    text_color=TEXT).pack(side="right", pady=(10, 5), padx=(15,0))


        ctk.CTkButton(self.account_frame,
                      text="Sign in",
                      font=("Arial", 20),
                      text_color=BTN_TEXT,
                      width=200,
                      height=45,
                      command=lambda: app.show_page("signin")).pack(side="right", padx=15)



    # called every time the schedule page opens
    def refresh_account_buttons(self):
        if self.app.check_signed_in():                                  # if check_signed_in has a value (btw this def comes from assignment.py) then that means a user has signed in! -> Hide the buttons
            self.account_frame.pack_forget()                            # hide the frame
            self.account_text_frame.pack_forget()
            self.booking_search_frame.pack(before=self.calendar)        # show the search bar when the user is signed in onlyyyy
        else:
            self.account_frame.pack()                                   # show it again!
            self.account_text_frame.pack()
            self.booking_search_frame.pack_forget()                     # when the user is not signed in, dont show the search entry


    # to search the bookings for a single user from the ctk entry
    def search_single_user_booking (self):
        username = self.booking_search_entry.get()
        if not username:                                                # aka the entry box is empty
            return
        username_bookings_wowza = database.get_bookings_for_user(username)
        print (username_bookings_wowza)
        self.highlight_the_mothafaka_date(username_bookings_wowza)



    # and this will highlight those dates in the calendar for us
    def highlight_the_mothafaka_date (self, username_bookings_wowza):
        self.calendar.draw_the_booking_highlight(username_bookings_wowza)



    def show_day(self, day):
        self.selected_day = day
        self.selected_time = None
        self.book_button.configure(state="disabled")
        self.unbook_button.configure(state="disabled")
        self.booking_message.configure(text="")
        self.date_lbl.configure(text=day.strftime("%A, %d %B %Y"))

        self.booked_times = {
            booking.split()[0] for booking in self.app.bookings.get(day, [])
        }

        # Find which booked times belong to the signed-in customer.
        self.my_booked_times = set()
        if self.app.check_signed_in():
            self.my_booked_times = database.get_customer_bookings(
                self.app.current_customer_id, day
        )

        if self.booked_times:
            booked_lines = []
            for booking in self.app.bookings.get(day, []):
                start_time, username = booking.split("  Booked by ")
                booked_lines.append(f"{start_time} by {username}")
            self.classes_lbl.configure(
                text="Booked: " + ", ".join(booked_lines)
            )
        else:
            self.classes_lbl.configure(text="Choose an available time (10:00-21:00).")


        for widget in self.slots_frame.winfo_children():
            widget.destroy()

        self.slot_buttons = {}
        for index, slot in enumerate(TIME_SLOTS):
            is_booked = slot in self.booked_times
            is_mine = slot in self.my_booked_times

            button = ctk.CTkButton(
                self.slots_frame,
                text=f"{slot}\nYour booking" if is_mine else (
                    f"{slot}\nTaken" if is_booked else slot
                ),
                width=72,
                height=38,
                font=("Arial", 12),
                text_color=TEXT,
                fg_color="#cccccc" if is_booked else BG,
                hover_color=HOVER,
                state="normal" if not is_booked or is_mine else "disabled",
                command=lambda selected_slot=slot: self.select_time(selected_slot),
            )
            button.grid(row=index // 6, column=index % 6, padx=2, pady=2)
            self.slot_buttons[slot] = button

        self.slots_frame.pack(padx=5, pady=(0, 8), before=self.button_frame)


    def select_time(self, slot):
        self.selected_time = slot
        self.book_button.configure(
            state="disabled" if slot in self.booked_times else "normal"
        )
        self.unbook_button.configure(
            state="normal" if slot in self.my_booked_times else "disabled"
        )
        self.booking_message.configure(text="")
        for time, button in self.slot_buttons.items():
            is_booked = time in self.booked_times
            button.configure(
                fg_color="#cccccc" if is_booked else (
                    SELECTED if time == slot else BG
                ),
                text=(
                    f"{time}\nTaken" if is_booked else
                    f"{time}\nSelected" if time == slot else
                    time
                ),
            )


    def book_selected_time(self):
        if not self.app.check_signed_in():
            self.booking_message.configure(text="Please sign in before booking.")
            return
        if self.selected_day is None or self.selected_time is None:
            return

        day = self.selected_day
        booked = database.add_booking(
            self.app.current_customer_id,
            day,
            self.selected_time,
        )
        self.app.bookings.clear()
        self.app.bookings.update(database.get_bookings())
        self.calendar.draw()
        self.show_day(day)

        if booked:
            self.booking_message.configure(text="Booked!")
        else:
            self.booking_message.configure(text="That time is taken. Pick another.")




    def cancel_booking(self):
            if not self.app.check_signed_in():
                self.booking_message.configure(text="Please sign in before canceling.")
                return
            if self.selected_day is None or self.selected_time is None:
                return

            day = self.selected_day
            cancelled = database.cancel_booking(
                self.app.current_customer_id,
                day,
                self.selected_time,
            )
            self.app.bookings.clear()
            self.app.bookings.update(database.get_bookings())
            self.calendar.draw()
            self.show_day(day)

            if cancelled:
                self.booking_message.configure(text="Booking canceled!")
            else:
                self.booking_message.configure(text="Booking not found.")