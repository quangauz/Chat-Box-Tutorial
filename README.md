# Chatbot đơn giản với Keras và NLTK
Đây là một dự án chatbot cơ bản được xây dựng bằng Python, sử dụng thư viện Keras cho mô hình mạng nơ-ron và NLTK để xử lý ngôn ngữ tự nhiên (NLP). Chatbot được huấn luyện trên một bộ ý định (intents) đơn giản và có khả năng phản hồi các câu chào, tạm biệt, cảm ơn và một số truy vấn cơ bản.

## Link colab:
- https://colab.research.google.com/drive/1BT2-nByKmRqALUW4Sl4JKirTR7cDb4FC

## Tính năng
- Phân loại ý định: Nhận diện ý định của người dùng từ văn bản đầu vào.
- Phản hồi động: Cung cấp các phản hồi được xác định trước dựa trên ý định được phát hiện.
- Xử lý ngôn ngữ tự nhiên cơ bản: Sử dụng NLTK để token hóa và lemmatize từ.
- Mô hình Keras: Sử dụng mạng nơ-ron đơn giản (Deep Neural Network) để huấn luyện mô hình phân loại.

## Yêu cầu
- Python 3.x
- TensorFlow / Keras
- NLTK (Natural Language Toolkit)
- NumPy
- json
- pickle
- google.colab (để tải file và hiển thị ảnh)

## Cài đặt
Chạy trên colab
1. Mở Colab 
2. Chuẩn bị môi trường và tạo intents.json
   ```bash
   Run Environment.py
   ```
3. Huấn luyện mô hình Chatbot
    ```bash
   Run chatbox.py
   ```
3. Chạy Chatbot để tương tác (Nếu thoát gõ : quit)
     ```bash
   Run main.py
   ```
Chạy trên local
1. Cài Environment 
   ```bash
   python -m venv venv
   ```
2. Mở Environment
   ```bash
   ./venv/Scripts/activate
   ```
3. Install lib : numpy,tensorflow,keras,nltk,random,json,..
4. Train chatbox và chạy main.py