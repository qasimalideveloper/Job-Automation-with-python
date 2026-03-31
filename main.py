import pyautogui as pag
import time
import random
import pyperclip
import keyboard as kb
import threading
import keyboard
import winsound
from android_agents import android_agentss
from ios_agents import ios_agentss
import cv2
import numpy as np
import pyautogui
import time
from collections import namedtuple
import pandas as pd
from pywinauto import Desktop, Application
import pygetwindow as gw
import json
import os
import customtkinter as ctk
import tkinter as tk
import requests
import uuid
import re
from datetime import datetime
import subprocess

def get_system_uuid():
    try:
        output = subprocess.check_output("wmic csproduct get uuid", shell=True).decode()
        lines = output.strip().split("\n")
        uuid = lines[1].strip() if len(lines) > 1 else "UUID not found"
        return uuid
    except Exception as e:
        return f"Error getting UUID: {e}"


API_URL = "https://qasimalideveloper.pythonanywhere.com/check_permission"
UUID = get_system_uuid()
COMPEIGN = ""

def is_allowed():
    try:
        response = requests.post(API_URL, json={"mac_address": UUID})
        if response.status_code == 200 and response.json().get("status") == "allowed":
            return True
        else:
            return False
    except Exception as e:
        print(f"Error contacting server: {e}")
        return False


Box = namedtuple('Box', ['left', 'top', 'width', 'height'])




edit = 1    
create = 0
fchoice = "a"
red_is_true = False
skippingit = False
resset = False


host = "gw.thunderproxy.net"
Port = "5959"
users = "PcuMyweQ9tMrFl80Ef-res-ROW-sid-31937886"
password = "LMx8A52VxYC35Ua"
proxy = "Thunder Proxy"


#Choose Proxy Here
#Choose 1 for thunder Proxy and 2 for Resi 2 proxy

# proxy_choose = int(input("1.thunder\n2.Visit proxy\n3.oxylab\n4.premium proxy \n5.Oxylab Proxy New \nEnter which proxy do you want to use tell by numeber:"))
# proxy_choose = 1



# if proxy_choose == 1:
#     host = "gw.thunderproxy.net"
#     user = ""
#     users = "PcuMyweQ9tMrFl80Ef-res-ROW-sid-31937886"
#     user_i = 1
#     password = "U42eJwRcE2o66Ka"
#     Port = 5959
# elif proxy_choose == 3:
#     host = "pr.oxylabs.io"
#     user = ""
#     password = "Cdas_8058888"
#     Port = 7777
#     users  = 'customer-teamab_cqw5N-cc-us-sessid-0753036796-sesstime-15'
#     user_i = 1
#     print(len(users))

# elif proxy_choose == 4:
#     host = "premium.residential.proxyrack.net"
#     user = "john8058;country=US"
#     password = "CT4IIKE-AAKUGJ3-R0ZQODQ-JSUK2TE-AP5CW6U-8XUXXZB-G79N8CU"
#     Port = int(input("Enter the Port (After new profile, It will be moved 80 ahead to that we can edit that profile at least 80 times before deleting it): "))

# elif proxy_choose == 2:
#     host = "us.visitxiangtan.com"
#     user = "sppba0x0wc"
#     password = "Hahk004qzpqg1ZYucH"
#     Port = int(input("Enter the Port (After new profile, It will be moved 80 ahead to that we can edit that profile at least 80 times before deleting it): "))

# elif proxy_choose == 5:
#     host = "gw.thunderproxy.net"
#     password = "jRj6Mi8r81552Av"
#     user = ""
#     Port = 5959
#     users = 'customer-teamab_cqw5N-cc-us-sessid-0753036796-sesstime-15'
#     user_i = 1

# else:
#     host = "resi-us.lightningproxies.net"
#     user = ""
#     password = "ydpyfzdefg"
#     Port = 9999
#     users = "ryhyjgspuktkdon92464-zone-resi-region-us-session-9CC1fzKxlTKM-sessTime-20"



#EXCEL FILE CODE
file_path = "list.xlsx"
df = pd.read_excel(file_path) 

def modify_customer_section(row, idx):
    global user_i
    parts = row.split(":")
    if len(parts) >= 3 and idx < len(users):
        parts[2] = users[user_i]  # Assign unique user from the list
        user_i = user_i+1
    return ":".join(parts)

def find_nearby_zipcodes_with_beep(file_path, target_zip):
    try:
        df = pd.read_csv(file_path, dtype=str)  
        df["Zipcode"] = df["Zipcode"].astype(str)
        target_prefix = target_zip[:2]
        matching_rows = df[(df["Zipcode"].str.startswith(target_prefix)) & (df.iloc[:, 0] != "Yes")]
        if not matching_rows.empty:
            print(f"✅ Match found for zip code {target_zip}!")
            print(matching_rows.iloc[0][["Zipcode", "City", "State"]])
            winsound.Beep(1000, 500)  
            return True
        else:
            print(f"❌ No match found for zip code {target_zip}.")
            return False
    except:
        return False

def change_user_agent():
    return random.choice(ios_agentss)

def load_config():
    """Loads the configuration from a JSON file."""
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "r") as file:
            return json.load(file)
    else:
        return {
    "Ios_Green_ips":0,
    "Android_Green_ips":0,
    "Window_Mac_Green_ips":0
}

def save_config():
    """Saves the current configuration to a JSON file."""
    config["Ios_Green_ips"] = Ios_Green_Ips
    config["Android_Green_ips"] = Android_Green_Ips
    config["Window_Mac_Green_ips"] = Window_Mac_Green_Ips


    with open(CONFIG_FILE, "w") as file:
        json.dump(config, file, indent=4)



resolution_1 = "828*1792"
resolution_2 = "808*1792"


pasting_ips = []
valid_ips = []

first_edit_number = 0

#Links
Link_qasim = "https://www.ahd12jhd.com/3J67C/7BQ36P/?__efq=yp8ARQq_62Krrm1IFvZcQw"
Json_qasim = "http://ip-api.com/json"

Link_sunny = "https://www.ahd12jhd.com/3J67C/293Z4R/?__efq=CGQZ7RWauFWIfBSJpCV9xw"
Json_sunny = "https://ip-entry.com/TOP_IP/"

Link_huma = "https://www.scqg4t8trk.com/XNFTQ/59RT1S/?__efq=CCnQ_FjaRMoS2f5B10-n4A"
Json_huma = "http://ip-api.com/json"

Link_muzammil = "https://www.ahd12jhd.com/3J67C/77Z9PH/?__efq=Iopu7oGXTBnUOI81w7iqDQ"
Json_muzammil = "http://ip-api.com/json"

Link_Khalid = "https://www.ahd12jhd.com/3J67C/76KDZW/?__efq=E9kGhvB__lGkcKgKnZ001g"
Json_Khalid = "http://ip-api.com/json"



Ios_Edits = 0
Android_Edits = 0
Window_Mac_Edits = 0

CONFIG_FILE = "config.json"
config = load_config()
Ios_Green_Ips = config["Ios_Green_ips"]
Android_Green_Ips = config["Android_Green_ips"]
Window_Mac_Green_Ips = config["Window_Mac_Green_ips"]

print(Ios_Green_Ips)
print(Android_Green_Ips)
print(Window_Mac_Green_Ips)


def reset_data_if_new_day():
    # Load current JSON data

    # Get today's date
    today = datetime.today()
    current_date = today.date()
    current_time = today.time()
    current_date = str(current_date)
    # Check if it's a new day and after 5 AM
    if config["Today"] != current_date and current_time >= datetime.strptime("05:00", "%H:%M").time():
        # Reset the values
        config["Ios_Green_ips"] = 0
        config["Android_Green_ips"] = 0
        config["Window_Mac_Green_ips"] = 0

        # Update today's date
        config["Today"] = current_date

        # Save the updated data back to the JSON
        with open(CONFIG_FILE, "w") as file:
            json.dump(config, file, indent=4)

        print(f"Data reset for the new day: {current_date}")
    else:
        print("No reset needed today.")

reset_data_if_new_day()


def set_window_position_and_resize(window_title, x_position, y_position, width, height):
    try:
        # Get the window by its title
        window = gw.getWindowsWithTitle(window_title)[0]
        
        # Set the window position (top-left corner)
        window.moveTo(x_position, y_position)
        
        # Set the window size (width, height)
        window.resizeTo(width, height)
        
        print(f"Window '{window_title}' has been moved and resized.")
    except IndexError:
        print(f"No window found with title '{window_title}'.")
    except Exception as e:
        print(f"An error occurred: {e}")

def minimize_frontmost_sunbrowser():
    """Finds and minimizes the frontmost SunBrowser instance."""
    windows = [win for win in gw.getWindowsWithTitle("SunBrowser") if win.title]
    
    if not windows:
        # print("❌ No SunBrowser instances found.")
        return
    
    frontmost_window = windows[0]  # The first in the list is the top/frontmost one
    frontmost_window.minimize()
    # print(f"🔽 Minimized: {frontmost_window.title}")

def bring_all_instances_to_front(app_name):
    try:
        # Use win32 backend (more reliable for existing windows)
        windows = Desktop(backend="win32").windows(title_re=f".*{app_name}.*", visible_only=False)

        if not windows:
            # print(f"No windows found for '{app_name}'. Refreshing window list...")
            time.sleep(2)  # Wait and retry
            windows = Desktop(backend="win32").windows(title_re=f".*{app_name}.*", visible_only=False)

        if not windows:
            # print(f"❌ Still no windows found for '{app_name}'.")
            return

        # print("\nMatching Windows Found:")
        # for i, win in enumerate(windows):
        #     print(f"{i+1}. {win.window_text()}")

        # print("\nBringing all windows to the front...")

        for win in windows:
            try:
                if not win.is_visible():
                    # print(f"🔄 Restoring minimized window: {win.window_text()}")
                    app = Application(backend="win32").connect(title=win.window_text())
                    app.window(title=win.window_text()).restore()

                win.set_focus()  # Bring window to the front
                time.sleep(0.2)  # Allow Windows to process
                # print(f"✅ Activated: {win.window_text()}")

            except Exception as e:
                # print(f"❌ Failed to activate {win.window_text()}: {e}")
                pass

        # print("\n✅ All instances processed!")

    except Exception as e:
        # print(f"Unexpected error: {e}")
        pass

def minimize_all_instances(app_name):
    try:
        # Use win32 backend to find windows
        windows = Desktop(backend="win32").windows(title_re=f".*{app_name}.*", visible_only=True)

        if not windows:
            # print(f"No visible windows found for '{app_name}'.")
            return

        # print("\nMatching Windows Found:")
        # for i, win in enumerate(windows):
        #     print(f"{i+1}. {win.window_text()} (hwnd={win.handle})")

        # print("\nMinimizing all windows...")

        for win in windows:
            try:
                win.minimize()  # Minimize directly using hwnd reference
                time.sleep(0.2)  # Allow Windows to process
                # print(f"✅ Minimized: {win.window_text()} (hwnd={win.handle})")

            except Exception as e:
                # print(f"❌ Failed to minimize {win.window_text()} (hwnd={win.handle}): {e}")
                pass

        # print("\n✅ All instances minimized!")

    except Exception as e:
        pass
        # print(f"Unexpected error: {e}")

def minimize_window_width(app_name):
    windows = [win for win in gw.getWindowsWithTitle(app_name) if win.title]

    if not windows:
        print(f"No windows found for '{app_name}'")
        return

    for win in windows:
        try:
            min_width = 100  # Set your minimum width (adjust if needed)
            win.resizeTo(min_width, win.height)  # Resize only width
            print(f"✅ Resized: {win.title} to min width {min_width}")
        except Exception as e:
            print(f"❌ Failed to resize {win.title}: {e}")

def minimize_all_apps():
    try:
        # Get all open windows
        windows = Desktop(backend="win32").windows(visible_only=True)

        if not windows:
            # print("No visible applications found.")
            return

        # print("\nMatching Applications Found:")
        # for i, win in enumerate(windows):
            # print(f"{i+1}. {win.window_text()}")

        # print("\nMinimizing all applications...")

        for win in windows:
            try:
                app = Application(backend="win32").connect(title=win.window_text())
                app.window(title=win.window_text()).minimize()
                time.sleep(0.2)  # Faster execution
                # print(f"✅ Minimized: {win.window_text()}")

            except Exception as e:
                # print(f"❌ Failed to minimize {win.window_text()}: {e}")
                pass

        # print("\n✅ All applications minimized!")

    except Exception as e:
         pass
        # print(f"Unexpected error: {e}")

