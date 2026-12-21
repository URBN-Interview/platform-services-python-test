#!/usr/bin/env python
from pymongo import MongoClient


def main():
    client = MongoClient("mongodb", 27017)
    #adding members database for 
    db = client["Rewards"]

    #Insert and Remove functions are deprecated. Updated to their respective counterparts
    print("Removing and reloading rewards in mongo")
    db.rewards.delete_many({})
    db.rewards.insert_one({"points": 100, "rewardName": "5% off purchase", "tier": "A"})
    db.rewards.insert_one({"points": 200, "rewardName": "10% off purchase", "tier": "B"})
    db.rewards.insert_one({"points": 300, "rewardName": "15% off purchase", "tier": "C"})
    db.rewards.insert_one({"points": 400, "rewardName": "20% off purchase", "tier": "D"})
    db.rewards.insert_one({"points": 500, "rewardName": "25% off purchase", "tier": "E"})
    db.rewards.insert_one({"points": 600, "rewardName": "30% off purchase", "tier": "F"})
    db.rewards.insert_one({"points": 700, "rewardName": "35% off purchase", "tier": "G"})
    db.rewards.insert_one({"points": 800, "rewardName": "40% off purchase", "tier": "H"})
    db.rewards.insert_one({"points": 900, "rewardName": "45% off purchase", "tier": "I"})
    db.rewards.insert_one({"points": 1000, "rewardName": "50% off purchase", "tier": "J"})
    print("Rewards loaded in mongo")

    #Added Members database so that searching for rewards doesn't become bloated as users are added.
    db = client["Members"]
    print("Removing and reloading customers in mongo")
    db.members.delete_many({})
    db.members.insert_one({"email": "user@example.com", "rewardsPoints": 10, "rewardTier": "N/A", "rewardTierName": "N/A", "nextRewardTier": "A", "nextRewardTierName": "5% off purchase", "tierProgress": "10%"})
    db.members.insert_one({"email": "john@doe.com", "rewardsPoints": 160, "rewardTier": "A", "rewardTierName": "5% off purchase", "nextRewardTier": "B", "nextRewardTierName": "10% off purchase", "tierProgress": "60%"})
    db.members.insert_one({"email": "jane@doe.com", "rewardsPoints": 930, "rewardTier": "I", "rewardTierName": "45% off purchase", "nextRewardTier": "J", "nextRewardTierName": "50% off purchase", "tierProgress": "30%"})
    print("Customers loaded in mongo")

if __name__ == "__main__":
    main()