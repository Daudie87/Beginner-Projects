def firstVerse(count, bottleTense):
    print(f"{count} {bottleTense} of beer on the wall, {count} {bottleTense} of beer.")

def secondVerse(count, bottleTense):
    print(f"Take one down and pass it around, {count} {bottleTense} of beer on the wall!\n")

def lyrics(start_count=99):
    count = start_count
    bottleTense = "bottles"

    while count > 1:
        firstVerse(count, bottleTense)
        count -= 1

        if count > 1:
            secondVerse(count, bottleTense)
        elif count == 1:
            bottleTense = "bottle"
            secondVerse(count, bottleTense)

    firstVerse(count, bottleTense)

    count = "no more"
    bottleTense = "bottles"
    secondVerse(count, bottleTense)

    count = "No more"
    firstVerse(count, bottleTense)
    print("Go to the store and buy some more, 99 bottles of beer on the wall!\n")
    
lyrics()
