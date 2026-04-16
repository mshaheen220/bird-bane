import os
import json
import math
import time
from datetime import datetime
from dotenv import load_dotenv # New import

# Load the variables from the .env file
load_dotenv()

# ==========================================
# CONFIGURATION & BYPASS
# ==========================================
BYPASS_CAT_SAFETY = True 

# Pull from .env with a fallback to 0.0 if not found
HOME_LAT = float(os.getenv("HOME_LAT", 0.0))
HOME_LON = float(os.getenv("HOME_LON", 0.0))

# Quick validation for the "King of Spreadsheets"
if HOME_LAT == 0.0:
    print("WARNING: HOME_LAT not found in .env file!")

SAFE_DISTANCE_METERS = 30 
STALE_THRESHOLD_SECONDS = 1200 
CAT_NAMES = ["Boots", "Baby", "Omar"]
PATH = os.path.expanduser('~/Library/Caches/com.apple.findmy.fmipcore/Items.data')

def get_distance(lat1, lon1, lat2, lon2):
    R = 6371000 
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)
    a = math.sin(dphi/2)**2 + math.cos(phi1)*math.cos(phi2)*math.sin(dlambda/2)**2
    return R * 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))

def check_cat_safety():
    if BYPASS_CAT_SAFETY:
        print("\n[!] DEBUG MODE: Cat safety interlock is BYPASSED.")
        print("RESULT: System ARMED (Simulated).")
        return True

    try:
        if not os.path.exists(PATH):
            print("Sensor Error: Items.data not found.")
            return False
            
        file_mod_time = os.path.getmtime(PATH)
        age = int(time.time() - file_mod_time)
        if age > STALE_THRESHOLD_SECONDS:
            print(f"CRITICAL: Data is stale ({age}s old).")
            return False

        with open(PATH, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        any_cat_in_yard = False
        print(f"\n--- Cat Location Report ({datetime.now().strftime('%H:%M:%S')}) ---")
        
        for item in data:
            name = item.get('name', 'Unknown')
            if any(cat in name for cat in CAT_NAMES):
                loc = item.get('location', {})
                if not loc: continue
                
                dist = get_distance(HOME_LAT, HOME_LON, loc.get('latitude', 0), loc.get('longitude', 0))
                dist_feet = int(dist * 3.28084)
                
                in_yard = dist < SAFE_DISTANCE_METERS
                status_label = " [ !! IN YARD !! ]" if in_yard else ""
                
                if in_yard: any_cat_in_yard = True
                print(f"- {name:6}: {int(dist):3}m ({dist_feet:3} ft) away{status_label}")

        print("------------------------------------------------")
        if any_cat_in_yard:
            print("RESULT: System LOCKED.")
            return False
        else:
            print("RESULT: System ARMED.")
            return True

    except Exception as e:
        print(f"Interlock Logic Error: {e}")
        return False

if __name__ == "__main__":
    check_cat_safety()