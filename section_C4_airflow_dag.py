
import pendulum
from airflow.sdk import dag, task
from airflow.utils.trigger_rule import TriggerRule

@dag(
    dag_id="gym_reminder",
    schedule="0 8 * * 1",  # Monday at 08:00
    start_date=pendulum.datetime(2026, 12, 7, tz="Asia/Kolkata"),
    catchup=False,
)
def gym_reminder():

    @task
    def check_visits():
        return {"member": "Neel", "visits": 6}

    @task.branch
    def decide(data):
        if data["visits"] < 8:
            return "send_reminder"
        return "send_thanks"

    @task.bash
    def send_reminder():
        return 'echo "Reminder: please visit the gym!"'

    @task.bash
    def send_thanks():
        return 'echo "Thanks for visiting!"'

    @task(trigger_rule=TriggerRule.NONE_FAILED_MIN_ONE_SUCCESS)
    def update_dashboard():
        print("Dashboard updated")

    data = check_visits()
    branch = decide(data)
    reminder = send_reminder()
    thanks = send_thanks()
    dashboard = update_dashboard()

    branch >> [reminder, thanks]
    [reminder, thanks] >> dashboard

gym_reminder()

# DAG:
# check_visits --> decide --> send_reminder --\
#                       \\-> send_thanks -----> update_dashboard
#
# For Neel (6 visits), send_reminder runs and send_thanks is SKIPPED.
# update_dashboard needs none_failed_min_one_success because branching skips
# one upstream path; the default all_success would skip the join task too.
