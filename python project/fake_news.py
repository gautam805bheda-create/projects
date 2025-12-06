# import the random moduel
import random
# creat subject
subjects = [ 
           "srk",
           "virat kohil", 
           "Nirmala shitaraman", 
           "A mubai cat", 
           "a group of monkeys", 
           "Prime minister modi",
           "Auto rickshaw driver from delhi", 
           ]
actions = [
    "launches",
    "cancels",
    "dances with",
    "eats",
    "declares war on ",
    "orders",
    "celebrates"
]
place_or_things = [
    "at Red Fort",
    "in Mubai Local Train",
    "a plate of samosa",
    "inside parliament",
    "at Ganga Ghat",
    "during IPL Match",
    "at India Gat",
]

# start the headline generation loop 

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(place_or_things)

    headline = f"BREAKING NEWS :{subject} {action} {place_or_thing} "
    print("\n" + headline)

    user_input = input("\n Do you want another  headline ? (yes/no)").strip()

    if user_input == "no":
        break

    # print goodbye message

    print("\n Thanks for using the Fake News Headline Generator. have a  fun day")