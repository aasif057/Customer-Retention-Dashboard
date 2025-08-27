import csv

def save_alert(customer_id, prob, filename="../alerts.csv"):
    with open(filename, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([customer_id, prob])