def count_instances(app_name):
    windows = [win for win in gw.getWindowsWithTitle(app_name) if win.title]
    return len(windows)  # Returns the number of instances

def close_frontmost_sunbrowser():
    """Finds and closes the frontmost SunBrowser instance."""
    windows = [win for win in gw.getWindowsWithTitle("SunBrowser") if win.title]
    
    if not windows:
        print("❌ No SunBrowser instances found.")
        return
    
    frontmost_window = windows[0]  # The first in the list is the top/frontmost one
    frontmost_window.close()
    print(f"❌ Closed: {frontmost_window.title}")

def bring_window_to_front(instance_name):
    """Brings a window to the front by its instance name."""
    windows = [win for win in gw.getWindowsWithTitle(instance_name) if win.title]
    if not windows:
        print(f"❌ No instance found with name '{instance_name}'.")
        return

    for win in windows:
        try:
            win.restore()  # Restore if minimized
            time.sleep(0.1)  # Short delay for stability
            win.activate()  # Bring to front
            print(f"🔼 Brought to front: {win.title}")
        except Exception as e:
            print(f"⚠️ Could not bring '{win.title}' to front: {e}")

def is_valid_json(text):
    """Check if a string is valid JSON."""
    try:
        json.loads(text)
        return True
    except json.JSONDecodeError:
        return False

def minimize_on_popup(app_name):
    try:
        print(f"Waiting for '{app_name}' to pop up and become active...")

        for i in range(50):
            # Get all windows matching the title
            windows = Desktop(backend="win32").windows(title_re=f".*{app_name}.*", visible_only=False)


            if windows:
                for win in windows:
                    # Check if the window is currently the foreground (active) window
                    if win.is_active():
                        print(f"Window '{win.window_text()}' is active, minimizing it...")
                        try:
                            app = Application(backend="win32").connect(handle=win.handle)  # Connect via window handle
                            time.sleep(5)  # Allow Windows to process
                            app.window(handle=win.handle).minimize()  # Minimize the window using handle
                            print(f"✅ Minimized: {win.window_text()} (Handle: {win.handle})")
                            return  # Exit after minimizing the first active instance
                        except Exception as e:
                            print(f"❌ Failed to minimize {win.window_text()}: {e}")
                    else:
                        print(f"Window '{win.window_text()}' is not active yet.")

            # If no matching window is found or none is active, keep checking
            time.sleep(0.5)

    except Exception as e:
        print(f"Unexpected error: {e}")

def bring_visible_windows_to_front(app_name, delay=0.2):
    """
    Brings each visible instance of a software to the front one by one,
    while skipping minimized windows.

    :param app_name: The title (or part of the title) of the application windows.
    :param delay: Time (in seconds) to wait before switching to the next window.
    """
    windows = Desktop(backend="uia").windows(title_re=f".*{app_name}.*", visible_only=True)

    for win in windows:
        try:
            win.set_focus()  # Bring window to the front
            time.sleep(delay)  # Wait before switching to the next
        except Exception as e:
            print(f"Could not focus window: {win.window_text()} - {e}")

def locate_image_on_screen(image_path, threshold=0.9,minimize_sunbrowser = False):
    # Take a screenshot and convert it into a numpy array
    screenshot = pyautogui.screenshot()
    screenshot = np.array(screenshot)
    screenshot = cv2.cvtColor(screenshot, cv2.COLOR_RGB2BGR)

    # Load the image to search for
    image_to_find = cv2.imread(image_path)

    # Perform template matching
    result = cv2.matchTemplate(screenshot, image_to_find, cv2.TM_CCOEFF_NORMED)
    min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)

    # Check if the match confidence is above the threshold
    if max_val >= threshold:
        # Get the top-left corner coordinates and size of the matched region
        top_left = max_loc
        image_height, image_width = image_to_find.shape[:2]

        # Return a Box object with np.int64 values
        return Box(left=np.int64(top_left[0]), top=np.int64(top_left[1]),
                   width=np.int64(image_width), height=np.int64(image_height))
    else:
        if minimize_sunbrowser:
             
            minimize_all_instances("SunBrowser")
        return None

def generate_unique_number():
    return str(random.randint(10000000, 99999999))

def extract_zipcode(json_data):
    """
    Extracts the ZIP code from a given JSON dictionary.

    :param json_data: Dictionary containing location details.
    :return: ZIP code as a string or None if not found.
    """
    return json_data.get("zip", None)

def shuffle_pasting_ips():
    global pasting_ips  

    # Step 1: Separate green item from the rest
    green_item = next((item for item in pasting_ips if item["type"] == "greenip"), None)
    other_items = [item for item in pasting_ips if item["type"] != "greenip"]

    # Step 2: Shuffle non-green items
    random.shuffle(other_items)

    # Step 3: Insert green item in a random valid position
    if green_item and len(other_items) > 1:
        insert_idx = random.randint(1, len(other_items) - 1)  # Ensures not first or last
        other_items.insert(insert_idx, green_item)

    # Step 4: Update global list
    pasting_ips = other_items

def extract_ip_address(text):
    """
    Extracts the IP address from the provided text.
    
    Args:
    text (str): The input text containing the IP address.
    
    Returns:
    str: The extracted IP address if found, otherwise None.
    """
    # Use regular expression to find the IP address
    match = re.search(r'IP Address:\s*([\d.]+)', text)
    
    # If a match is found, return the IP address
    if match:
        return match.group(1)
    else:
        return None

def extract_zip_code(text):
    # Define a regex pattern to find the zip code in the format "Zip: <zipcode>"
    match = re.search(r'Zip:\s*(\d{5})', text)
    if match:
        return match.group(1)
    else:
        return None  




def find_and_click(img,n=100,per = 0.94,minimize_sunbrowser = False):
    for i in range(n):
                                print("finding ",img)
                                try:
                                    reso = locate_image_on_screen(img,per,minimize_sunbrowser)     
                                    reso_centre = pag.center(reso)
                                    pag.moveTo(reso_centre)
                                    pag.click()
                                    return reso_centre
                                except Exception as e:
                                    print(e)
    return False


def just_find(img,n=100,per = 0.90):
    for i in range(n):
                                print("finding ",img)
                                try:
                                    reso = locate_image_on_screen(img,per)     
                                    reso_centre = pag.center(reso)
                                    return reso_centre
                                except Exception as e:
                                    print(e)
    return False



#DEBUGGING FUNCTIONS
def why_instances_are_less(i):
    if i > 20:
         bring_window_to_front("AdsPower Browser")
         result = find_and_click("open.png",10)
         if not result:
              open_edit()
     












def edit():
    global valid_ips
    global red_is_true
    global skippingit
    global resset
    global user_i
    global Port
    global red_is_true
    global skippingit
    global resset
    global Ios_Edits
    global Android_Edits
    global Window_Mac_Edits

    this_is_window = False
    this_is_android = False
    this_is_ios = False
    try:
        for i in range(50):
            minimize_window_width("SunBrowser")
            co = locate_image_on_screen("sb.png",0.9,True)
            print(co)
            if co:
                break
        if co:
            if COMPEIGN == "Qasim Ips" or COMPEIGN == "Muzammil Ips" or COMPEIGN == "Khalid Ips":

                for i in range(100):
                    try:
                        img = locate_image_on_screen("mac_tick.png", 0.99)
                        if img is not None:
                            print("FOUNDD MACCCCC")
                            find_and_click("mac_tick.png")  # Use the coordinates directly
                            find_and_click("window_untick.png")
                            Window_Mac_Edits = Window_Mac_Edits + 1
                            this_is_window = True
                            break
                        else:
                            print("Image found but returned None")  # Debugging line
                    except Exception as e:
                        print(f"Error: {e}")
                    
                    try:
                            img = locate_image_on_screen("window_tick.png",0.99)
                            if img is not None:
                                find_and_click("window_tick.png")
                                find_and_click("mac_untick.png")
                                Window_Mac_Edits = Window_Mac_Edits + 1
                                this_is_window = True
                                break
                    except:
                        pass  
                    try:
                            img = locate_image_on_screen("ios_tick.png",0.98)
                            if img is not None:
                                Ios_Edits = Ios_Edits + 1
                                this_is_ios = True
                                break
                    except:
                        pass  
                    try:
                            img = locate_image_on_screen("android_tick.png",0.98)
                            if img is not None:
                                Android_Edits = Android_Edits + 1
                                this_is_android = True
                                break
                    except:
                        pass  
                time.sleep(0.5)
    
    
            center = pag.center(co)
            # Create a new point by adjusting the x-coordinate
            drop_down_sunbrowser = (center.x + 80, center.y)
            getting_previous_sunbrowser = (center.x -37, center.y+32)
            cookie = (center.x+80, center.y+260 )
            agent = (center.x+80, center.y+150 )

            # Move to the new position

            for i in range(50):
                try:
                    minimize_window_width("SunBrowser")
                    pag.moveTo(getting_previous_sunbrowser)
                    pag.doubleClick()
                    pag.hotkey('ctrl','c')
                    previous_sunbrowser = int(pyperclip.paste()) 
                    if previous_sunbrowser < 150 and previous_sunbrowser > 125:
                        break
                    else:
                        
                        continue
                except:
                    pag.move(0,100)
            

            pag.moveTo(drop_down_sunbrowser)
            pag.click()

            for i in range(50):
                time.sleep(0.3)
                agent_choice = random.randint(1,5)
                browser_mapping = {1: 132, 2: 131, 3: 130, 4: 129, 5: 128}
                
                current_sunbrowser = browser_mapping[agent_choice]
                print("Current sunbrowser ",current_sunbrowser)
                print("previous sunbrowser",previous_sunbrowser)
                if current_sunbrowser == previous_sunbrowser:
                    continue  
                result = find_and_click(f"{current_sunbrowser}.png", 2, 0.98,True)

                if result:
                    previous_sunbrowser = current_sunbrowser 
                    break  



                        

            time.sleep(0.2)
            pag.moveTo(cookie)
            pag.click()
            time.sleep(0.1)
            pag.keyDown("ctrl")
            pag.keyDown("a")
            time.sleep(0.1)
            pag.keyUp("ctrl")
            pag.keyUp("a")

            pag.press("backspace")
            time.sleep(0.3)

            if COMPEIGN == "Qasim Ips" or COMPEIGN == "Muzammil Ips" or COMPEIGN == "Khalid Ips":
                find_and_click("shuffle.png",50,0.90,True)
            elif COMPEIGN == "Sunny Ips":

                c_agent = random.choice(ios_agentss)
                pag.moveTo(agent)
                pag.click()
                time.sleep(0.1)
                pag.keyDown("ctrl")
                pag.keyDown("a")
                time.sleep(0.1)
                pag.keyUp("ctrl")
                pag.keyUp("a")
                time.sleep(0.1)
                pag.press("backspace")
                # print(c_agent)
                pyperclip.copy(c_agent)
                time.sleep(0.1)
                pag.hotkey("ctrl","v")
                time.sleep(0.5)

            pag.scroll(-550)
            time.sleep(0.2)
            if COMPEIGN == "Qasim Ips" or COMPEIGN == "Muzammil Ips" or COMPEIGN == "Khalid Ips":
                 
                if this_is_ios:
                    checkipmanual("ios")
                elif this_is_android:
                    checkipmanual("android")
                elif this_is_window:
                    checkipmanual("window")
            elif COMPEIGN == "Sunny Ips":
                checkipmanual("ios")

            find_and_click("chk_proxy.png",50,0.90,True)
            pag.scroll(-900)
            time.sleep(0.7)
            find_and_click("reso.png",50,0.90,True)
            pag.hotkey('ctrl','a')
            pag.hotkey('ctrl','c')
            time.sleep(0.2)
            pag.move(0, -100)
            pag.scroll(-100)
            time.sleep(0.8)
            if pyperclip.paste() == "828 × 1792":
                 find_and_click("808.png",50,0.90,True)
            else:
                 find_and_click("828.png",50,0.90,True)

            find_and_click("ok1.png",50,0.90,True)
            time.sleep(0.5)
            find_and_click("ok2.png",50,0.98,True)

            # Print the new position
        else:
            edit()
    except Exception as e:
        print(f"An error occurred: {e}")


