import requests
import csv


class UCLManager:
    def __init__(self, api_key):
        self.api_key = api_key
        self.filename = "ucl_data.csv"
        self.url = "https://api.football-data.org/v4/competitions/CL/standings"

    def fetch_to_csv(self):
        """Gets data from API and saves to CSV"""
        headers = {'X-Auth-Token': self.api_key}

        try:
            response = requests.get(self.url, headers=headers)
            response.raise_for_status()  # Check for 404/500 errors
            data = response.json()

            # Navigate the nested JSON (A key 2nd-year skill)
            standings = data['standings'][0]['table']

            with open(self.filename, mode='w', newline='') as file:
                writer = csv.writer(file)
                # Write Header
                writer.writerow(['Position', 'Team', 'Points', 'Played', 'Won'])

                # Write Data Rows
                for entry in standings:
                    writer.writerow([
                        entry['position'],
                        entry['team']['name'],
                        entry['points'],
                        entry['playedGames'],
                        entry['won']
                    ])
            return True
        except Exception as e:
            print(f"Error fetching data: {e}")
            return False

    def read_csv_data(self):
        """Reads data from the CSV and returns a list of strings"""
