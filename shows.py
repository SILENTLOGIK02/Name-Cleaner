names = [
    "harry potter",
    "hermione granger",
    "ron weasley",
    "albus dumbledore",
    "draco malfoy",
]

def main():
    cleaned_names = [name.strip().title() for name in names]
    print(", ".join(cleaned_names))

main()