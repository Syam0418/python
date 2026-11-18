def identify_keyword(word):

    python_keywords = {
        "False", "class", "from", "or",
        "None", "continue", "global", "pass",
        "True", "def", "if", "raise",
        "and", "del", "import", "return",
        "as", "elif", "in", "try",
        "assert", "else", "is", "while",
        "async", "except", "lambda", "with",
        "await", "finally", "nonlocal", "yield",
        "break", "for", "not"
    }

    word = word.strip()

    if word in python_keywords:
        print(word, "is a keyword")
    else:
        print(word, "is not a keyword")


w = input("Enter a word: ")
identify_keyword(w)
