import json
import random
from playwright.sync_api import APIRequestContext

filepath = "C:\\Playwright_Python\\Advance session_Playwright_2026\\APItesting_2026\\grocery_api\\data_global.json"
def test_create_new_account(before_each_test: APIRequestContext):
    # read base_uri from json
    with open(filepath, "r") as file:
        data = json.load(file)
    payload ={
   "clientName": "Prasana",
   "clientEmail": f"valentin{random.randint(1000, 9999)}@example{random.randint(1, 100)}.com"
    }
    response = before_each_test.post(
        "/api-clients", data=payload)
    response_json = response.json()
    assert response.status == 201
    print(json.dumps(response_json, indent=4))
    data["token"] = response_json["accessToken"]
    with open(filepath, "w") as file:
        json.dump(data, file, indent=4)