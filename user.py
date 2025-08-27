import json
import os

class User():
    def __init__(self):
        self.money = 0
        self.money_record = 0
        self.level = 1
        self.max_level = 3
        self.load_data()

    def level_up(self):
        # (3)---滿足條件時self.level+=1---
        # (3)---self.level不能超過self.max_level---
        if (self.level < self.max_level):
            self.level+=1
        
        pass

    def save_data(self):
        # (2)---儲存使用者的資料---
        # (2)---需要儲存的有self.money、self.level---
        # (2)---被儲存的位置在資料夾的User_data---
        data = {
            "money": self.money, 
            "money record": self.money_record, 
            "level": self.level
        }
        with open("User_data/user_data.json", "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

        print("Saving user data...")
        
    def load_data(self):
        # (2)---讀取使用者的資料---
        # (2)---如果沒有儲存過的資料(第一次玩)，那就使用money=0、level=1---
        if os.path.exists("User_data/user_data.json"):
            with open("User_data/user_data.json", "r", encoding="utf-8") as f:
                data = json.load(f)
            self.money = data["money"]
            self.money_record = data["money record"]
            self.level = data["level"]
        else:
            self.save_data

        print("Loading user data...")

    