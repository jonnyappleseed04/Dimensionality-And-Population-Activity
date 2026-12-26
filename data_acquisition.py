from pathlib import Path
import requests
import pandas as pd
from allensdk.brain_observatory.ecephys.ecephys_project_cache import EcephysProjectCache

DATA_DIR = Path(__file__).resolve().parent / "data"
DATA_DIR.mkdir(exist_ok=True)

cache = EcephysProjectCache.from_warehouse(
    manifest=str(DATA_DIR / "manifest.json")
)

sessions_path = DATA_DIR / "raw_sessions.csv"

if sessions_path.exists():

    sessions = pd.read_csv(sessions_path)

else:

    url = "https://api.brain-map.org/api/v2/data/EcephysSession/query.json"

    print("Retrieving session metadata...", flush=True)

    response = requests.get(
        url,
        params={"num_rows": "all"},
        timeout=60
    )

    response.raise_for_status()

    data = response.json()

    sessions = pd.DataFrame(data["msg"])

    sessions.to_csv(sessions_path, index=False)


selected_sessions = sessions[
    sessions["stimulus_name"] == "brain_observatory_1.1"
]

session_id = int(selected_sessions.iloc[0]["id"])

print(session_id)

print("Retrieving session data...", flush=True)

session = cache.get_session_data(session_id)

print("Session loaded.")