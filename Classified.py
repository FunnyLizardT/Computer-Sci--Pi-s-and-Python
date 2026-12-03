def main():

    Document = input("Classified information said what? ") #string
    Tdoc = []

    target_words = ["james" , "london", "mi6" , "classified", "paris", "midnight", "nuclear", "asset"]

    list_of_words = Document.split(" ")
    for word in list_of_words: #word = single word in document
        word1 = word.lower()
        if word1 in target_words:
            Tdoc.append("[REDACTED]")
        else:
            Tdoc.append(word)

    
    print(" ".join(Tdoc))  #combines things

main()
 
#  Test sentence: James killed asset james fushiguro on Halloweeen when he set of a nuclear bomb in Paris at mi7.
