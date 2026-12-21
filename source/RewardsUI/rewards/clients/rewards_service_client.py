import requests


class RewardsServiceClient:

    def __init__(self):
        self.rewards_url = "http://rewardsservice:7050/rewards"
        self.customers_url = "http://rewardsservice:7050/customers"
        self.customer_details_url = "http://rewardsservice:7050/customer-details"
        self.order_url = "http://rewardsservice:7050/order"

    def get_rewards(self):
        response = requests.get(self.rewards_url)
        return response.json()

    def get_customers(self):
        response = requests.get(self.customers_url)
        return response.json()

    def get_customer_details(self, email):
        response = requests.post(self.customer_details_url, json={"email":email})
        response.raise_for_status
        return response.json()

    def submit_order(self, email, total):
        response = requests.post(self.order_url, json={"email":email,"total":total})        
        response.raise_for_status
        return response.json()