# Cài đặt thư viện cần thiết
!pip install nltk tensorflow keras

# Tải xuống dữ liệu NLTK (chỉ cần chạy một lần và đảm bảo nó thành công)
import nltk
nltk.download('wordnet')
nltk.download('punkt')

# Nội dung của intents.json bạn đã cung cấp
intents_data = {
    "intents": [
        {"tag": "greeting",
         "patterns": ["Hi there", "How are you", "Is anyone there?","Hey","Hola", "Hello", "Good day"],
         "responses": ["Hello", "Good to see you again", "Hi there, how can I help?"],
         "context": [""]
        },
        {"tag": "goodbye",
         "patterns": ["Bye", "See you later", "Goodbye", "Nice chatting to you, bye", "Till next time"],
         "responses": ["See you!", "Have a nice day", "Bye! Come back again soon."],
         "context": [""]
        },
        {"tag": "thanks",
         "patterns": ["Thanks", "Thank you", "That's helpful", "Awesome, thanks", "Thanks for helping me"],
         "responses": ["My pleasure", "You're Welcome"],
         "context": [""]
        },
        {"tag": "query",
         "patterns": ["What is Simplilearn?"],
         "responses": ["Simplilearn is the popular online Bootcamp & online courses learning platform "],
         "context": [""]
        }
    ]
}

# Lưu nội dung này vào tệp intents.json
import json
with open('intents.json', 'w') as f:
    json.dump(intents_data, f, indent=4, ensure_ascii=False)

print("Đã cài đặt thư viện, tải xuống tài nguyên NLTK và tạo tệp 'intents.json' thành công!")