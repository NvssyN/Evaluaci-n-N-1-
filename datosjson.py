import json

json_file = open("/home/devasc/labs/devnet-src/parsing/myfile.json", "r")

ourjson = json.load(json_file)

token = ourjson["access_token"]
tiempo = ourjson["expires_in"]

print("Token:", token)
print("Tiempo antes de que expire:", tiempo, "segundos")

json_file.close()