def createit():
    global user_i
    global Port
    global red_is_true
    global skippingit
    global resset
    global Ios_Edits
    global Android_Edits
    global Window_Mac_Edits

    this_is_window = False
    this_is_android = False
    this_is_ios = False

    try:
        for i in range(50):
            minimize_window_width("SunBrowser")
            co = locate_image_on_screen("sb.png")
            if co:
                break
        if co:
            center = pag.center(co)
            drop_down_sunbrowser = (center.x + 80, center.y)
            getting_previous_sunbrowser = (center.x -37, center.y+32)

            for i in range(50):
                try:
                    minimize_window_width("SunBrowser")
                    pag.moveTo(getting_previous_sunbrowser)
                    pag.doubleClick()
                    pag.hotkey('ctrl','c')
                    previous_sunbrowser = int(pyperclip.paste()) 
                    if previous_sunbrowser < 150 and previous_sunbrowser > 125:
                        break
                    else:
                        
                        continue
                except:
                    pag.move(0,100)
            

            pag.moveTo(drop_down_sunbrowser)
            pag.click()

            for i in range(50):
                time.sleep(0.3)
                agent_choice = random.randint(1,7)
                browser_mapping = {1: 132, 2: 131, 3: 130, 4: 129, 5: 128,6:133,7:134}
                
                current_sunbrowser = browser_mapping[agent_choice]
                print("Current sunbrowser ",current_sunbrowser)
                print("previous sunbrowser",previous_sunbrowser)
                if current_sunbrowser == previous_sunbrowser:
                    continue  
                result = find_and_click(f"{current_sunbrowser}.png", 2, 0.98,True)

                if result:
                    previous_sunbrowser = current_sunbrowser 
                    break    



            if COMPEIGN == "Qasim Ips" or COMPEIGN == "Muzammil Ips" or COMPEIGN == "Khalid Ips":

                if Ios_Edits < 3:
                    find_and_click("window_tick.png")
                    time.sleep(0.4)
                    find_and_click("ios_untick.png")
                    Ios_Edits = Ios_Edits + 1
                    this_is_ios = True
                elif Android_Edits < 2:
                    find_and_click("window_tick.png")
                    time.sleep(0.4)
                    find_and_click("android_untick.png")
                    Android_Edits = Android_Edits + 1
                    this_is_android = True
                elif Window_Mac_Edits < 1:
                    Window_Mac_Edits = Window_Mac_Edits + 1
                    this_is_window = True
                
                find_and_click("shuffle.png")

            elif COMPEIGN == "Huma Ips":
                if Ios_Edits < 3:
                    find_and_click("window_tick.png")
                    time.sleep(0.4)
                    find_and_click("ios_untick.png")
                    Ios_Edits = Ios_Edits + 1
                    this_is_ios = True
                elif Android_Edits < 1:
                    find_and_click("window_tick.png")
                    time.sleep(0.4)
                    find_and_click("android_untick.png")
                    Android_Edits = Android_Edits + 1
                    this_is_android = True
                elif Window_Mac_Edits < 1:
                    if random.randint(0,1) == 0:
                        find_and_click("window_tick.png")
                        time.sleep(0.5)
                        find_and_click("mac_untick.png")

                    Window_Mac_Edits = Window_Mac_Edits + 1
                    this_is_window = True

                center = pag.center(co)
                agent = (center.x+80, center.y+150 )       
                
                if this_is_android:
                    c_agent = random.choice(android_agentss)
                    time.sleep(0.2)
                    pag.moveTo(agent)
                    pag.click()
                    time.sleep(0.3)
                    pag.hotkey('ctrl','a')
                    time.sleep(0.3)
                    pag.press("backspace")
                    time.sleep(0.1)
                    pyperclip.copy(c_agent)
                    time.sleep(0.6)
                    pag.hotkey("ctrl","v")
                    time.sleep(0.1)

                elif this_is_ios:
                    c_agent = random.choice(ios_agentss)
                    time.sleep(0.2)
                    pag.moveTo(agent)
                    pag.click()
                    time.sleep(0.3)
                    pag.hotkey('ctrl','a')
                    time.sleep(0.3)
                    pag.press("backspace")
                    time.sleep(0.1)
                    pyperclip.copy(c_agent)
                    time.sleep(0.6)
                    pag.hotkey("ctrl","v")
                    time.sleep(0.1)

                else:
                     find_and_click("shuffle.png")

                


            elif COMPEIGN == "Sunny Ips":
                time.sleep(0.3)
                find_and_click("window_tick.png",50,0.90,True)
                time.sleep(0.2)
                find_and_click("ios_untick.png",50,0.90,True)

                center = pag.center(co)
                agent = (center.x+80, center.y+150 )       

                time.sleep(0.2)
                pag.moveTo(agent)
                pag.click()
                time.sleep(0.3)
                pag.hotkey('ctrl','a')
                time.sleep(0.3)
                pag.press("backspace")
                time.sleep(0.1)
                c_agent = random.choice(ios_agentss)


                pyperclip.copy(c_agent)
                time.sleep(0.6)
                pag.hotkey("ctrl","v")
                time.sleep(0.1)




            center_group1 = find_and_click("group1.png",50,0.90,True)
            center_no_more_content = just_find("no_more_content.png",50,0.90)
            if center_no_more_content:
                group_center = (center_group1.x,center_group1.y+90)
                pag.moveTo(group_center)
                pag.click()
            


            #     find_and_click("qasim.png",50,0.90,True)
            # elif COMPEIGN == "Sunny Ips":
            #     find_and_click("sunny.png",50,0.90,True)
            # elif COMPEIGN == "Huma Ips":
            #     find_and_click("huma.png",50,0.90,True)
            # elif COMPEIGN == "Muzammil Ips" or COMPEIGN == "Khalid Ips":
            #     find_and_click("muzammil.png",50,0.90,True)
            # elif COMPEIGN == "Khalid Ips":
            #     find_and_click("khalid.png",50,0.90,True)


            time.sleep(0.1)


            pag.scroll(-550)

            for i in range(5):
                    time.sleep(0.4)
                    try:
                        norpoxy = locate_image_on_screen("noproxy.png")       
                        noproxy_center = pag.center(norpoxy)
                        pag.moveTo(noproxy_center)
                        pag.click()
                        break
                    except:
                        pass

                        
            #Skipping for just huma checking



            http = (noproxy_center.x, noproxy_center.y+140 )
            http2 = (noproxy_center.x, noproxy_center.y+200 )
            http3 = (noproxy_center.x, noproxy_center.y+260 )
            http4 = (noproxy_center.x+200, noproxy_center.y+120 )

            time.sleep(0.2)
            find_and_click("http.png",50,0.90,True)
            time.sleep(0.7)    
            pag.click()
            pyperclip.copy(host)
            pag.hotkey("ctrl","v")
            time.sleep(0.2)
            pag.moveTo(http2)
            pag.click()
            pyperclip.copy(users)
            pag.hotkey("ctrl","v")
            time.sleep(0.2)
            pag.moveTo(http3)
            pag.click()
            pyperclip.copy(password)
            pag.hotkey("ctrl","v")
            time.sleep(0.2)
            print(proxy)
            if proxy == "Premium Proxy":
                Port = int(Port)
                Port = Port + 1
                
                pag.moveTo(http4)
                pag.click()
                pag.write(str(Port))
                if Port > 10898:
                     Port = 10800
                Port = str(Port)

            elif proxy == "Pool Proxy (for Huma compeign)":
                Port = int(Port)
                Port = Port + 1
                pag.moveTo(http4)
                pag.click()
                pag.write(str(Port))
                if Port > 10448:
                     Port = 10400
                Port = str(Port)

            elif proxy == "Thunder Proxy":
                pag.moveTo(http4)
                pag.click()
                pag.write(str(Port))

            time.sleep(0.2)


            if COMPEIGN == "Qasim Ips" or COMPEIGN == "Muzammil Ips" or COMPEIGN == "Khalid Ips":
                 
                if this_is_ios:
                    checkipmanual("ios")
                elif this_is_android:
                    checkipmanual("android")
                elif this_is_window:
                    checkipmanual("window")


            elif COMPEIGN == "Sunny Ips":
                checkipmanual("ios")

            find_and_click("chk_proxy.png",50,0.90,True)
            find_and_click("ok1.png",50,0.90,True)

        else:
            find_and_click("create_button.png",50,0.90,True)
            createit()
    except Exception as e:
        print(f"An error occurred: {e}")



def copy_ios():
    pyperclip.copy(random.choice(android_agentss))




def checkipmanual(ops):
                global user_i,Port
                taggy = False
                taggy2 = False
                taggy3 = False
                paste1 = ""
                

                if COMPEIGN == "Qasim Ips" or COMPEIGN == "Muzammil Ips" or COMPEIGN == "Khalid Ips":
                    bring_window_to_front("IP Checker")
                    minimize_window_width("IP Checker")
                elif COMPEIGN == "Sunny Ips":
                    bring_window_to_front("IP Checker - Profil")












                if proxy == "Thunder Proxy":
                    for i in range(100):
                            time.sleep(0.2)
                            try:
                                minimize_all_instances("SunBrowser")
                                norpoxy = locate_image_on_screen("chk_proxy.png")       
                                if norpoxy:
                                    
                                    
                                    noproxy_center = pag.center(norpoxy)
                                    break
                                else:
                                    continue
                            except:
                                pass

                    http2 = (noproxy_center.x-200, noproxy_center.y+60 )
                    pag.moveTo(http2)
                    pag.tripleClick()
                    pag.press("backspace")
                    unique_number = generate_unique_number()
                    updated_user_string = users.replace('31937886', unique_number, 1)
                    # pag.write(updated_user_string)
                    pyperclip.copy(updated_user_string)
                    pag.hotkey("ctrl","v")

                elif proxy == "Premium Proxy":
                    for i in range(100):
                            time.sleep(0.2)
                            try:
                                minimize_all_instances("SunBrowser")
                                norpoxy = locate_image_on_screen("chk_proxy.png")   
                                if norpoxy:
                                    
                                    
                                    noproxy_center = pag.center(norpoxy)
                                    break
                                else:
                                    continue
                            except:
                                pass

                    http2 = (noproxy_center.x - 100, noproxy_center.y )
                    pag.moveTo(http2)
                    pag.tripleClick()
                    pag.press("backspace")
                    Port = int(Port)
                    Port = Port + 1
                    
                    pag.write(Port)
                    if Port > 10898:
                         Port = 10800
                    Port = str(Port)


                elif proxy == "Pool Proxy (for Huma compeign)":
                    for i in range(100):
                            time.sleep(0.2)
                            try:
                                minimize_all_instances("SunBrowser")
                                norpoxy = locate_image_on_screen("chk_proxy.png")   
                                if norpoxy:
                                    
                                    
                                    noproxy_center = pag.center(norpoxy)
                                    break
                                else:
                                    continue
                            except:
                                pass

                    http2 = (noproxy_center.x - 100, noproxy_center.y )
                    pag.moveTo(http2)
                    pag.tripleClick()
                    pag.press("backspace")
                    Port = int(Port)
                    Port = Port + 1
                    
                    pag.write(Port)
                    if Port > 10448:
                         Port = 10400
                    Port = str(Port)









                for i in range(50):
                    try:
                        time.sleep(0.1)
                        chk = locate_image_on_screen("chk_proxy.png")    
                        if chk:
                                
                            chk_center = pag.center(chk)
                            
                            pag.moveTo(chk_center)
                            pag.click()
                            break
                        else:
                             continue
                    except Exception as e:
                        print(e," check proxyyy")

                current_ip = ""
                is_ip_present = 0
                for j in range(150):
                    paste1 = ""
                    time.sleep(0.2)
                    ip_checking = (chk_center.x,chk_center.y+45)
                    pag.moveTo(ip_checking)
                    pag.tripleClick()
                    pag.hotkey("ctrl","c")
                    paste = pyperclip.paste()
                    for i in paste:
                        if i == "I" or i == "P" or i == ":" or i == " ":
                            continue
                        paste1 = paste1 + i
                        paste1 = paste1.replace(" ","").replace("\n","").replace("\r","")
                        print(paste1)

                    pyperclip.copy(paste1)
                    print(f"{paste1} is paste 1")
                    print(f"{current_ip} is currentIP")

                    
                    if taggy2 == False:
                        current_ip = paste1
                        taggy2 = True
                        continue
                    elif paste1 == "":
                         is_ip_present = is_ip_present + 1
                         if is_ip_present == 20:
                              taggy = False
                              break
                         continue
                    elif paste1 == current_ip:
                        print("They are equ")
                        continue
                        
                    else:
                        for i in pyperclip.paste():
                            if i.isalpha():
                                taggy3 = True
                                break
                            else:
                                print(i)
                                continue
                                
                        
                    if taggy3:
                        break
                    else:
                             
                        taggy = True
                        break
                if taggy:
                    taggy = False
                    if COMPEIGN == "Qasim Ips" or COMPEIGN == "Muzammil Ips" or COMPEIGN == "Khalid Ips":
                        check_ip_qasim(ops)
                    elif COMPEIGN == "Sunny Ips":
                        check_ip_sunny(ops)

                else:
                     checkipmanual(ops)


