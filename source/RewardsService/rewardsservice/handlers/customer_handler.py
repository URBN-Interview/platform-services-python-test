import json
import logging
import tornado.web

from pymongo import MongoClient
from tornado.gen import coroutine
from customer_operations import CustomerOperations

class CustomerHandler(tornado.web.RequestHandler):

    #Endpoint 3
    @coroutine
    def get(self):
        try:
            client = MongoClient("mongodb", 27017)
            db = client["Members"]
            members = list(db.members.find({}, {"_id": 0}))
            self.write(json.dumps(members))
        except ValueError as err:
                    self.logger.error("Exception occurred: %s", str(err))

class CustomerOrder(tornado.web.RequestHandler):
    #Endpoint 1
    @coroutine
    def post(self):
        try:
            self.logger = logging.getLogger(self.__class__.__name__)
            body = tornado.escape.json_decode(self.request.body)
            client = MongoClient("mongodb", 27017)
            db = client["Members"]
            user_details = db.members.find_one({"email": body["email"]},{"_id": 0})
            db = client["Rewards"]
            self.logger.info("Processing order")
            #The code looked unruly existing in this method with the other classes. I moved it to a new file
            document = CustomerOperations.add_new_customer(self, user_details, body["email"], body["total"])
            
            db = client["Members"]
            result = db.members.update_one(
                {"email": body["email"]},
                {"$set": document},
                upsert=True
                ) 
            self.write({
                "Operation": "Insert",
                "Result": str(result.acknowledged),
                "Updated Accounts": (str(result.modified_count))
            })
        except ValueError as err:
                    self.logger.error("Exception occurred: %s", str(err))
        
#Endpoint 2
class CustomerDetails(tornado.web.RequestHandler):
    def post(self):
        try:
            client = MongoClient("mongodb", 27017)
            db = client["Members"]
            body = tornado.escape.json_decode(self.request.body)
            member = db.members.find_one({"email": body["email"]},{"_id": 0})
            # self.set_header("Content-Type", "application/json")
            self.finish(tornado.escape.json_encode(member))
        except ValueError as err:
            self.logger.error("Exception occurred: %s", str(err))