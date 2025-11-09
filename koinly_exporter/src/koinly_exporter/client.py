import time
import requests

class KoinlyClient:
    """
    A client for the Koinly API.
    """
    BASE_URL = "https://api.koinly.io/api"

    def __init__(self, auth_token, portfolio_token, csrf_token):
        """
        Initializes the KoinlyClient.
        Args:
            auth_token: Your Koinly authentication token.
            portfolio_token: Your Koinly portfolio token.
            csrf_token: Your Koinly CSRF token.
        """
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.36',
            'X-Auth-Token': auth_token,
            'X-Portfolio-Token': portfolio_token,
            'X-Csrf-Token': csrf_token,
            'Accept': 'application/json',
        })

    def get_transactions(self):
        """
        Fetches all transactions from the Koinly API.
        This method will handle pagination and yield each transaction.
        """
        page = 1
        retries = 3
        retry_delays = [1, 5, 10]

        while True:
            params = {
                'per_page': 100,
                'order': 'date',
                'q[m]': 'and',
                'q[ignored_false]': '1',
                'page': page,
            }

            for attempt in range(retries):
                try:
                    response = self.session.get(f"{self.BASE_URL}/transactions", params=params)
                    response.raise_for_status()
                    transactions = response.json()

                    if not transactions:
                        return

                    for tx in transactions:
                        yield tx

                    break  # Break the retry loop on success

                except requests.exceptions.RequestException as e:
                    print(f"Error fetching page {page}, attempt {attempt + 1}: {e}")
                    if attempt < retries - 1:
                        time.sleep(retry_delays[attempt])
                    else:
                        raise

            page += 1
