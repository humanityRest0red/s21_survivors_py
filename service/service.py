import json
import requests
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Optional

class MyService:
    def __init__(self):
        self.base_url = "https://platform.21-school.ru/services/21-school/api"
        self.token = self.get_token()
        self.limit = 900

    def get_token(self):
        # Замените это на реальную логику получения токена
        return "YOUR_TOKEN"

    def common(self, endpoint: str):
        url = self.base_url + endpoint
        headers = {
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json"
        }

        response = self.do_request_with_retry(url, headers)
        return response.json()

    def do_request_with_retry(self, url: str, headers: dict):
        while True:
            response = requests.get(url, headers=headers)

            if response.status_code == 200:
                return response
            elif response.status_code == 429:
                wait_seconds = int(response.headers.get("Retry-After", 60))
                time.sleep(wait_seconds)
            else:
                response.raise_for_status()

    def fetch_logins(self, endpoint: str) -> List[str]:
        logins = []
        offset = 0

        while True:
            paginated_endpoint = f"{endpoint}?limit={self.limit}&offset={offset}"
            data = self.common(paginated_endpoint)

            participants = data.get("participants", [])
            logins.extend(participants)

            if len(participants) < self.limit:
                break
            offset += self.limit

        return logins

    def participant(self, login: str) -> dict:
        endpoint = f"/v1/participants/{login}"
        return self.common(endpoint)

    def participants_workstation(self, login: str) -> dict:
        endpoint = f"/v1/participants/{login}/workstation"
        return self.common(endpoint)

    def campuses(self) -> List[dict]:
        endpoint = "/v1/campuses"
        data = self.common(endpoint)
        return data.get("campuses", [])

    def coalitions(self, campus_id: str) -> List[dict]:
        endpoint = f"/v1/campuses/{campus_id}/coalitions"
        data = self.common(endpoint)
        return data.get("coalitions", [])

    def all4msk_tribes_logins(self) -> List[str]:
        campuses = self.campuses()
        campus_id = next((c['id'] for c in campuses if "Москва" in c['full_name']), None)
        coalitions = self.coalitions(campus_id) if campus_id else []
        
        tribes = {
            156: "Саламандры",
            157: "Медоеды",
            158: "Альпаки",
            159: "Капибары",
        }

        all_logins = []
        with ThreadPoolExecutor(max_workers=200) as executor:
            futures = {executor.submit(self.fetch_logins, f"/v1/coalitions/{coalition['id']}/participants"): coalition for coalition in coalitions}
            for future in as_completed(futures):
                logins = future.result()
                all_logins.extend(logins)

        return all_logins

    def campus_logins(self) -> str:
        logins = self.fetch_logins("/v1/campuses/6bfe3c56-0211-4fe1-9e59-51616caac4dd/participants")
        return f"\nВсего: {len(logins)}\n"

