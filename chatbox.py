import random
import json
import pickle
import numpy as np
import tensorflow as tf
import nltk
from nltk.stem import WordNetLemmatizer

lemmatizer = WordNetLemmatizer()

# Đọc tệp intents.json (đã được tạo ở ô trước)
intents = json.loads(open('intents.json').read())

words = []
classes = []
documents = []
ignoreLetters = ['?', '!', '.', ',']

for intent in intents['intents']:
    for pattern in intent['patterns']:
        wordList = nltk.word_tokenize(pattern)
        words.extend(wordList)
        documents.append((wordList, intent['tag']))
        if intent['tag'] not in classes:
            classes.append(intent['tag'])

words = [lemmatizer.lemmatize(word.lower()) for word in words if word not in ignoreLetters]
words = sorted(set(words))

classes = sorted(set(classes))

# Lưu các tệp .pkl
pickle.dump(words, open('words.pkl', 'wb'))
pickle.dump(classes, open('classes.pkl', 'wb'))

training_data = [] # Đổi tên biến để tránh nhầm lẫn
outputEmpty = [0] * len(classes)

for document in documents:
    bag = []
    wordPatterns = document[0]
    wordPatterns = [lemmatizer.lemmatize(word.lower()) for word in wordPatterns]
    for word in words:
        bag.append(1) if word in wordPatterns else bag.append(0)

    outputRow = list(outputEmpty)
    outputRow[classes.index(document[1])] = 1
    training_data.append(bag + outputRow) # Thêm vào danh sách training_data

random.shuffle(training_data)

# Chuyển đổi training_data thành NumPy array với kiểu dữ liệu float32
# Điều này đảm bảo tất cả các phần tử là số và có cùng kiểu
training_data = np.array(training_data, dtype=np.float32)

# Chia thành trainX và trainY
trainX = training_data[:, :len(words)]
trainY = training_data[:, len(words):]

model = tf.keras.Sequential()
model.add(tf.keras.layers.Dense(128, input_shape=(len(trainX[0]),), activation = 'relu'))
model.add(tf.keras.layers.Dropout(0.5))
model.add(tf.keras.layers.Dense(64, activation = 'relu'))
model.add(tf.keras.layers.Dropout(0.5))
model.add(tf.keras.layers.Dense(len(trainY[0]), activation='softmax'))

sgd = tf.keras.optimizers.SGD(learning_rate=0.01, momentum=0.9, nesterov=True)
model.compile(loss='categorical_crossentropy', optimizer=sgd, metrics=['accuracy'])

print("Bắt đầu huấn luyện mô hình...")
hist = model.fit(trainX, trainY, epochs=200, batch_size=5, verbose=1) # Truyền trực tiếp trainX, trainY
model.save('chatbot_model.h5', hist) # Lưu mô hình
print('Huấn luyện hoàn tất và mô hình đã được lưu: chatbot_model.h5, words.pkl, classes.pkl')