def random_scroll():
    while True:
        ran_start = random.randint(-385,-202)
        ran_end = random.randint(152,251)
        if random.randint(1,4) == 1:
            pag.scroll(ran_end)
        else:
            pag.scroll(ran_start)

        time.sleep(random.uniform(1.42,3.92))
        print("Randomly Scrolling")
        if kb.is_pressed("alt") and kb.is_pressed("x"):
            break


def check_ip_qasim(ops ,again = True):
    taggy = False
    global valid_ips
    print(pyperclip.paste())
    print(valid_ips)
    for i in range(50):
            try:
                    time.sleep(0.1)
                    chk = locate_image_on_screen("checkIP_qasim.png")       
                    chk_center = pag.center(chk)
                    space = (chk_center.x-100, chk_center.y)
                    space1 = (chk_center.x, chk_center.y)
                    space2 = (chk_center.x-200, chk_center.y+25)
                    pag.moveTo(space)
                    pag.doubleClick()
                    pag.press("backspace")
                    pag.hotkey('ctrl','v')
                    pag.moveTo(space1)
                    pag.click()

                    break
            except Exception as e:
                    print(e)
   
    for i in range(30):
                        time.sleep(0.1)
                        try:
                            print("Finding red")
                            whilets = locate_image_on_screen("red_qasim.png")
                            res828_centre = pag.center(whilets)
                            whilets = locate_image_on_screen("close2.png")
                            res828_centre = pag.center(whilets)
                            pag.moveTo(res828_centre)
                            pag.click()
                            taggy = True
                            break
                            return "red"
            
                        except:
                            pass
                        try:
                            print("Finding Green")
                            whilets2 = locate_image_on_screen("green_qasim.png")
                            res828_centre = pag.center(whilets2)
                            whilets2 = locate_image_on_screen("close.png")
                            res828_centre = pag.center(whilets2)
                            pag.moveTo(res828_centre)
                            pag.click()
                            valid_ips.append({"os": ops, "ip": pyperclip.paste()})
                            print(valid_ips)
                            winsound.Beep(1000,500)
                            return "green"
                        except Exception as e:
                            print(e)
    if taggy and again: 
        checkipmanual(ops)                       
    return "red"

def check_ip_sunny(ops,again = True):
    taggy = False
    global valid_ips
    print(pyperclip.paste())
    print(valid_ips)
    for i in range(50):
            try:
                    time.sleep(0.1)
                    chk = locate_image_on_screen("checkIP_sunny.png")       
                    chk_center = pag.center(chk)
                    space = (chk_center.x, chk_center.y+25)
                    space1 = (chk_center.x, chk_center.y+450)
                    space2 = (chk_center.x-200, chk_center.y+25)
                    pag.moveTo(space)
                    pag.doubleClick()
                    pag.press("backspace")
                    pag.hotkey('ctrl','v')
                    pag.moveTo(space1)
                    pag.click()

                    break
            except Exception as e:
                    print(e)
   
    for i in range(30):
                        time.sleep(0.1)
                        try:
                            print("Finding red")
                            whilets = locate_image_on_screen("red_sunny.png")
                            res828_centre = pag.center(whilets)
                            whilets = locate_image_on_screen("close2_sunny.png")
                            res828_centre = pag.center(whilets)
                            pag.moveTo(res828_centre)
                            pag.click()
                            taggy = True
                            break
                            return "red"
            
                        except:
                            pass
                        try:
                            print("Finding Green")
                            whilets2 = locate_image_on_screen("green_sunny.png")
                            res828_centre = pag.center(whilets2)
                            whilets2 = locate_image_on_screen("close_sunny.png")
                            res828_centre = pag.center(whilets2)
                            pag.moveTo(res828_centre)
                            pag.click()
                            valid_ips.append({"os": ops, "ip": pyperclip.paste()})
                            print(valid_ips)
                            winsound.Beep(1000,500)
                            return "green"
                        except Exception as e:
                            print(e)
    if taggy and again: 
        checkipmanual(ops)                       
    return "red"

def copy():
    info = pyperclip.paste()
    print(info)
    if "https://l" in info:
        new_info = info.replace("https://l","m")
        print(new_info)
        pyperclip.copy(new_info)
        winsound.Beep(1000,500)
        return True
    return False


def open_edit(check_open_this_times):
    is_open = False

    bring_window_to_front("AdsPower Browser")
    set_window_position_and_resize('AdsPower Browser', 0, 0, 1300, 850) 

    time.sleep(0.5)
    for i in range(check_open_this_times):
        try:
             
             reso = locate_image_on_screen("open.png")
             reso_center = pag.center(reso)
             dots = (reso_center.x+80,reso_center.y)
             pag.moveTo(dots)
             is_open = True
             break
        except Exception as e:
             print(e)


    if is_open:
        time.sleep(0.5)
        find_and_click("edit.png",50,0.90,True)
        time.sleep(1)
        for i in range(5):
                try:
                                    time.sleep(0.5) 
                                    edit()
                                    time.sleep(0.7)
                                    
                                    
                                    
                                    break
                except Exception as e:
                                    print(e)
        for i in range(50):
            try:
                reso = locate_image_on_screen("open.png")
                time.sleep(3)
                pag.moveTo(reso_center)
                pag.click()

                break
            except Exception as e:
                print(e)
        time.sleep(0.2)


    else:
        time.sleep(0.5)
        find_and_click("create_button.png",50,0.90,True)
        time.sleep(3)
        for i in range(5):
                try:
                                    time.sleep(0.5) 
                                    createit()
                                    time.sleep(0.7)
                                    
                                    
                                    
                                    break
                except Exception as e:
                                    print(e)
        find_and_click("open.png",50,0.90,True)
    
    result = find_and_click("side.png",50,0.90,True)
    if not result:
        pag.moveTo(reso_center)
        pag.click()
    minimize_on_popup("SunBrowser")



def edit_long(num,do_green,do_white,original_num = 0,second_time = False):

    global Ios_Edits,Android_Edits,Window_Mac_Edits,pasting_ips,valid_ips,first_edit_number

    while True:

        if not second_time:
            original_num = num
        
        check_open_this_times = 15
        if COMPEIGN == "Huma Ips":
            check_open_this_times = 0 # To skip checking open when huma profile is running

        for j in range(num):

        
                                time.sleep(0.1)
                                open_edit(check_open_this_times)


        if COMPEIGN == "Huma Ips":
            minimize_all_apps()
            bring_all_instances_to_front("SunBrowser")
            minimize_window_width("SunBrowser")
            minimize_all_instances("ip-api.com/json")
            minimize_all_instances("IP Checker - SunBrowser")
            minimize_all_instances("Storm Damage")
            minimize_all_instances("roofreplacements")
            minimize_all_instances("Smart Concrete")
            bring_visible_windows_to_front("SunBrowser")
            json_paste(num,True)
            pasting_ips = []
            valid_ips = []
            Ios_Edits = 0
            Android_Edits = 0
            Window_Mac_Edits = 0
            break



        minimize_all_apps()
        ready_for_json(num)                   
        minimize_all_apps()
        bring_all_instances_to_front("SunBrowser")
        minimize_all_instances("Storm Damage")
        minimize_all_instances("roofreplacements")
        minimize_all_instances("Smart Concrete")
        run_link(num)
        time.sleep(10)                         
        
        for i in range(num):
                if COMPEIGN == "Qasim Ips" or COMPEIGN == "Muzammil Ips" or COMPEIGN == "Khalid Ips":
                    check_concrete_qasim()
                elif COMPEIGN == "Sunny Ips":
                    check_concrete_sunny()
                time.sleep(0.5)


        instances = count_instances("SunBrowser")
        num = original_num
        if instances < num:
            remaining = num-instances
            # edit_long(remaining,do_green,do_white,num,True)
            num = remaining
            second_time = True
            continue
        else:
            bring_all_instances_to_front("SunBrowser")
            if COMPEIGN == "Sunny Ips":
                for i in range(num):
                    fb_link_sunny()
                    time.sleep(1)

                bring_all_instances_to_front("SunBrowser")

            Ios_Edits = 0
            Android_Edits = 0
            Window_Mac_Edits = 0
            for i in range(num):
                if COMPEIGN == "Qasim Ips" or COMPEIGN == "Muzammil Ips" or COMPEIGN == "Khalid Ips":
                    paste_ips_qasim(do_green,do_white)
                elif COMPEIGN == "Sunny Ips":
                    paste_ips_sunny(do_green)
                time.sleep(0.5)
            if COMPEIGN == "Qasim Ips" or COMPEIGN == "Muzammil Ips" or COMPEIGN == "Khalid Ips":
                final_deciding_colors_of_ips_qasim(do_green)
            elif COMPEIGN == "Sunny Ips":
                final_deciding_colors_of_ips_sunny(do_green)
            print(pasting_ips)
            shuffle_pasting_ips()
            paste_ips_in_sheet()
            print(pasting_ips)
            time.sleep(2)
            pasting_ips = []
            valid_ips = []
            break
                        

        

def ready_for_json(no_of_instances,remaining = 0):
    while True:
        tagu_json = False
        for i in range(100):
            instances = count_instances("SunBrowser")
            instances = instances-remaining

            print("instances are ",instances)
            print("Number of instances are ",no_of_instances)


            if instances < no_of_instances:
                time.sleep(1)
                # why_instances_are_less(i)
                continue
            else:
                time.sleep(1)
                bring_all_instances_to_front("SunBrowser")
                minimize_window_width("SunBrowser")
                minimize_all_instances("ip-api.com/json")
                minimize_all_instances("IP Checker - SunBrowser")
                minimize_all_instances("Storm Damage")
                minimize_all_instances("roofreplacements")
                minimize_all_instances("Smart Concrete")
                bring_visible_windows_to_front("SunBrowser")
                tagu_json = True
                break

        if tagu_json:
            if COMPEIGN == "Qasim Ips" or COMPEIGN == "Muzammil Ips" or COMPEIGN == "Khalid Ips":
                json_paste(no_of_instances,True)
            elif COMPEIGN == "Sunny Ips":
                json_paste(no_of_instances,False)
                
            time.sleep(2)
            success_count = 0

        
            while success_count < no_of_instances:
                try:
                    if COMPEIGN == "Qasim Ips" or COMPEIGN == "Muzammil Ips" or COMPEIGN == "Khalid Ips":  
                        ready_for_ip_check_qasim(1)  # Run the function once per loop
                    elif COMPEIGN == "Sunny Ips":
                        ready_for_ip_check_sunny(1)
                    success_count = success_count + 1
                    print(f"Success {success_count}")
                except Exception as e:
                    print(f"Attempt: Error occurred - {e}")

                    
            time.sleep(0.5)
            instances = count_instances("SunBrowser")
            instances = instances-remaining
            if instances < no_of_instances:
                remaining_instances = no_of_instances-instances
                print("Number of Instances Remaining are ",remaining_instances)
                minimize_all_apps()
                for i in range(remaining_instances):
                    open_edit(15)


                minimize_all_apps()
                bring_window_to_front("SunBrowser")

                # ready_for_json(remaining_instances,instances)
                no_of_instances = remaining_instances
                remaining = instances
                continue
            else:
                winsound.Beep(1000,500)
                break
                




def ready_for_ip_check_sunny(n):
    is_json = 0
    for j in range(50):
        try:
            center = just_find('100.png')
            if center:
                 
                    json_down = (center.x,center.y+200)
                    pag.moveTo(json_down)
                    pag.click()
                    time.sleep(1)
                    pag.hotkey('ctrl','a')
                    pag.hotkey('ctrl','c')
                    time.sleep(0.2)

                    json_data = pyperclip.paste()
                    ip = extract_ip_address(json_data)
                    zipcode = extract_zip_code(json_data)
                    if ip:
                        
                        pass  # Convert JSON string to dictionary
                    else:
                        print("Couldnt find thee ippp")
                        print("this is json data ",json_data)
                        print("THis is ip",ip)
                        is_json = is_json +1
                        if is_json>10:
                            pag.hotkey('ctrl','w')
                            break
                        json_paste(1,False)
                        time.sleep(2)
                        continue # Get IP address
                    pyperclip.copy(ip)
                    result = json_ip_check(zipcode,ip)
                    if result == False:
                        bring_window_to_front("IP Checker - Profil")
                        time.sleep(0.2)
                        ip_result = check_ip_sunny("ios",False)
                        if ip_result == "red":
                            pag.moveTo(json_down)
                            pag.click()
                            pag.hotkey("ctrl",'w')
                            time.sleep(0.5)
                            break
                        else:
                            result = json_ip_check(zipcode,ip)
                            minimize_frontmost_sunbrowser()
                            time.sleep(1)
                            break
                    else:
                        minimize_frontmost_sunbrowser()
                        time.sleep(1)
                        break

            else:
                 print("Can't Find 100.png trying again")
        except Exception as e:
             print(e)


