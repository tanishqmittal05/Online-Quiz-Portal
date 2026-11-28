"""Saves quiz attempts and failed logins in a JSON file, so they survive a restart."""

import json
import os

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "records.json")


def load_records():
    if not os.path.exists(DATA_FILE):
        return {"attempts": {}, "failed_logins": {}}
    with open(DATA_FILE, "r") as file:
        return json.load(file)


def save_records(records):
    with open(DATA_FILE, "w") as file:
        json.dump(records, file, indent=4)


def get_attempts(username):
    return load_records()["attempts"].get(username, {})


def save_attempt(username, quiz_id, result):
    records = load_records()
    records["attempts"].setdefault(username, {})[quiz_id] = result
    save_records(records)


def get_failed_logins(username):
    return load_records()["failed_logins"].get(username, 0)


def set_failed_logins(username, count):
    records = load_records()
    records["failed_logins"][username] = count
    save_records(records)
