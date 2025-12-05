import requests
import json
import os
import sys
from supabase import create_client, Client

# Get JSON from ODPT API
ODPT_URL = "https://api.odpt.org/api/v4/odpt:Bus?odpt:operator=odpt.Operator:SeibuBus&acl:consumerKey="
ODPT_KEY = os.environ.get("ODPT_KEY")

res = requests.get(ODPT_URL+ODPT_KEY)
json_data = res.json()

# Setup supabase
SUPABASE_URL = os.environ.get("SUPABASE_URL")
SUPABASE_KEY = os.environ.get("SUPABASE_KEY")

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

# Purse JSON
#json_open = open("odpt_Bus_2.json", "r")
#json_load = json.load(json_open)

for i in range(32): #len(json_load)
    item = json_data[i]

    response = supabase.table("bus_logs").insert({
        "recorded_at": item["dc:date"],
        "bus_number": item["odpt:busNumber"],
        "route_id": item["odpt:busroute"].split(":")[1],
        "timetable_id": item["odpt:busTimetable"],
        "from_stop_id": item["odpt:fromBusstopPole"],
        "to_stop_id": item["odpt:toBusstopPole"],
        "latitude": item["geo:lat"],
        "longitude": item["geo:long"]
    }).execute()

    print(response)
