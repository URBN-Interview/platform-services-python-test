# AI Usage Disclosure

**Did you use AI tools for this exercise?** Yes

If you did not use AI tools, write "No" above and leave the rest blank.

## Tools and models
ChatGPT Free Model

## Prompts
How can I configure my views.py to utilize a previously created method that returns a single document from a MongoDB database? The result needs to be used to update an existing table on an html form that displays the multiple documents to then display this single document.
Existing method:
class CustomerDetails(tornado.web.RequestHandler):
    def get(self):
        client = MongoClient("mongodb", 27017)
        db = client["Members"]
        body = tornado.escape.json_decode(self.request.body)
        member = db.members.find_one({"email": body["email"]},{"_id": 0})
        self.finish(member)

current views.py:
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


create 10 test cases for a file names tests.py. The file is in a folder called rewards. The cases should cover the django views and functionality

## How you used them
I used ChatGPT to help with the implementation of view.py with the rest of the project. After I had a good starting point I worked largely on my own, only using it to help fix errors. I also used it to generate test cases

## What you changed or rejected
I manually tested any code that was created. Most of the code was written by hand
