
def count_lines(location):
    try:
        with open(location, "r") as f:
            line_count = sum(1 for _ in f)      
        return line_count
    except FileNotFoundError:
        print(f"Path file {location} is incorrect or missing.")
            

location = r"C:\Users\ajind\Desktop\AI Training\Rag Chatbot\chat_with_pdfs\data\Sample.txt"


print(count_lines(location))