import random
from datetime import datetime, timedelta
import pandas as pd
from faker import Faker

# Initialize Faker and seed for reproducibility
fake = Faker()
random.seed(42)
Faker.seed(42)

# Global Configurations
TOTAL_USERS = 100
SIMULATION_YEAR = 2026
SIMULATION_MONTH = 6  # June

users_data = []
sessions_data = []
logs_data = []

session_id_counter = 1
log_id_counter = 1

# -------------------------------------------------------------------------
# 1. User Generation (users.csv)
# -------------------------------------------------------------------------
# [Certainly] Generating exactly 100 users with sign-ups restricted to May 2026.
for user_id in range(1, TOTAL_USERS + 1):
    username = fake.user_name()
    email = fake.email()

    # Generate random registration date in May 2026
    pay_day = random.randint(1, 31)
    pay_hour = random.randint(0, 23)
    pay_minute = random.randint(0, 59)
    pay_second = random.randint(0, 59)
    created_at = datetime(2026, 5, pay_day, pay_hour, pay_minute, pay_second)

    users_data.append(
        {
            "user_id": user_id,
            "username": username,
            "email": email,
            "created_at": created_at.strftime("%Y-%m-%d %H:%M:%S"),
        }
    )

# -------------------------------------------------------------------------
# 2. Session & Log Generation (sessions.csv & logs.csv)
# -------------------------------------------------------------------------
# Define the actions pool for standard sessions
actions_pool = ["login", "pageview", "purchase", "error", "logout"]

for user in users_data:
    uid = user["user_id"]
    active_days = []

    # Assign cohorts based on user_id boundaries
    if 1 <= uid <= 70:
        # Cohort A: Heavy Daily Users (Active every day in June)
        active_days = list(range(1, 31))
        cohort = "A"
    elif 71 <= uid <= 90:
        # Cohort B: Churned & Returned Users (7-14 continuous days gap)
        cohort = "B"
        gap_duration = random.randint(7, 14)
        # Ensure the gap starts early enough to finish within the 30 days of June
        max_start_day = 30 - gap_duration
        start_gap_day = random.randint(2, max_start_day)
        end_gap_day = start_gap_day + gap_duration - 1

        active_days = [
            d for d in range(1, 31) if d < start_gap_day or d > end_gap_day
        ]
    else:
        # Cohort C: Sporadic Users (5 to 15 random days across the month)
        cohort = "C"
        num_active_days = random.randint(5, 15)
        active_days = sorted(random.sample(range(1, 31), num_active_days))

    # Generate sessions for the determined active days
    for day in active_days:
        # Cohorts A and B have 1-5 sessions per active day.
        # [Likely] Assuming Cohort C follows a similar 1-5 session range on its active days.
        num_sessions = random.randint(1, 5)

        # Generate distinct, sorted start minutes to prevent overlapping session edge cases
        start_minutes = sorted(random.sample(range(0, 1320), num_sessions))

        for start_min in start_minutes:
            session_start = datetime(
                SIMULATION_YEAR, SIMULATION_MONTH, day
            ) + timedelta(minutes=start_min)

            # Determine duration based on cohort type
            if cohort == "C":
                # 1 minute to 2 hours
                duration_seconds = random.randint(60, 7200)
            else:
                # 5 minutes to 2 hours
                duration_seconds = random.randint(300, 7200)

            session_end = session_start + timedelta(seconds=duration_seconds)

            sessions_data.append(
                {
                    "session_id": session_id_counter,
                    "user_id": uid,
                    "start_time": session_start.strftime("%Y-%m-%d %H:%M:%S"),
                    "end_time": session_end.strftime("%Y-%m-%d %H:%M:%S"),
                }
            )

            # ---------------------------------------------------------------------
            # 3. Log Generation inside the Session
            # ---------------------------------------------------------------------
            duration_minutes = duration_seconds / 60.0

            if duration_minutes < 5:
                # Short Session Logic: 1-5 logs, strictly 'error' actions
                num_logs = random.randint(1, 5)
                # Distribute timestamps randomly inside the window
                offsets = sorted(
                    [random.randint(0, duration_seconds) for _ in range(num_logs)]
                )

                for offset in offsets:
                    log_time = session_start + timedelta(seconds=offset)
                    logs_data.append(
                        {
                            "log_id": log_id_counter,
                            "session_id": session_id_counter,
                            "action": "error",
                            "time_stamp": log_time.strftime(
                                "%Y-%m-%d %H:%M:%S"
                            ),
                        }
                    )
                    log_id_counter += 1
            else:
                # Standard Session Logic: Must start with 'login' at exact start_time
                logs_data.append(
                    {
                        "log_id": log_id_counter,
                        "session_id": session_id_counter,
                        "action": "login",
                        "time_stamp": session_start.strftime(
                            "%Y-%m-%d %H:%M:%S"
                        ),
                    }
                )
                log_id_counter += 1

                # Generate subsequent random action logs chronologically progressive
                num_extra_logs = random.randint(1, 5)
                # Sample unique offsets to guarantee progressive, non-clashing timestamps
                if duration_seconds > num_extra_logs:
                    offsets = sorted(
                        random.sample(
                            range(1, duration_seconds), num_extra_logs
                        )
                    )
                else:
                    offsets = sorted(
                        [
                            random.randint(1, duration_seconds)
                            for _ in range(num_extra_logs)
                        ]
                    )

                for offset in offsets:
                    log_time = session_start + timedelta(seconds=offset)
                    action = random.choice(actions_pool)
                    logs_data.append(
                        {
                            "log_id": log_id_counter,
                            "session_id": session_id_counter,
                            "action": action,
                            "time_stamp": log_time.strftime(
                                "%Y-%m-%d %H:%M:%S"
                            ),
                        }
                    )
                    log_id_counter += 1

            session_id_counter += 1

# -------------------------------------------------------------------------
# 4. Save DataFrames to CSV
# -------------------------------------------------------------------------
df_users = pd.DataFrame(users_data)
df_sessions = pd.DataFrame(sessions_data)
df_logs = pd.DataFrame(logs_data)

df_users.to_csv("users.csv", index=False)
df_sessions.to_csv("sessions.csv", index=False)
df_logs.to_csv("logs.csv", index=False)

print(
    f"Execution successful. Generated {len(df_users)} users, {len(df_sessions)} sessions, and {len(df_logs)} logs."
)