import json
from pathlib import Path
import io
import zipfile

import fitdecode
from dotenv import load_dotenv
from garmin_personal_api import (
    GarminPersonalApiClient,
    PersonalApiAuthenticator,
    resolve_api_key,
)

RUN_ID = 25464071227
DAY = "2026-12-21"
RAW = Path("data/raw")

load_dotenv()

with PersonalApiAuthenticator() as auth:
    token = auth.obtain_token(resolve_api_key())

with GarminPersonalApiClient(token.access_token) as client:
    responses = {
        f"activity_{RUN_ID}": client.get_activity(RUN_ID),
        f"sleep_{DAY}": client.get_daily_sleep(DAY),
        f"hrv_{DAY}": client.get_daily_hrv(DAY),
        f"heart_rate_{DAY}": client.get_daily_heart_rate(DAY),
    }

for name, data in responses.items():
    (RAW / f"{name}.json").write_text(json.dumps(data, indent=2))
    print(name, list(data))

summary = responses[f"activity_{RUN_ID}"].get("summaryDTO", {})
print("RPE: ", summary.get("directWorkoutRpe"))
print("Feel:", summary.get("directWorkoutFeel"))





with PersonalApiAuthenticator() as auth:
    token = auth.obtain_token(resolve_api_key())
with GarminPersonalApiClient(token.access_token) as client:
    zip_bytes = client.download_activity(RUN_ID)

z = zipfile.ZipFile(io.BytesIO(zip_bytes))
fit_path = z.extract(z.namelist()[0], "data/raw/fit")