def ready_for_ip_check_qasim(n): 
    is_json = 0
    for j in range(50):
        try:
            center = just_find('100.png',5)
            if center is None:
                center = just_find('reload.png',5)
            if center:
                    
                json_down = (center.x,center.y+300)
                pag.moveTo(json_down)
                pag.click()
                time.sleep(1)
                pag.hotkey('ctrl','a')
                pag.hotkey('ctrl','c')
                time.sleep(0.2)

                json_data = pyperclip.paste()
                
                if is_valid_json(json_data):
                    
                    parsed_data = json.loads(json_data)
                    # Convert JSON string to dictionary
                else:
                    is_json = is_json +1
                    if is_json>10:
                        pag.hotkey('ctrl','w')
                        break
                    json_paste(1,True)
                    time.sleep(2)
                    continue
                ip = parsed_data.get("query")  # Get IP address
                zipcode = parsed_data.get("zip")
                pyperclip.copy(ip)
                result = json_ip_check(zipcode,ip)
                if result == False:
                    bring_window_to_front("IP Checker")
                    time.sleep(0.2)
                    ip_result = check_ip_qasim("ios",False)
                    if ip_result == "red":
                        pag.moveTo(json_down)
                        pag.click()
                        pag.hotkey("ctrl",'w')
                        time.sleep(0.5)
                        break
                    else:
                        result = json_ip_check(zipcode,ip)
                        print("Again checked the new checked ip in valid ips and added it in pasting_ips")
                        minimize_frontmost_sunbrowser()
                        time.sleep(1)
                        break
                else:
                    minimize_frontmost_sunbrowser()
                    time.sleep(1)
                    break

            else:
                 print("Can't find 100.png or Reload")
        except Exception as e:
             print(e)


def json_paste(n,find_through_reload):
    
    for j in range(n):
        if find_through_reload:
             tries = 5
        else:
             tries = 30

        #To cancel checking 100 and 95 75 in huma ips cz her is random resolution
        if COMPEIGN == "Huma Ips":
             tries = 0
        for i in range(tries):
            try:
                reso = locate_image_on_screen("100.png",0.95)       
                reso_centre = pag.center(reso)
                new_center = (reso_centre.x-20,reso_centre.y-40) 
                pag.moveTo(new_center)
                pag.click()

                time.sleep(0.1)
                pag.press("backspace")
                if COMPEIGN == "Qasim Ips" or COMPEIGN == "Muzammil Ips" or COMPEIGN == "Khalid Ips" or COMPEIGN == "Huma Ips":
                    pyperclip.copy(Json_qasim)
                elif COMPEIGN == "Sunny Ips":
                    pyperclip.copy(Json_sunny)
                     
                pag.hotkey("ctrl","v")
                time.sleep(0.1)
                pag.press("enter")
                time.sleep(0.1)
                pag.press("enter")
                find_through_reload = False
                break
            except Exception as e:
                print(e)



            try:
                result = find_and_click("95.png",2,0.95)
                if result:
                        
                    for i in range(30):
                        try:
                            time.sleep(0.3)
                            reso = locate_image_on_screen("100-2.png",0.95)       
                            reso_centre = pag.center(reso)
                            pag.moveTo(reso_centre)
                            pag.click()
                            pag.move(300,0,0.5)
                            break
                        except:
                            pass
                    continue
            except Exception as e:
                print(e)




            try:
                result = find_and_click("75.png",2,0.9)
                if not result:
                    result = find_and_click("75-2.png",2,0.95)
                if result:
                        
                
                    for i in range(30):
                        try:
                            time.sleep(0.3)
                            reso = locate_image_on_screen("100-2.png",0.95)       
                            reso_centre = pag.center(reso)
                            pag.moveTo(reso_centre)
                            pag.click()
                            pag.move(300,0,0.5)
                            break
                        except:
                            pass
                    continue    
            except Exception as e:
                print(e)
        if find_through_reload:
            for i in range(20):
                try:
                    reso = locate_image_on_screen("reload.png")       
                    reso_centre = pag.center(reso)
                    new_center = (reso_centre.x+180,reso_centre.y) 
                    pag.moveTo(new_center)
                    pag.click()
                    time.sleep(0.1)
                    pag.press("backspace")
                    if COMPEIGN == "Qasim Ips" or COMPEIGN == "Muzammil Ips" or COMPEIGN == "Khalid Ips" or COMPEIGN == "Huma Ips":
                        pyperclip.copy(Json_qasim)
                    elif COMPEIGN == "Sunny Ips":
                        pyperclip.copy(Json_sunny)
                     
                    pag.hotkey("ctrl","v")
                    time.sleep(0.1)
                    pag.press("enter")
                    time.sleep(0.1)
                    pag.press("enter")
                    
                    break
                except Exception as e:
                    print(e)

        time.sleep(3)
        if j == n - 1:  # Skip Alt+Tab on the last iteration
            pag.keyDown("alt")
            for i in range(j):
                pag.press("tab")
                #  time.sleep(0.05)
            pag.keyUp("alt")
    
        else:
             
            pag.keyDown("alt")
            for i in range(j+1):
                pag.press("tab")
                #  time.sleep(0.05)
            pag.keyUp("alt")
    

def ip_check(n):
    flagi = False
    for j in range(n):
        for i in range(5):
            try:
                reso = locate_image_on_screen("100.png")       
                reso_centre = pag.center(reso)
                new_center = (reso_centre.x-200,reso_centre.y+40) 
                new_center2 = (reso_centre.x-200,reso_centre.y+100) 
                minimize = (reso_centre.x+100,reso_centre.y-80) 
                pag.moveTo(new_center)
                pag.click()
               
                break
            except Exception as e:
                print(e)

        time.sleep(1)
        for i in range(30):
            try:
                    
                reso = locate_image_on_screen("query.png")       
                reso_centre = pag.center(reso)
                fina = (reso_centre.x+100,reso_centre.y)
                pag.moveTo(fina)
                time.sleep(0.1)
                pag.mouseDown()
                time.sleep(1.5)
                pag.hotkey("ctrl","c")
                pag.mouseUp()
                flagi = True
                break
            except:
                 pass

        if flagi:
            flagi = False
            result = check_ip_sunny()
            if result == "red":
                for i in range(5):
                    time.sleep(0.1)
                    try:
                                
                                whilets = locate_image_on_screen("cross.png",0.9)
                                res828_centre = pag.center(whilets)
                                pag.moveTo(res828_centre)
                                pag.click()
                                pyperclip.copy("q")
                                break
                    except:
                                pass
            elif result == "green":
                for i in range(5):
                    time.sleep(0.1)
                    try:
                                
                                
                                pag.moveTo(minimize)
                                pag.click()
                                # valid_ips.append(pyperclip.paste())
                                # print(valid_ips)
                                break
                    except:
                                pass


def run_link(n):
    for j in range(n):
        for i in range(30):
            try:
                reso = locate_image_on_screen("extension.png")       
                reso_centre = pag.center(reso)
        
                pag.moveTo(reso_centre)
                pag.click()
                flagi = True
                break
            except Exception as e:
                print(e)
        for i in range(20):
            try:
                reso = locate_image_on_screen("clear_data.png")       
                reso_centre = pag.center(reso)
        
                pag.moveTo(reso_centre)
                pag.click()
                flagi = True
                break
            except Exception as e:
                print(e)
       
        
             
        for i in range(30):
                try:
                    reso = locate_image_on_screen("all_data.png")       
                    reso_centre = pag.center(reso)
                    pag.moveTo(reso_centre)
                    pag.click()
                    clear = (reso_centre.x+120,reso_centre.y+240)
                    pag.moveTo(clear)
                    time.sleep(0.1)
                    pag.click()
                    # time.sleep(0.1)
                    break
                except Exception as e:
                    print(e)
            

        
        for i in range(30):
            try:
                reso = locate_image_on_screen("plus.png")       
                reso_centre = pag.center(reso)
                pag.moveTo(reso_centre)
                pag.click()
                time.sleep(3)
                new_center = (reso_centre.x-20,reso_centre.y+40) 
                pag.moveTo(new_center)
                pag.click()

                #Very Sensitive Code
                if COMPEIGN == "Qasim Ips":
                    pyperclip.copy(Link_qasim)
                elif COMPEIGN == "Sunny Ips":
                    pyperclip.copy(Link_sunny)
                elif COMPEIGN == "Huma Ips":
                    pyperclip.copy(Link_huma)
                elif COMPEIGN == "Muzammil Ips":
                    pyperclip.copy(Link_muzammil)
                elif COMPEIGN == "Khalid Ips":
                    pyperclip.copy(Link_Khalid)
                     
                pag.hotkey("ctrl","v")
                time.sleep(0.3)
                print(pyperclip.paste()," This working link is going to be pasted ")
                pag.press("enter")
                break
            except Exception as e:
                print(e)
        
        time.sleep(1)
            
        if j == n - 1:  # Skip Alt+Tab on the last iteration
            pag.keyDown("alt")
            for i in range(j):
                pag.press("tab")
                time.sleep(0.1)
            pag.keyUp("alt")
    
        else:
             
            pag.keyDown("alt")
            for i in range(j+1):
                pag.press("tab")
                time.sleep(0.1)
            pag.keyUp("alt")
    

def check_concrete_qasim():
    global pasting_ips
    reload_time = 0
    is_reload2 = False
    closing = False
    for i in range(100):
            for i in range(15):
                try:
                    result = locate_image_on_screen("red_arrow.png")
                    if result:
                        center = pag.center(result)
                        pag.moveTo(center)
                        pag.click()
                        time.sleep(5)
                        minimize_frontmost_sunbrowser()
                        return True
                except:
                    pass


            
            try:
                result = find_and_click("95.png",2,0.95)
                if result:
                        
                    for i in range(30):
                        try:
                            time.sleep(0.3)
                            reso = locate_image_on_screen("100-2.png",0.95)       
                            reso_centre = pag.center(reso)
                            pag.moveTo(reso_centre)
                            pag.click()
                            pag.move(300,0,0.5)
                            break
                        except:
                            pass
                    continue
            except Exception as e:
                print(e)

            try:
                result = find_and_click("75.png",2,0.95)
                if result:
                        
                
                    for i in range(30):
                        try:
                            time.sleep(0.3)
                            reso = locate_image_on_screen("100-2.png",0.95)       
                            reso_centre = pag.center(reso)
                            pag.moveTo(reso_centre)
                            pag.click()
                            pag.move(300,0,0.5)
                            break
                        except:
                            pass
                    continue    
            except Exception as e:
                print(e)



            try:
                time.sleep(0.2)
                result = locate_image_on_screen("no_fb_work.png")
                if result:
                    closing = True
                    break
            except:
                pass
            try:
                time.sleep(0.2)
                result = locate_image_on_screen("alert.png")
                if result:
                    closing = True
                    break
            except:
                pass

            try :
                result = locate_image_on_screen("link_crash.png")
                if result:
                    find_and_click("link_crash.png")
                    closing = True
                    break
            except:
                 pass
            
            
            
            try :
                if reload_time > 2:
                    closing = True
                    break
                result = locate_image_on_screen("sad_face.png")
                if not result:
                     result = locate_image_on_screen("sad_face2.png")

                if result:
                    print("Found Sad Face now finding Reload 2")
                    for i in range(15):
                        result = locate_image_on_screen("reload2.png")
                        if result:
                             
                            reload_time = reload_time+1
                            find_and_click("reload2.png")
                            time.sleep(5)
                            is_reload2 = True
                            break
                        else:
                             print("Can't find Reload 2")

                    if is_reload2:
                        is_reload2 = False
                        continue
                    else:
                        closing = True
                        break
                         
            except:
                 pass
            
            try :
                result = locate_image_on_screen("reload_cross.png")
                if result:
                    find_and_click("reload_cross.png",50,0.95)
                    find_and_click("reload.png")
                    pyautogui.moveRel(0, 40, duration=0.1)
                    time.sleep(5)
                    break
            except:
                 pass
            
            try :
                result = locate_image_on_screen("white.png",0.98)
                if result:
                    find_and_click("reload.png")
                    pyautogui.moveRel(0, 40, duration=0.1)
                    time.sleep(5)
            except:
                 pass
    
    if closing:
        for i in range(30):
            tag = False
            pyperclip.copy(" ")
            try:
                reso = locate_image_on_screen("reload.png")       
                reso_centre = pag.center(reso)
                json_up = (reso_centre.x,reso_centre.y-25) 
                ad = (reso_centre.x+150,reso_centre.y-25) 
                ad2 = (reso_centre.x+150,reso_centre.y+200) 
                json_dowm = (reso_centre.x,reso_centre.y+230) 
                pag.moveTo(json_up)
                pag.click()
                time.sleep(0.5)
                pag.moveTo(json_dowm)
                pag.click()
                pag.hotkey('ctrl','a')
                pag.hotkey('ctrl','c')
                time.sleep(0.5)
                json_data = pyperclip.paste()

                if is_valid_json(json_data):
                 
                    parsed_data = json.loads(json_data)
                else:
                     continue
                
                ip = parsed_data.get("query")
                for item in pasting_ips:
                    if ip == item["ip"]:
                         pasting_ips.remove(item)
                         break
            
                pag.click()
                time.sleep(1)
                pag.hotkey("ctrl","w")
                time.sleep(0.2)
                pag.hotkey("ctrl","w")
                break
            except Exception as e:
                print(e)
         
