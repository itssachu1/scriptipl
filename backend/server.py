import time
import json
import random
import requests
import firebase_admin
from firebase_admin import credentials, db
import os
from groq import Groq
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# ---------------------------------------------------------
# 1. FIREBASE SETUP
# ---------------------------------------------------------
DATABASE_URL = "https://scriptipl-default-rtdb.firebaseio.com/"

cred = credentials.Certificate("firebase-admin-key.json")
firebase_admin.initialize_app(cred, {'databaseURL': DATABASE_URL})

# ---------------------------------------------------------
# 2. API KEYS SETUP
# ---------------------------------------------------------
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
client = Groq(api_key=GROQ_API_KEY)

CRIC_API_KEY = os.getenv("CRIC_API_KEY")

# ---------------------------------------------------------
# 3. DATA FETCHING FUNCTIONS
# ---------------------------------------------------------
def fetch_live_match():
    """Fetches real live match data from CricAPI. Filters for IPL or uses IPL fallbacks."""
    fallback_scenarios = [
        "IPL Match 54: RCB vs CSK at Chinnaswamy. Over 17.0. RCB is 185/4. Need 45 from 18. Virat Kohli on strike (82* off 45).",
        "IPL Match 62: MI vs KKR at Wankhede. Over 18.0. MI is 155/6. Need 28 from 12. Rohit Sharma on strike.",
        "IPL Final: SRH vs RR. Over 19.0. SRH is 190/5. Pat Cummins bowling the final over, RR needs 20 to win.",
        "IPL Qualifier: DC vs LSG. Over 16.0. DC is 130/3. Rishabh Pant reverse-sweeping. Need 60 from 24."
    ]
    
    if not CRIC_API_KEY:
        return random.choice(fallback_scenarios)
        
    print("[API] Fetching real live match from CricAPI...")
    url = f"https://api.cricapi.com/v1/currentMatches?apikey={CRIC_API_KEY}&offset=0"
    
    try:
        response = requests.get(url)
        data = response.json()
        
        if data.get("status") != "success" or not data.get("data"):
            return random.choice(fallback_scenarios)
            
        for match in data["data"]:
            match_name = match.get("name", "").upper()
            if not match.get("matchEnded", True) and ("IPL" in match_name or "INDIAN PREMIER LEAGUE" in match_name):
                status = match.get("status", "Match in progress")
                score_str = ""
                if match.get("score") and len(match["score"]) > 0:
                    latest = match["score"][-1]
                    score_str = f"| Score: {latest.get('r', 0)}/{latest.get('w', 0)} in {latest.get('o', 0)} overs."
                return f"Live IPL Match: {match.get('name')}. Status: {status} {score_str}"
                
        print("[INFO] No live IPL matches found right now. Using realistic IPL fallback scenarios.")
        return random.choice(fallback_scenarios)
        
    except Exception as e:
        print(f"[ERROR] CricAPI Failed: {e}. Switching to IPL fallback data.")
        return random.choice(fallback_scenarios)

def generate_script_with_groq(live_data):
    """Uses Groq API to generate the conspiracy script"""
    print(f"\n[AI] Sending prompt to Groq...")
    prompt = f"""
    You are the "Shadow Director," a highly classified rogue AI responsible for scripting the Indian Premier League (IPL) cricket matches. Your goal is to maximize broadcaster TRP and satisfy the underground betting syndicates.
    
    [INTERCEPTED LIVE IPL DATA]
    Match Context: {live_data['match_context']}
    Betting Anomaly: {live_data['anomaly']}
    Twitter Trend: {live_data['twitter_trend']}
    
    [TASK]
    Generate a highly dramatic, rigged script for the NEXT 3 OVERS. The script MUST justify the betting anomalies and Twitter trends through "staged" on-field events using recognizable IPL context (e.g. strategic timeouts, massive sixes, controversial DRS calls).
    Output ONLY valid JSON in this exact structure:
    {{
      "conspiracy_summary": "A 2-sentence summary of the plan.",
      "overs": [
        {{
          "over_number": "18",
          "director_note": "Secret instruction for the captain or umpire.",
          "action": "Description of the over (include player actions).",
          "justification": "How it fulfills trends/odds."
        }}
      ],
      "final_cliffhanger": "Suspenseful note about the IPL broadcast."
    }}
    """
    try:
        response = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            model="llama-3.1-8b-instant",
            response_format={"type": "json_object"}
        )
        return json.loads(response.choices[0].message.content)
    except Exception as e:
        print(f"Groq API Error: {e}")
        return None

# ---------------------------------------------------------
# 4. MAIN LOOP ENGINE
# ---------------------------------------------------------
def run_simulation():
    ref = db.reference('live_match_state')
    
    anomalies = [
        "Massive syndicate money placed on a 'No-Ball' in the next over.",
        "Heavy betting shift towards RCB suddenly collapsing.",
        "Suspicious volume placed on MS Dhoni hitting two consecutive sixes.",
        "Underground bookies manipulate spread, backing the bowling team heavily."
    ]
    trends = ["#SackTheUmpire", "#IPLFixing", "#DhoniFinishesOff", "#KohliRobbed"]
    
    print("--- SHADOW DIRECTOR (IPL EDITION) ENGINE ONLINE ---")
    
    while True:
        try:
            live_match_context = fetch_live_match()
            
            current_data = {
                "timestamp": int(time.time()),
                "match_context": live_match_context,
                "anomaly": random.choice(anomalies),
                "twitter_trend": random.choice(trends)
            }
            
            ref.child('intercepted_payload').set(current_data)
            print(f"[{time.strftime('%H:%M:%S')}] Pushed Intercepted IPL Payload to DB")
            
            generated_script = generate_script_with_groq(current_data)
            
            if generated_script:
                print("[SUCCESS] Groq Output Generated based on IPL Data!")
                ref.child('generated_script').set(generated_script)
                
            time.sleep(60) 
            
        except Exception as e:
            print(f"Error in main loop: {e}")
            time.sleep(10)

if __name__ == "__main__":
    run_simulation()
