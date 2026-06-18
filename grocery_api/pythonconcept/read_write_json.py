import json

filepath="C:\Playwright_Python\Advance session_Playwright_2026\APItesting_2026\grocery_api\data_global.json"
with open (filepath, "r") as f:
    data =json.load(f)
 
print(data["cName"])
print(data["empid"])
print(data["empname"])
data["base_url"]="https://grocery.click"
with open(filepath,"w") as f:
    json.dump(data,f,indent =4 )