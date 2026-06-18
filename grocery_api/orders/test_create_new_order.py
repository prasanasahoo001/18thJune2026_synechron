from playwright.sync_api import APIRequestContext
import json 
import pytest
filepath = "C:\\Playwright_Python\\Advance session_Playwright_2026\\APItesting_2026\\grocery_api\\data_global.json"
@pytest.mark.order(7)
def test_create_new_order(before_each_test: APIRequestContext):
   with open(filepath,"r") as file:
      data = json.load(file)
   payload = {
    "cartId": data["cart_id"],
    "customerName": "John Doe"
         }
   
   response = before_each_test.post(
      "/orders", 
      headers={
         "Authorization": f"Bearer {data['token']}",
         "Content-Type": "application/json"
      },
      data=payload
      )
   
   assert response.status == 201
   
   print(json.dumps(response.json(), indent=4))