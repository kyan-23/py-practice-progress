def sunny():
    print("On a sunny day, sandals are appropirate footwear.")

def rainy():
    print("On a rainy day, galoshes are appropriate footwear.")
    
def snowy():
    print("On a snowy day, boots are appropirate footwear.")
    

weather = input("What is the weather? (sunny, rainy, snowy): ")

if str(weather) == "sunny":
    sunny()
elif str(weather) == "rainy":
    rainy()
elif str(weather) == "snowy":
    snowy()
else: 
    print("Please enter a valid option")