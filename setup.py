import json

settings_file_path = 'settings.json'
def load_settings():
        with open(settings_file_path, 'r') as f:
            settings = json.load(f)
            if settings["user_set_update_settings"] == False:
                user_input = input("Do You Want To Set Up The Settings y/n:")
                if user_input.lower() == "y" or user_input.lower() == "ye" or user_input.lower() == "yes":
                    save_the_data()
                else:
                    exit()
            else:
                print("welcome")
                
                
                
def save_the_data():    
    user_want_to_save = input("Enter Your place where you want to save: ")
    user_place_to_save_it_to = input("Enter Where these save folders/files are going (C:\\): " )
    user_pick_time = int(input("enter time you want to save and send to the place (24hr): "))
    user_dose_it_repet = input(f"Do you want to repet at {str(user_pick_time)}: true/false: ")
    print(user_want_to_save, "-->", user_place_to_save_it_to, " At ", user_pick_time)
    user_input = input("are these information correct? y/n: ")       
    if user_input.lower() == "y" or user_input.lower() == "ye" or user_input.lower() == "yes":
      covert_to_json_data = {
          "Save_this_item": user_want_to_save,
          "Save_It_to_here": user_place_to_save_it_to,
          "user_set_update_settings" : True ,
          
          "Time": user_pick_time,
          "dose_it_repet": user_dose_it_repet}
      with open(settings_file_path, "w") as f:
          json.dump(covert_to_json_data, f)
    else:
        user_input = input("do you want to try again? y/n:")
        if user_input.lower() == "y" or user_input.lower() == "ye" or user_input.lower() == "yes":
            save_the_data()
        else: 
            exit
        
        

load_settings()