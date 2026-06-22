import pyautogui

screen_w, screen_h = pyautogui.size()

def move_mouse(x, y, cam_w, cam_h):

    screen_x = screen_w / cam_w * x
    screen_y = screen_h / cam_h * y

    pyautogui.moveTo(screen_x, screen_y)