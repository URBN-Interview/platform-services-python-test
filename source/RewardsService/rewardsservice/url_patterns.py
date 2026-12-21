from handlers.rewards_handler import RewardsHandler
from handlers.customer_handler import CustomerHandler
from handlers.customer_handler import CustomerOrder
from handlers.customer_handler import CustomerDetails

url_patterns = [
    (r'/rewards', RewardsHandler),
    (r'/customers', CustomerHandler),
    (r'/order', CustomerOrder),
    (r'/customer-details', CustomerDetails),
]
