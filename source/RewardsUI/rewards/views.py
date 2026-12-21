import logging

from django.template.response import TemplateResponse
from django.views.generic.base import TemplateView

from rewards.clients.rewards_service_client import RewardsServiceClient


class RewardsView(TemplateView):
    template_name = 'index.html'

    def __init__(self, logger=logging.getLogger(__name__), rewards_service_client=RewardsServiceClient()):
        self.logger = logger
        self.rewards_service_client = rewards_service_client

    def get(self, request, *args, **kwargs):
        context = self.get_context_data(**kwargs)

        rewards_data = self.rewards_service_client.get_rewards()
        customer_data = self.rewards_service_client.get_customers()
        context['rewards_data'] = rewards_data
        context['customer_data'] = customer_data

        return TemplateResponse(
            request,
            self.template_name,
            context
        )

    def post(self, request, *args, **kwargs):
        context = self.get_context_data(**kwargs)
        rewards_data = self.rewards_service_client.get_rewards()
        customer_data = self.rewards_service_client.get_customers()
        # Retrieve the email from the text box
        
        #Added a conditional that checks the type of action requested. 
        action = request.POST.get('action')
        if action == 'search':
            email = request.POST.get('email').strip()

            selected_customer = None

            if email:
                selected_customer = self.rewards_service_client.get_customer_details(email)

                context['selected_customer'] = selected_customer
            context['search_performed'] = bool(email)
        elif action == 'order':
            email = request.POST.get('order_email').strip()
            order_total = request.POST.get('order_total')
            self.rewards_service_client.submit_order(email, order_total)
            customer_data = self.rewards_service_client.get_customers()
            context['selected_customer'] = None
            context['search_performed'] = False

        context['rewards_data'] = rewards_data
        context['customer_data'] = customer_data

        return TemplateResponse(
            request,
            self.template_name,
            context
        )