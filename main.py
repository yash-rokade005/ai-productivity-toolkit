
# AI Productivity Toolkit
# Generative AI Internship - Module 02

def email_writer():
    print("\n--- AI Email Writer ---")
    topic = input("Enter email topic: ")
    prompt = f"Write a professional email about: {topic}"
    print("\nPrompt:", prompt)


def text_summarizer():
    print("\n--- Text Summarizer ---")
    text = input("Enter text: ")
    prompt = f"Summarize this text in simple words: {text}"
    print("\nPrompt:", prompt)


def json_generator():
    print("\n--- JSON Generator ---")
    details = input("Enter details: ")
    prompt = f"Convert these details into valid JSON: {details}"
    print("\nPrompt:", prompt)


def resume_improver():
    print("\n--- Resume Improver ---")
    experience = input("Enter your skills or experience: ")
    prompt = f"Improve this resume content professionally: {experience}"
    print("\nPrompt:", prompt)


def main():
    while True:
        print("\n===== AI Productivity Toolkit =====")
        print("1. Email Writer")
        print("2. Text Summarizer")
        print("3. JSON Generator")
        print("4. Resume Improver")
        print("5. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":
            email_writer()
        elif choice == "2":
            text_summarizer()
        elif choice == "3":
            json_generator()
        elif choice == "4":
            resume_improver()
        elif choice == "5":
            print("Thank you for using AI Productivity Toolkit!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
