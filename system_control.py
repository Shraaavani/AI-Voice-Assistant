import os
import ctypes
import pyautogui


def shutdown():
    os.system("shutdown /s /t 5")
    return "Shutting down your computer in 5 seconds."


def restart():
    os.system("shutdown /r /t 5")
    return "Restarting your computer in 5 seconds."


def lock():
    ctypes.windll.user32.LockWorkStation()
    return "Locking your computer."


def sleep():
    os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
    return "Putting the computer to sleep."


def volume_up():
    pyautogui.press("volumeup")
    return "Increasing volume."


def volume_down():
    pyautogui.press("volumedown")
    return "Decreasing volume."


def mute():
    pyautogui.press("volumemute")
    return "Muting volume."