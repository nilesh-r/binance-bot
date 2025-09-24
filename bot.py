from binance.client import Client

api_key = "your_api_key"
api_secret = "your_api_secret"

client = Client(api_key, api_secret)

# Example: Get account info
print(client.get_account())
