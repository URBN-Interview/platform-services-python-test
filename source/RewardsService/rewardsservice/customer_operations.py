import json
import logging
import tornado.web

from pymongo import MongoClient

class CustomerOperations():
    def add_new_customer(self,user_details, email, total):
        client = MongoClient("mongodb", 27017)        
        db = client["Rewards"]
        if not user_details:
            self.logger.info("Adding new user:",email)
            rewards_points = int(total)
        else:   
            self.logger.info("Updating new user:",email)         
            rewards_points = int(total) + user_details["rewardsPoints"]
            

        if rewards_points > 1000:
            rewards_points = 1000
        user_tier = db.rewards.find_one({"points":{"$gte":rewards_points}}) 
        next_tier = db.rewards.find_one({"points":{"$gt":rewards_points}})

        document = {
            "email": email,
            "rewardsPoints": rewards_points,
            "rewardTier": user_tier["tier"] if user_tier else "N/A",
            "rewardTierName": user_tier["rewardName"] if user_tier else "N/A",
            "nextRewardTier": next_tier["tier"] if next_tier else "N/A",
            "nextRewardTierName": next_tier["rewardName"] if next_tier else "N/A",
            "tierProgress": str( rewards_points/next_tier["points"])+"%" if next_tier else "N/A"
        } 
        return document
            