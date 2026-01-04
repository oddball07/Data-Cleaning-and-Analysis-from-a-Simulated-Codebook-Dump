# Loading the data
import json

def load_data(filename):
    with open(filename, "r") as f:
        data = json.load(f)
    return data

data = load_data("data.json")

#writing a function to display user and their connections
def display_users(data):
    print("Users and their connections\n")
    for user in data['users']:
        print(f"{user['name']} is friends with {user['friends']} and liked pages are {user['liked_pages']}")
    print("Pages Information")
    for page in data["pages"]:
        print(f"{page['id']}: {page['name']}")

display_users(data)

# Cleaning the data
def clean_data(data):
    #Remove users with missing names
    data["users"] = [user for user in data["users"] if user["name"].strip()]

    #Code to remove duplicate friends
    for user in data["users"]:
        user["friends"] = list(set(user["friends"]))

    #Remove inactive users
    data["users"] = [user for user in data["users"] if user['friends'] or user['liked_pages']]

    #Removing duplicate pages
    unique_pages = {}
    for page in data["pages"]:
        unique_pages[page['id']] = page
    data["pages"] = list(unique_pages.values())
        
    
    return data

#Load The Data
data = json.load(open("data2.json"))
data = clean_data(data)

json.dump(data, open("cleaned_data2.json","w"), indent=4)
print("Data has been cleaned successfully")


#People you may know function
def load_data(filename):
    with open(filename, "r") as f:
        return json.load(f)

def find_people_you_may_know(user_id, data):
    user_friends = {}
    for user in data['users']:
        user_friends[user["id"]] = set(user['friends'])
    if user_id not in user_friends:
        return []

    direct_friends = user_friends[user_id]
    suggestions = {}
    for friend in  direct_friends:
        for mutual in user_friends[friend]:
            if mutual != user_id and mutual not in direct_friends:
                #Count mutual friends
                suggestions[mutual] = suggestions.get(mutual, 0) + 1

    sorted_suggestions = sorted(suggestions.items(), key = lambda x: x[1], reverse = True)

    return [user_id for user_id, mutual_count in sorted_suggestions]


#Load the data
data = load_data("massive_data.json")
user_id = 1
recc = find_people_you_may_know(user_id, data)
print(recc)

#Pages you may like function
def load_data(filename):
    with open(filename,"r") as f:
        return json.load(f)


#Function to find pages a user might like based on common interest
def find_pages_you_might_like(user_id, data):
    #Dictionary to store user interactions with pages
    user_pages = {}
    
    #Populate the dictionary by setting the user_id as a key in the user_pages dictionary and the we gave that key a value of unique liked pages from user liked pages
    for user in data['users']:
        user_pages[user['id']] = set(user['liked_pages'])

    #If the user is not found, return an empty list
    if user_id not in user_pages:
        return []
        
    user_liked_pages = user_pages[user_id]
    page_suggestions = {}

    for other_users, pages in user_pages.items():
        if other_users != user_id:
            shared_pages = user_liked_pages.intersection(pages)
        
        for page in pages:
            if page not in user_liked_pages:
                page_suggestions[page] = page_suggestions.get(page, 0) + len(shared_pages)

    sorted_pages = sorted(page_suggestions.items(), key=lambda x: x[1], reverse = True)
    return [(page_id, score) for page_id, score in sorted_pages]

data = load_data("massive_data.json")
user_id = 1
page_recommendation = find_pages_you_might_like(user_id, data)
print(page_recommendation)