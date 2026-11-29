# Name: Sarim Raza Ansari
# Roll number: 25K0064
import json
import requests

def fetch_data():
    url = "https://api.github.com/users/python"
    try:
        response = requests.get(url, timeout=8)
        response.raise_for_status()
        data = response.json()
        print("Login:", data.get("login"))
        print("Public repositories:", data.get("public_repos"))
        print("Created at:", data.get("created_at"))
        with open("api_reply.json", "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        print("Full reply saved to api_reply.json")
    except requests.exceptions.Timeout:
        print("Request timed out.")
    except requests.exceptions.ConnectionError:
        print("Connection failed; the machine may be offline.")
    except requests.exceptions.HTTPError as err:
        print("HTTP request failed:", err)
    except requests.exceptions.RequestException as err:
        print("Request error:", err)
    except json.JSONDecodeError:
        print("API returned invalid JSON.")
    except OSError as err:
        print("File error:", err)

fetch_data()
