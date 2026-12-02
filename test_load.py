from datetime import datetime, timedelta

import db
from data import Member, Provider, Service, Transaction

def load() -> None:
    db.create_database()

    members = [
        Member("100000001", "Alice Johnson", "123 Maple St", "Portland", "OR", "97201", owes=0, is_suspended=False),
        Member("100000002", "Bob Martinez", "456 Oak Ave", "Beaverton", "OR", "97005", owes=0, is_suspended=False),
        Member("100000003", "Carol Nguyen", "789 Pine Rd", "Tigard", "OR", "97223", owes=5000, is_suspended=True),
    ]

    providers = [
        Provider("200000001", "Dr. Sarah Kim", "100 Health Way", "Portland", "OR", "97204"),
        Provider("200000002", "Green Valley Wellness", "250 Elm Blvd", "Lake Oswego", "OR", "97034"),
    ]

    services = [
        Service("598470", "Dietitian Session", 7500),
        Service("883948", "Aerobics Session", 4500),
        Service("100201", "Counseling", 12000),
    ]

    now = datetime.now()
    today = now.strftime("%m-%d-%Y")
    yesterday = (now - timedelta(days=1)).strftime("%m-%d-%Y")
    two_days_ago = (now - timedelta(days=2)).strftime("%m-%d-%Y")
    created_stamp = now.strftime("%m-%d-%Y %H:%M:%S")

    transactions = [
        Transaction(created_stamp, two_days_ago, "200000001", "100000001", "598470", 7500, "Initial nutrition consult"),
        Transaction(created_stamp, yesterday, "200000001", "100000002", "100201", 12000, "Follow-up session"),
        Transaction(created_stamp, today, "200000002", "100000001", "883948", 4500, "Group cardio class"),
        Transaction(created_stamp, today, "200000002", "100000002", "883948", 4500, ""),
    ]

    for m in members:
        if db.get_member(m.number) is None:
            _ = db.insert_member(m)

    for p in providers:
        if db.get_provider(p.number) is None:
            _ = db.insert_provider(p)

    for s in services:
        if db.get_service(s.number) is None:
            _ = db.insert_service(s)

    existing_txs = db.get_transactions()
    if not existing_txs:
        for tx in transactions:
            _ = db.insert_transaction(tx)

    print(f"test data entered successfully.")


if __name__ == "__main__":
    load()