def check_concrete_sunny():
    reload_time = 0
    is_done = False
    gotta_continue = False
    is_reload2 = False
    for i in range(50):
            for i in range(15):
                try:
                    time.sleep(0.2)
                    result = locate_image_on_screen("concrete.png")
                    if result:
                        minimize_frontmost_sunbrowser()
                        return True
                except:
                    pass
                try:
                    time.sleep(0.2)
                    result = locate_image_on_screen("concrete2.png")
                    if result:
                        minimize_frontmost_sunbrowser()
                        return True
                except:
                    pass
            
            
            try:
                result = find_and_click("95.png",2,0.95)
                if result:
                        
                    for i in range(30):
                        try:
                            time.sleep(0.3)
                            reso = locate_image_on_screen("100-2.png",0.95)       
                            reso_centre = pag.center(reso)
                            pag.moveTo(reso_centre)
                            pag.click()
                            pag.move(300,0,0.5)
                            break
                        except:
                            pass
                    continue
            except Exception as e:
                print(e)

            try:
                result = find_and_click("75.png",2,0.95)
                if result:
                        
                
                    for i in range(30):
                        try:
                            time.sleep(0.3)
                            reso = locate_image_on_screen("100-2.png",0.95)       
                            reso_centre = pag.center(reso)
                            pag.moveTo(reso_centre)
                            pag.click()
                            pag.move(300,0,0.5)
                            break
                        except:
                            pass
                    continue    
            except Exception as e:
                print(e)



            try:
                time.sleep(0.2)
                result = locate_image_on_screen("no_fb_work.png")
                if result:
                    pag.hotkey("ctrl","w")
                    time.sleep(0.2)
                    pag.hotkey("ctrl","w")
                    return False
            except:
                pass
            try:
                time.sleep(0.2)
                result = locate_image_on_screen("alert.png")
                if result:
                    pag.hotkey("ctrl","w")
                    time.sleep(0.2)
                    pag.hotkey("ctrl","w")
                    return False
            except:
                pass

            try :
                result = locate_image_on_screen("link_crash.png")
                if result:
                    find_and_click("link_crash.png")
                    pag.hotkey("ctrl","w")
                    time.sleep(0.2)
                    pag.hotkey("ctrl","w")
                    return False
            except:
                 pass
            
            try :
                if reload_time > 2:
                    return False
                result = locate_image_on_screen("sad_face.png")
                if not result:
                     result = locate_image_on_screen("sad_face2.png")
                     if not result:
                          result = locate_image_on_screen("sad_statement.png")

                if result:
                    print("Found Sad Face now finding Reload 2")
                    for i in range(15):
                        result = locate_image_on_screen("reload2.png")
                        if result:
                             
                            reload_time = reload_time+1
                            find_and_click("reload2.png")
                            time.sleep(5)
                            is_reload2 = True
                            break
                        else:
                             print("Can't find Reload 2")

                    if is_reload2:
                        is_reload2 = False
                        continue
                    else:
                        return False
                         
            except:
                 pass
            try :
                result = locate_image_on_screen("white.png",0.98)
                if result:
                    find_and_click("reload.png")
                    time.sleep(7)
            except:
                 pass
    return False       
        
            



def fb_link_sunny():
    flaag = False


    for i in range(100):
        minimize_all_instances("lm.facebook")
        try:
            
            install = locate_image_on_screen("install.png")
            app = locate_image_on_screen("open_in_app.png")
            if install or app:
                for i in range(25):
                    if install:
                         
                        find_and_click("install.png")
                        time.sleep(1)
                        result = just_find("install2.png")
                        if result:
                            pag.moveTo(result)
                            time.sleep(1)
                            pag.click()
                            time.sleep(1)
                            flaag = True
                            break  
                    else:
                        find_and_click("open_in_app.png")
                        flaag = True
                        break
                    
                    
                    
                break             
        except Exception as e:  
             print(e)
        
        

        #Forr Bypassss
        try:
             bypass = locate_image_on_screen("bypass.png")
             if bypass:
                  break
        except:
             pass


    for i in range(50):
        
        time.sleep(0.5)
        for i in range(50):
            minimize_all_instances("roofingrates")
            try:
                  
                loc = just_find("concrete.png")
                break
            except:
                  pass
            try:
                  loc = just_find("concrete2.png")
                  break
            except:
                  pass
                  
        date = (loc.x,loc.y+23)
        pag.moveTo(date)
        pag.click()
        pag.rightClick()
        result = find_and_click("fb_small.png",5)
        if result:
             time.sleep(2)
             current_x, current_y = pyautogui.position()
             break
        
    for i in range(100):
        minimize_all_instances("roofingrates")
        time.sleep(4)
        try:
             loc = locate_image_on_screen("sad_fb.png")
             if loc:
                 time.sleep(0.5)
                 pag.hotkey('ctrl','w')
                 time.sleep(0.5)
                 pag.hotkey('ctrl','w')
                 time.sleep(0.5)
                 pag.hotkey('ctrl','w')
                 return False
        except:
             pass
        pyautogui.moveTo(current_x, current_y)
        pag.rightClick()
        result = find_and_click("copy_linkaddress.png",5)
        if result:
            result2 = copy()
            if result2:
                 time.sleep(0.5)
                 pag.hotkey('ctrl','w')
                 if flaag:
                    time.sleep(0.2)
                    pag.hotkey('ctrl','w')
                 break
        else:
             find_and_click("reload_fb.png")
             time.sleep(5)
          
    for i in range(30):
            try:
                reso = locate_image_on_screen("plus.png")       
                reso_centre = pag.center(reso)
                pag.moveTo(reso_centre)
                pag.click()
                time.sleep(3)
                new_center = (reso_centre.x-20,reso_centre.y+40) 
                pag.moveTo(new_center)
                pag.click()
                pag.hotkey("ctrl","v")
                time.sleep(0.3)
                pag.press("enter")
                time.sleep(4)
                minimize_frontmost_sunbrowser()
                break
            except Exception as e:
                print(e)





def paste_ips_qasim(do_green,do_white):
    tag = False
    closing = False
    gray_no = 0
    do_further = False
    reload_time = 0
    for i in range(100):
            for i in range(7):
                try:
                    result = locate_image_on_screen("related_searches_qasim.png")
                    
                    if result:
                        tag = True
                        do_further = True
                        print("FOUNDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD related searches")
                        break

                except:
                    pass
                try:
                    result = locate_image_on_screen("related_searches2_qasim.png")
                    
                    if result:
                        tag = True
                        do_further = True
                        print("FOUNDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD related searches 2")
                        break
                except:
                    pass
            if tag:
                tag = False
                break

            #Checking if the percentage of display is not 100
            try:
                result = find_and_click("95.png",2,0.95)
                if result:
                        
                    for i in range(30):
                        try:
                            time.sleep(0.3)
                            reso = locate_image_on_screen("100-2.png",0.95)       
                            reso_centre = pag.center(reso)
                            pag.moveTo(reso_centre)
                            pag.click()
                            pag.move(300,0,0.5)
                            break
                        except:
                            pass
                    continue
            except Exception as e:
                print(e)

            try:
                result = find_and_click("75.png",2,0.95)
                if result:
                        
                
                    for i in range(30):
                        try:
                            time.sleep(0.3)
                            reso = locate_image_on_screen("100-2.png",0.95)       
                            reso_centre = pag.center(reso)
                            pag.moveTo(reso_centre)
                            pag.click()
                            pag.move(300,0,0.5)
                            break
                        except:
                            pass
                    continue    
            except Exception as e:
                print(e)
            
            try:
                time.sleep(0.2)
                result = locate_image_on_screen("alert.png",0.9)
                
                if result:
                    print("FOUNDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD alrt")
                    closing = True
                    break
            except:
                pass
            try:
                time.sleep(0.2)
                result = locate_image_on_screen("content_blocked.png",0.9)
                
                if result:
                    print("FOUNDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD content_blocked")
                    closing = True
                    break
            except:
                pass

            
            try :
                if reload_time > 2:
                    closing = True
                    break
                result = locate_image_on_screen("sad_face.png")
                if not result:
                     result = locate_image_on_screen("sad_face2.png")

                if result:
                    print("Found Sad Face now finding Reload 2")
                    for i in range(15):
                        result = locate_image_on_screen("reload2.png")
                        if result:
                             
                            reload_time = reload_time+1
                            find_and_click("reload2.png")
                            time.sleep(5)
                            is_reload2 = True
                            break
                        else:
                             print("Can't find Reload 2")

                    if is_reload2:
                        is_reload2 = False
                        continue
                    else:
                        closing = True
                        break
                         
            except:
                 pass
            try :
                result = locate_image_on_screen("gray.png",0.98)
                
                if result:
                    print("FOUNDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD")
                    print("thisssssssssssssssssssssssssssssssssssss")
                    gray_no = gray_no + 1
                    if gray_no == 4:
                         break
                    find_and_click("reload.png",100,0.96)
                    pyautogui.moveRel(0, 40, duration=0.1)
                    time.sleep(10)
            except:
                 pass
            
    
    if closing:
        for i in range(30):
            tag = False
            pyperclip.copy(" ")
            try:
                minimize_frontmost_sunbrowser()
                break
            except Exception as e:
                print(e)
         
    if do_further:
        for i in range(30):
                tag = False
                pyperclip.copy(" ")
                try:
                    if gray_no == 2:
                        minimize_frontmost_sunbrowser()
                        break
                    reso = locate_image_on_screen("reload.png")       
                    if reso:
                        reso_centre = pag.center(reso)
                        json_up = (reso_centre.x,reso_centre.y-25) 
                        ad = (reso_centre.x+150,reso_centre.y-25) 
                        ad2 = (reso_centre.x+150,reso_centre.y+200) 
                        json_dowm = (reso_centre.x,reso_centre.y+230) 
                        pag.moveTo(json_up)
                        pag.click()
                        time.sleep(0.5)
                        pag.moveTo(json_dowm)
                        pag.click()
                        pag.hotkey('ctrl','a')
                        pag.hotkey('ctrl','c')
                        time.sleep(0.5)
                        json_data = pyperclip.paste()

                        if is_valid_json(json_data):
                        
                            parsed_data = json.loads(json_data)
                        else:
                            continue
                        
                        ip = parsed_data.get("query")
                        result = deciding_color_of_ips_qasim(ip,do_green,do_white)
                        
                            
                        pag.moveTo(ad)
                        time.sleep(0.5)
                        pag.click()
                        time.sleep(0.5)
                        pag.moveTo(ad2)
                        time.sleep(0.2)
                        pag.scroll(-200)
                        if result == "whiteip":
                            time.sleep(20)
                            pag.hotkey("ctrl","w")
                            time.sleep(0.2)
                            pag.hotkey("ctrl","w")
                            time.sleep(0.2)
                            pag.hotkey("ctrl","w")
                            break

                        time.sleep(0.5)
                        pag.scroll(random.randint(-200,-50))
                        time.sleep(0.5)
                        pag.click()
                        time.sleep(0.3)
                        minimize_frontmost_sunbrowser()
                        break
                except Exception as e:
                    print(e)

