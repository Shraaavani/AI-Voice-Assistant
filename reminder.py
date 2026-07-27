import threading
import time

pending_reminders = []


def reminder(seconds, message):

    time.sleep(seconds)

    pending_reminders.append(message)


def start_reminder(seconds, message):

    thread = threading.Thread(
        target=reminder,
        args=(seconds, message)
    )

    thread.daemon = True
    thread.start()


def get_reminders():

    reminders = pending_reminders.copy()

    pending_reminders.clear()

    return reminders