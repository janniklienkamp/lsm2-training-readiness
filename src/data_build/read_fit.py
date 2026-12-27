from pathlib import Path

import fitdecode

def read_fit(path: Path) -> tuple[list, list]:

    records, session = [], []
    with fitdecode.FitReader(path) as fit:
        for frame in fit:
            if frame.frame_type != fitdecode.FIT_FRAME_DATA:
                continue
            elif frame.name == "record":
                records.append({f.name: f.value for f in frame.fields})
            elif frame.name == "session":
                session.append({f.name: f.value for f in frame.fields})

    return records, session

if __name__ == "__main__":
    records, session = read_fit(Path("data/raw/fit/25464071227_ACTIVITY.fit"))
    print(len(records), "records,", len(session), "session")
    print(session[0].get("workout_rpe"), session[0].get("workout_feel"))
