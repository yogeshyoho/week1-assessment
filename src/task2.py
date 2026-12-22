import csv
import json
import os
import requests
from pathlib import Path
from dotenv import load_dotenv
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
load_dotenv(BASE_DIR / ".env")
API_KEY = os.getenv("API_KEY")
DATA_DIR.mkdir(exist_ok=True)
employees = []
csv_file = DATA_DIR / "employees.csv"
with open(csv_file, "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)
    print("CSV Columns:", reader.fieldnames)
    for row in reader:
        row = {key.strip(): value.strip() for key, value in row.items() if key}
        row["salary"] = int(row["salary"])
        employees.append(row)
with open(DATA_DIR / "employees.json", "w", encoding="utf-8") as file:
    json.dump(employees, file, indent=4)
high_earners = [
    emp for emp in employees if emp["salary"] > 50000
]
with open(DATA_DIR / "high_earners.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["id", "name", "department", "salary", "city"]
    )
    writer.writeheader()
    writer.writerows(high_earners)
print(
    f"Rows read: {len(employees)} | "
    f"High earners: {len(high_earners)}"
)

url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    users = response.json()
    print("\nFirst 3 API Users:")
    for user in users[:3]:
        print(
            user["id"], "-",
            user["name"], "-",
            user["email"]
        )
    parsed_users = []
    for user in users:
        address = user.get("address", {})
        company = user.get("company", {})
        parsed_users.append({
            "id": user.get("id"),
            "name": user.get("name"),
            "city": address.get("city"),
            "company": company.get("name")
        })
    with open(DATA_DIR / "users.json", "w", encoding="utf-8") as file:
        json.dump(parsed_users, file, indent=4)
    print("\nUsers JSON saved successfully!")
except requests.exceptions.Timeout:
    print("API request timed out")
except requests.exceptions.ConnectionError:
    print("Connection error")
except requests.exceptions.HTTPError as e:
    print("HTTP error:", e)
except requests.exceptions.RequestException as e:
    print("Request failed:", e)
try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/9999",
        timeout=5
    )
    if response.status_code == 404:
        print("/users/9999 -> 404 Not found")
    else:
        response.raise_for_status()
        print("Unexpected response:", response.status_code)
except requests.exceptions.Timeout:
    print("404 test timed out")
except requests.exceptions.ConnectionError:
    print("404 test connection error")
except requests.exceptions.RequestException as e:
    print("404 test failed:", e)