def paste_ips_sunny(do_green):

    reload_time = 0
    tag = False
    closing = False
    gray_no = 0
    check_status = False
    gotta_continue = False
    for i in range(100):
            for i in range(15):
                try:
                    time.sleep(0.2)
                    print("Finding related searhes sunny")
                    result = locate_image_on_screen("related_searches_sunny.png")
                    
                    if result:
                        tag = True
                        check_status = True
                        print("FOUNDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD related searches")
                        break

                except:
                    pass
                try:
                    time.sleep(0.2)
                    print("Finding related searhes sunny2")
                    result = locate_image_on_screen("related_searches2_sunny.png")
                    
                    if result:
                        tag = True
                        check_status = True
                        print("FOUNDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD related searches 2")
                        break
                except:
                    pass
            if tag:
                tag = False
                break
            

            try:
                result = find_and_click("95.png",2,0.95)
                if result:
                        
                    for i in range(30):
                        try:
                            time.sleep(0.3)
                            reso = locate_image_on_screen("100-2.png",0.95)       
                            reso_centre = pag.center(reso)
                            pag.moveTo(reso_centre)
                            pag.click()
                            pag.move(300,0,0.5)
                            break
                        except:
                            pass
                    continue
            except Exception as e:
                print(e)

            try:
                result = find_and_click("75.png",2,0.95)
                if result:
                        
                
                    for i in range(30):
                        try:
                            time.sleep(0.3)
                            reso = locate_image_on_screen("100-2.png",0.95)       
                            reso_centre = pag.center(reso)
                            pag.moveTo(reso_centre)
                            pag.click()
                            pag.move(300,0,0.5)
                            break
                        except:
                            pass
                    continue    
            except Exception as e:
                print(e)







            try:
                time.sleep(0.2)
                result = locate_image_on_screen("no_fb_work.png",0.9)
                
                if result:
                    print("FOUNDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD no fb work")
                    closing = True
                    break
            except:
                pass
            try:
                time.sleep(0.2)
                result = locate_image_on_screen("alert.png",0.9)
                
                if result:
                    print("FOUNDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD alrt")
                    closing = True
                    break
            except:
                pass

            try :
                result = locate_image_on_screen("link_crash.png",0.9)
                
                if result:
                    print("FOUNDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD link crash")
                    find_and_click("link_crash.png")
                    closing = True
                    break
            except:
                 pass
            
            try :
                if reload_time > 2:
                    closing = True
                    break
                print("Going to find Sad_Face")
                result = locate_image_on_screen("sad_face.png")
                if not result:
                     print("Going to find sad face 2")
                     result = locate_image_on_screen("sad_face2.png")
                     if not result:
                          result = locate_image_on_screen("sad_statement.png")

                if result:
                    print("Found Sad Face now finding Reload 2")
                    for i in range(15):
                        result = locate_image_on_screen("reload2.png")
                        if result:
                            print("Found Reload 2")
                            reload_time = reload_time+1
                            find_and_click("reload2.png")
                            time.sleep(5)
                            is_reload2 = True
                            break
                        else:
                             print("Can't find Reload 2")

                    if is_reload2:
                        is_reload2 = False
                        continue
                    else:
                        closing = True
                        break
                         
            except:
                 pass
            try :
                result = locate_image_on_screen("gray_sunny.png",0.98)
                
                if result:
                    print("FOUNDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD")
                    print("thisssssssssssssssssssssssssssssssssssss")
                    gray_no = gray_no + 1
                    if gray_no == 2:
                         break
                    find_and_click("reload.png",100,0.96)
                    time.sleep(15)
            except:
                 pass
            
    
    if closing:
        for i in range(30):
            tag = False
            pyperclip.copy(" ")
            try:
                minimize_frontmost_sunbrowser()
                break
            except Exception as e:
                print(e)
         
    if check_status:
        for i in range(30):
                tag = False
                pyperclip.copy(" ")
                try:
                    if gray_no == 2:
                        minimize_frontmost_sunbrowser()
                        break
                    reso = locate_image_on_screen("reload.png")       
                    reso_centre = pag.center(reso)
                    json_up = (reso_centre.x,reso_centre.y-25) 
                    ad = (reso_centre.x+150,reso_centre.y-25) 
                    ad2 = (reso_centre.x+150,reso_centre.y+(random.randint(300,700))) 
                    json_dowm = (reso_centre.x,reso_centre.y+400) 
                    pag.moveTo(json_up)
                    pag.click()
                    time.sleep(0.5)
                    pag.moveTo(json_dowm)
                    pag.click()
                    pag.hotkey('ctrl','a')
                    pag.hotkey('ctrl','c')
                    time.sleep(0.5)
                    json_data = pyperclip.paste()

                    ip = extract_ip_address(json_data)
                    if ip:
                        
                        result = deciding_color_of_ips_sunny(ip,do_green)
                        
                            
                        pag.moveTo(ad)
                        time.sleep(0.5)
                        pag.click()
                        time.sleep(0.5)
                            
                        pag.moveTo(ad2)
                        time.sleep(0.5)
                        pag.scroll(random.randint(-200,-50))
                        time.sleep(0.5)
                        pag.click()
                        time.sleep(0.3)
                        minimize_frontmost_sunbrowser()
                        break
                    else:
                        continue
                except Exception as e:
                    print(e)



def paste_ips_in_sheet():
    bring_all_instances_to_front("Ads ")
    bring_all_instances_to_front("TN ")
    for i in range(30):
            try:
                print("Going to try")
                if COMPEIGN == "Qasim Ips" :
                    print("Finding qasim sheet")
                    reso = locate_image_on_screen("qasim_sheet.png")       
                elif COMPEIGN == "Sunny Ips":
                    print("Finding Sunny SHeet")
                    reso = locate_image_on_screen("ali_hasnain_sheet.png")      
                elif COMPEIGN == "Muzammil Ips" or COMPEIGN == "Khalid Ips":
                    print("Finding Muzammil SHeet")
                    reso = locate_image_on_screen("muzammil_sheet.png")    
                elif COMPEIGN == "Khalid Ips":
                    print("Finding Khalid SHeet")
                    reso = locate_image_on_screen("khalid_sheet.png")    


                print(reso)
                if reso:
                     
                    reso_centre = pag.center(reso)
                    box = (reso_centre.x,reso_centre.y+50) 
                    pag.moveTo(box)
                    pag.click()


                    for item in pasting_ips:

                        for i in range(100):
                            ip_copied = ""
                            for attempt in range(3):  # Try copying up to 3 times if empty
                                pag.hotkey("ctrl", "c")
                                time.sleep(0.1)
                                ip_copied = pyperclip.paste().strip()

                                if ip_copied:  # If valid data is copied, break out of retry loop
                                    break
                            ip_copied = pyperclip.paste()
                            if not ip_copied.strip():  
                                color_of_cell = just_find("purple_cell.png",2)
                                if not color_of_cell:
                                    color_of_cell = just_find("blue_cell.png",2)
                                    if not color_of_cell:
                                        break
                                    else:
                                        pass
                                else:
                                    pass
                            pag.press("down")
                            time.sleep(0.3)



                        ip = item["ip"]
                        ip_type = item["type"]
                        status = item["status"]
                        print(ip," is the ip working and going to be checked yes or not")
                        if status == "YES":
                            print(ip," is the ip YES")
                            if ip_type == "greenip":
                                pyperclip.copy(ip)
                                pag.hotkey('ctrl','v')  # Type IP  # Move to the next row
                                current_x,current_y = pag.position()
                                time.sleep(1)
                                find_and_click("paint.png",100,0.96)
                                find_and_click("green_circle.png",100,0.98)
                                time.sleep(1)
                                pag.moveTo(current_x,current_y)
                                time.sleep(0.2)
                                pag.click()

                            elif ip_type == "whiteip":
                                pyperclip.copy(ip)
                                pag.hotkey('ctrl','v')  # Type IP  # Move to the next row
                                current_x,current_y = pag.position()
                                time.sleep(1)
                                find_and_click("paint.png",100,0.96)
                                find_and_click("white_circle.png",100,0.96)
                                time.sleep(1)
                                pag.moveTo(current_x,current_y)
                                time.sleep(0.2)
                                pag.click()

                            elif ip_type == "yellowip":
                                pyperclip.copy(ip)
                                pag.hotkey('ctrl','v')  # Type IP # Move to the next row
                                time.sleep(0.2)
                        else:
                            print(f"{ip} Status is NOT")
                    break    
                else:
                     print("Can't find ",COMPEIGN," name in sheet")
                     time.sleep(0.3)
                     continue
            except Exception as e:
                print(e)
            

def deciding_color_of_ips_qasim(ip,do_green,do_white):
            global pasting_ips, Ios_Green_Ips, Android_Green_Ips, Window_Mac_Green_Ips

            for item in pasting_ips:
                if item["ip"] == ip:
                    item["status"] = "YES"
                    zipcode = item["zip"]
                    ops = item["ops"]

                    green_ip_exists = any(item["type"] == "greenip" for item in pasting_ips)

                    if not green_ip_exists and do_green:
                        if Ios_Green_Ips < 11 and ops == "ios" and is_zipcode(zipcode):
                            
                            item["type"] = "greenip"
                            Ios_Green_Ips = Ios_Green_Ips + 1
                            
                            save_config()


                        elif Android_Green_Ips < 5 and ops == "android" and is_zipcode(zipcode):
                            
                            item["type"] = "greenip"
                            Android_Green_Ips = Android_Green_Ips + 1
                            
                            save_config()



                        elif Window_Mac_Green_Ips < 2 and ops == "window" and is_zipcode(zipcode):
                            
                            item["type"] = "greenip" 
                            Window_Mac_Green_Ips = Window_Mac_Green_Ips + 1
                            save_config()

                        else:
                            item["type"] = "yellowip"

                    else:
                         item["type"] = "yellowip"
                    
                    if do_white:
                         
                        white_ip_exists = any(item["type"] == "whiteip" for item in pasting_ips)

                        if not white_ip_exists:
                            yellow_ips = [item for item in pasting_ips if item["type"] == "yellowip"]
                            
                            if yellow_ips:
                                random.choice(yellow_ips)["type"] = "whiteip"
                                return "whiteip"
                            
                    else:
                         return "yellowip"

def deciding_color_of_ips_sunny(ip,do_green):
            global pasting_ips, Ios_Green_Ips, Android_Green_Ips, Window_Mac_Green_Ips

            for item in pasting_ips:
                if item["ip"] == ip:
                    item["status"] = "YES"
                    zipcode = item["zip"]

                    green_ip_exists = any(item["type"] == "greenip" for item in pasting_ips)

                    if not green_ip_exists and do_green:
                        if is_zipcode(zipcode):
                             item["type"] = "greenip"

                        else:
                            item["type"] = "yellowip"

                    else:
                         item["type"] = "yellowip"




def final_deciding_colors_of_ips_qasim(do_green):

    global Ios_Green_Ips,Android_Green_Ips,Window_Mac_Green_Ips
     
    green_ip_exists = any(item["type"] == "greenip" for item in pasting_ips)

    print("DOING FINALL DECIDING GREEN IP")
    print(green_ip_exists," is the result of if any green ip exists")
    
    if not green_ip_exists and do_green:
        # Prioritize selecting a 'yellowip' based on 'ops' type
        if Ios_Green_Ips < 11:
            eligible_yellow_ips = [item for item in pasting_ips if item["type"] == "yellowip" and item["ops"] == "ios"]
            Ios_Green_Ips = Ios_Green_Ips + 1
            save_config()

        elif Android_Green_Ips < 5:
            eligible_yellow_ips = [item for item in pasting_ips if item["type"] == "yellowip" and item["ops"] == "android"]
            Android_Green_Ips = Android_Green_Ips + 1
            save_config()
        elif Window_Mac_Green_Ips < 2:
            eligible_yellow_ips = [item for item in pasting_ips if item["type"] == "yellowip" and item["ops"] == "window"]
            Window_Mac_Green_Ips = Window_Mac_Green_Ips + 1
            save_config()

        else:
            eligible_yellow_ips = []

        # If we found eligible yellow IPs, randomly select one and make it green
        if eligible_yellow_ips:
            random.choice(eligible_yellow_ips)["type"] = "greenip"    

            print(pasting_ips)

