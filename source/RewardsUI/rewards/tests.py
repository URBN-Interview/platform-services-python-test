import unittest
from unittest.mock import Mock, patch

from django.test import RequestFactory, SimpleTestCase

from rewards.views import RewardsView


class RewardsViewTests(SimpleTestCase):

    def setUp(self):
        self.factory = RequestFactory()

        self.view = RewardsView()
        self.view.template_name = 'rewards/index.html'

        # Mock the rewards service client
        self.view.rewards_service_client = Mock()

        self.view.get_context_data = Mock(return_value={})

        # Mock existing customer and rewards data
        self.customer_data = [
            {
                'email': 'jane@doe.com',
                'rewardsPoints': 100,
                'rewardTier': 2,
                'rewardTierName': 'Silver',
                'nextRewardTier': 3,
                'nextRewardTierName': 'Gold',
                'tierProgress': 50
            },
            {
                'email': 'john@doe.com',
                'rewardsPoints': 200,
                'rewardTier': 3,
                'rewardTierName': 'Gold',
                'nextRewardTier': 4,
                'nextRewardTierName': 'Platinum',
                'tierProgress': 75
            }
        ]

        self.view.rewards_service_client.get_rewards.return_value = []
        self.view.rewards_service_client.get_customers.return_value = (
            self.customer_data
        )

    # TEST 1: Initial page load
    def test_get_displays_all_customers(self):

        request = self.factory.get('/rewards/')

        response = self.view.get(request)

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            response.context_data['customer_data'],
            self.customer_data
        )

        self.assertFalse(
            response.context_data['search_performed']
        )

        self.view.rewards_service_client.get_customers.assert_called_once()

    # TEST 2: Search for an existing customer
    def test_search_customer_found(self):

        selected_customer = self.customer_data[0]

        self.view.rewards_service_client.get_customer_details.return_value = (
            selected_customer
        )

        request = self.factory.post(
            '/rewards/',
            {
                'action': 'search_customer',
                'email': 'jane@doe.com'
            }
        )

        response = self.view.post(request)

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            response.context_data['selected_customer'],
            selected_customer
        )

        self.assertTrue(
            response.context_data['search_performed']
        )

        self.view.rewards_service_client.get_customer_details.assert_called_once_with(
            'jane@doe.com'
        )

    # TEST 3: Search for a customer that does not exist
    def test_search_customer_not_found(self):

        self.view.rewards_service_client.get_customer_details.return_value = None

        request = self.factory.post(
            '/rewards/',
            {
                'action': 'search_customer',
                'email': 'unknown@example.com'
            }
        )

        response = self.view.post(request)

        self.assertEqual(response.status_code, 200)

        self.assertIsNone(
            response.context_data['selected_customer']
        )

        self.assertTrue(
            response.context_data['search_performed']
        )

    # TEST 4: Search with an empty email
    def test_search_empty_email(self):

        request = self.factory.post(
            '/rewards/',
            {
                'action': 'search_customer',
                'email': ''
            }
        )

        response = self.view.post(request)

        self.assertEqual(response.status_code, 200)

        self.assertIsNone(
            response.context_data['selected_customer']
        )

        self.assertFalse(
            response.context_data['search_performed']
        )

        self.view.rewards_service_client.get_customer_details.assert_not_called()

    # TEST 5: Search with whitespace around email
    def test_search_email_strips_whitespace(self):

        selected_customer = self.customer_data[0]

        self.view.rewards_service_client.get_customer_details.return_value = (
            selected_customer
        )

        request = self.factory.post(
            '/rewards/',
            {
                'action': 'search_customer',
                'email': '  jane@doe.com  '
            }
        )

        response = self.view.post(request)

        self.assertEqual(response.status_code, 200)

        self.view.rewards_service_client.get_customer_details.assert_called_once_with(
            'jane@doe.com'
        )

    # TEST 6: Submit an order
    def test_submit_order(self):

        request = self.factory.post(
            '/rewards/',
            {
                'action': 'submit_order',
                'order_email': 'jane@doe.com',
                'order_total': '50.00'
            }
        )

        response = self.view.post(request)

        self.assertEqual(response.status_code, 200)

        self.view.rewards_service_client.get_customer_details.assert_not_called()

        self.assertIsNone(
            response.context_data['selected_customer']
        )

        self.assertFalse(
            response.context_data['search_performed']
        )

    # TEST 7: Unknown action submitted
    def test_unknown_action(self):

        request = self.factory.post(
            '/rewards/',
            {
                'action': 'unknown_action'
            }
        )

        response = self.view.post(request)

        self.assertEqual(response.status_code, 200)

        self.assertIsNone(
            response.context_data['selected_customer']
        )

        self.view.rewards_service_client.get_customer_details.assert_not_called()

    # TEST 8: Search action with missing email field
    def test_search_missing_email(self):

        request = self.factory.post(
            '/rewards/',
            {
                'action': 'search_customer'
            }
        )

        response = self.view.post(request)

        self.assertEqual(response.status_code, 200)

        self.assertIsNone(
            response.context_data['selected_customer']
        )

        self.assertFalse(
            response.context_data['search_performed']
        )

        self.view.rewards_service_client.get_customer_details.assert_not_called()

    # TEST 9: Rewards data is included in page context
    def test_rewards_data_is_returned(self):

        rewards_data = [
            {
                'rewardTier': 1,
                'rewardTierName': 'Bronze'
            },
            {
                'rewardTier': 2,
                'rewardTierName': 'Silver'
            }
        ]

        self.view.rewards_service_client.get_rewards.return_value = (
            rewards_data
        )

        request = self.factory.get('/rewards/')

        response = self.view.get(request)

        self.assertEqual(
            response.context_data['rewards_data'],
            rewards_data
        )

    # TEST 10: Customer list is retained after searching
    def test_customer_list_remains_in_context_after_search(self):

        self.view.rewards_service_client.get_customer_details.return_value = (
            self.customer_data[0]
        )

        request = self.factory.post(
            '/rewards/',
            {
                'action': 'search_customer',
                'email': 'jane@doe.com'
            }
        )

        response = self.view.post(request)

        self.assertEqual(
            response.context_data['customer_data'],
            self.customer_data
        )

        self.assertEqual(
            response.context_data['selected_customer']['email'],
            'jane@doe.com'
        )


if __name__ == '__main__':
    unittest.main()