def final_deciding_colors_of_ips_sunny(do_green):

    global Ios_Green_Ips,Android_Green_Ips,Window_Mac_Green_Ips
     
    green_ip_exists = any(item["type"] == "greenip" for item in pasting_ips)
    
    if not green_ip_exists and do_green:

        eligible_yellow_ips = [item for item in pasting_ips if item["type"] == "yellowip"]


        # If we found eligible yellow IPs, randomly select one and make it green
        if eligible_yellow_ips:
            random.choice(eligible_yellow_ips)["type"] = "greenip"    



def json_ip_check(zipcode,ip):
    global pasting_ips
    for items in valid_ips:
        print(ip)
        print(items["ip"])
        print(ip == items["ip"])
        if ip == items["ip"]:
            ops = items["os"]
            valid_ips.remove(items)
            print(f"{ip} is removed remainings are {valid_ips}")

            pasting_ips.append({"type": "none", "ip": ip, "status": "NO","ops":ops,"zip":zipcode})
            winsound.Beep(1000,500)

            return True

    return False

def is_zipcode(zipcode = ""):
     if zipcode == "":

        zipcode = pyperclip.paste()
     result = find_nearby_zipcodes_with_beep("Home Leads.csv",zipcode)
     if result:
          return True
     else:
          return False

def change_excel():
    try:

        global resolution_1
        global resolution_2
        df["proxy"] = [modify_customer_section(row, idx) for idx, row in enumerate(df["proxy"])]
        df["ua"] = [ change_user_agent() for i in enumerate(df["ua"])]
        df["cookie"] = " "
        df["resolution"] = df["resolution"].apply(lambda x: resolution_2 if x == resolution_1 else resolution_1)
        df.to_excel(file_path, index=False)
        winsound.Beep(1000,500)
    except:
        pass


def gui():
    global host,Port,users,password,proxy
    """Creates a popup to select Green IP, White IP, and a number (1-5), then calls edit()."""
    
    def on_confirm():
        global COMPEIGN
        global host,Port,users,password,proxy

        proxy = proxy_value.get()
        host = host2.get()
        Port = Port2.get()
        users = users2.get()
        password = password2.get()

        if compeign.get() == "Please Select":
             number_dropdown2.configure(fg_color = "red")
             return False
        if compeign.get() == "Qasim Ips" or compeign.get() == "Huma Ips"or compeign.get() == "Muzammil Ips"or compeign.get() == "Khalid Ips":
            green_choice = green_var.get() == "Yes"  # Convert to True/False
            white_choice = white_var.get() == "Yes" 
        elif compeign.get() == "Sunny Ips":
             green_choice = green_var.get() == "Yes"
             white_choice = False
        selected_number = number_var.get()
        selected_number = int(selected_number)
        COMPEIGN = compeign.get()
        minimize_all_instances("Select IP Type")
        edit_long(selected_number,green_choice,white_choice)


    def disable_white(choice):
        if choice == "Sunny Ips":
              white_yes.configure(state = "disabled")
              white_no.configure(state = "disabled")
        else:
              white_yes.configure(state = "normal")
              white_no.configure(state = "normal")
        

        if choice == "Sunny Ips":
             working_link_tk.set(Link_sunny)
        elif choice == "Qasim Ips":
             working_link_tk.set(Link_qasim)
        elif choice == "Huma Ips":
             working_link_tk.set(Link_huma)
        elif choice == "Muzammil Ips":
             working_link_tk.set(Link_muzammil)
        elif choice == "Khalid Ips":
             working_link_tk.set(Link_Khalid)
         


    proxy_presets = {
    "Thunder Proxy": {
        "host": "gw.thunderproxy.net",
        "port": "5959",
        "username": "PcuMyweQ9tMrFl80Ef-res-ROW-sid-31937886",
        "password": "LMx8A52VxYC35Ua"
    },
    "Premium Proxy": {
        "host": "us.premium-residential.geonode.com",
        "port": "10800",
        "username": "geonode_MRe4DXEIEI-country=us",
        "password": "dd2808d7-8732-4523-9bc6-ab2977e28095"
    },
    "Pool Proxy (for Huma compeign)": {
        "host": "pool.infatica.io",
        "port": "10400",
        "username": "b93iXQBNI4y2PKwau2YH",
        "password": "RNW78Fm5"
    }
}


   # Function to load proxy values
    def load_proxy_values(choice):
        proxy = proxy_presets.get(choice, {})
        if proxy:
            host2.set(proxy["host"])
            Port2.set(proxy["port"])
            users2.set(proxy["username"])
            password2.set(proxy["password"])

    def toggle_proxy_inputs(choice):
        state = "normal" if choice == "Enable" else "disabled"
        for widget in proxy_frame.winfo_children():
            widget.configure(state=state)

    





    # Create the popup window
    root = ctk.CTk()
    root.title("Select IP Type")
    root.geometry("600x800")  
    root.resizable(False, False)

    host2 = tk.StringVar()
    host2.set(host)       # or "Enter host"
    Port2 = tk.StringVar()
    Port2.set(Port)       # or "Enter host"
    users2 = tk.StringVar()
    users2.set(users)       # or "Enter host"
    password2 = tk.StringVar()
    password2.set(password)       # or "Enter host"
    UUID_TK = tk.StringVar()
    UUID_TK.set(UUID)
    working_link_tk = tk.StringVar()
    working_link_tk.set("--------------------Working Link Will be Displayed here-------------")
    




    if is_allowed():
        title = ctk.CTkLabel(root,text="This Device is Allowed to use Automatic System",height=50)
    else:
        title = ctk.CTkLabel(root,text="This Device is NOT Allowed to use Automatic System")
    title.pack()
    

    title2 = ctk.CTkEntry(root,textvariable=UUID_TK,width=300)
    title2.pack()

    title3 = ctk.CTkEntry(root,textvariable = working_link_tk,width=500)
    title3.pack()

    # Green Selection (Yes/No)
    green_var = tk.StringVar(value="No")
    ctk.CTkLabel(root, text="Green IP:", font=("Arial", 14)).pack(pady=5)
    green_yes = ctk.CTkRadioButton(root, text="Yes", variable=green_var, value="Yes")
    green_no = ctk.CTkRadioButton(root, text="No", variable=green_var, value="No")
    green_yes.pack()
    green_no.pack()

    # White Selection (Yes/No)
    white_var = tk.StringVar(value="No")
    ctk.CTkLabel(root, text="White IP:", font=("Arial", 14)).pack(pady=5)
    white_yes = ctk.CTkRadioButton(root, text="Yes", variable=white_var, value="Yes")
    white_no = ctk.CTkRadioButton(root, text="No", variable=white_var, value="No")
    white_yes.pack()
    white_no.pack()

    # Number Selection (1-5)
    ctk.CTkLabel(root, text="Select Number:", font=("Arial", 14)).pack(pady=5)
    number_var = tk.StringVar(value="1")
    number_dropdown = ctk.CTkComboBox(root, values=["1", "2", "3", "4", "5", "6"], variable=number_var)
    number_dropdown.pack(pady=5)

    #Selection
    ctk.CTkLabel(root, text="Which Compeign:", font=("Arial", 14)).pack(pady=5)
    compeign = tk.StringVar(value="Please Select")
    number_dropdown2 = ctk.CTkComboBox(root, values=["Qasim Ips","Sunny Ips","Muzammil Ips","Huma Ips","Khalid Ips"], variable=compeign,command=disable_white)
    number_dropdown2.pack(pady=5)

    #Proxy Input
    ctk.CTkLabel(root, text="Proxy Settings:", font=("Arial", 14)).pack(pady=10)
    proxy_toggle = ctk.CTkComboBox(root, values=["Disable", "Enable"], command=toggle_proxy_inputs)
    proxy_toggle.set("Disable")
    proxy_toggle.pack(pady=5)

    # Frame for proxy inputs
    proxy_value = tk.StringVar(value = "Thunder Proxy")
    proxy_type_dropdown = ctk.CTkComboBox(root,variable=proxy_value,   values=["Thunder Proxy", "Premium Proxy","Pool Proxy (for Huma compeign)"], command=load_proxy_values)
    proxy_type_dropdown.pack(pady=5)

    # Proxy Input Frame
    proxy_frame = ctk.CTkFrame(root)
    proxy_frame.pack(pady=5, fill="x", padx=20)

    proxy_host = ctk.CTkEntry(proxy_frame, textvariable=host2)
    proxy_host.pack(pady=3)
    proxy_port = ctk.CTkEntry(proxy_frame, textvariable=Port2)
    proxy_port.pack(pady=3)
    proxy_user = ctk.CTkEntry(proxy_frame, textvariable=users2)
    proxy_user.pack(pady=3)
    proxy_pass = ctk.CTkEntry(proxy_frame, textvariable=password2)
    proxy_pass.pack(pady=3)

    # Initially disable
    toggle_proxy_inputs("Disable")






    # Confirm Button (Bigger & Centered)
    confirm_btn = ctk.CTkButton(root, text="Confirm Selection", command=on_confirm, font=("Arial", 16), width=220, height=45)
    if is_allowed():
        confirm_btn.pack(pady=15)

    root.mainloop()


# kb.add_hotkey("alt+e+i",lambda:edit())
# kb.add_hotkey("alt+e+p",lambda:open_edit())
# kb.add_hotkey("alt+i+1",lambda:edit_long(1))
# kb.add_hotkey("alt+i+2",lambda:edit_long(2))
# kb.add_hotkey("alt+i+3",lambda:edit_long(3))
# kb.add_hotkey("alt+i+4",lambda:edit_long(4))
# kb.add_hotkey("alt+i+5",lambda:edit_long(5))
# kb.add_hotkey("alt+i+6",lambda:edit_long(6))

# kb.add_hotkey("alt+c+i",lambda:createit("i","no"))
# kb.add_hotkey("alt+ctrl+q",lambda:copy_ios())
# kb.add_hotkey("alt+c+r",lambda:random_scroll())
# kb.add_hotkey("alt+c+q",lambda:ready_for_json(4))  
# kb.add_hotkey("alt+c+p",lambda:valid_ips.clear())
# kb.add_hotkey("alt+c+w",lambda:copy())  
# kb.add_hotkey("alt+c+k",lambda:check_concrete_sunny())  
# kb.add_hotkey("alt+q+w",lambda:checkipmanual())  
# kb.add_hotkey("alt+c+e",lambda:json_ip_check())  
# kb.add_hotkey("alt+z+m",lambda:paste_ips_sunny())  
# kb.add_hotkey("alt+z+n",lambda:paste_ips_in_sheet())  
# # kb.add_hotkey("alt+u+i",lambda:temporary())  
# kb.add_hotkey("alt+u+z",lambda:final_deciding_colors_of_ips_sunny())  
# kb.add_hotkey("alt+up+down",lambda:gui())  


# kb.add_hotkey("alt+j+1",lambda:json_paste(1))  
# kb.add_hotkey("alt+j+2",lambda:json_paste(2))  
# kb.add_hotkey("alt+j+3",lambda:json_paste(3))  
# kb.add_hotkey("alt+j+4",lambda:json_paste(4,True))  
# kb.add_hotkey("alt+j+5",lambda:json_paste(5))  
# kb.add_hotkey("alt+j+6",lambda:json_paste(6))  

# kb.add_hotkey("alt+o+1",lambda:ip_check(1))  
# kb.add_hotkey("alt+o+2",lambda:ip_check(2))  
# kb.add_hotkey("alt+o+3",lambda:ip_check(3))  
# kb.add_hotkey("alt+o+4",lambda:ip_check(4))  
# kb.add_hotkey("alt+o+5",lambda:ip_check(5))  
# kb.add_hotkey("alt+o+6",lambda:ip_check(6))  

# kb.add_hotkey("alt+l+1",lambda:run_link(1))  
# kb.add_hotkey("alt+l+2",lambda:run_link(2))  
# kb.add_hotkey("alt+l+3",lambda:run_link(3))  
# kb.add_hotkey("alt+l+4",lambda:run_link(4))  
# kb.add_hotkey("alt+l+5",lambda:run_link(5))  
# kb.add_hotkey("alt+l+6",lambda:run_link(6))  

# kb.add_hotkey("alt+b+2",lambda:fb_link_sunny())  
# kb.add_hotkey("alt+z+x",lambda:is_zipcode())  
# kb.add_hotkey("alt+m+n",lambda:change_excel())  


# uv = 1
# while True:
#     time.sleep(2)
#     print(f"IOS Proiles : {Ios_Edits}  \nAndroid Profiles : {Android_Edits}\nWindow Mac Profiles : {Window_Mac_Edits} \nvalid_ips: {valid_ips}\n Pasting_ips: {pasting_ips}")
#     uv = uv+1


if __name__ == "__main__":
     gui()

   

    



