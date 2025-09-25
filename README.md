# 🔐 Secret Code Language Interpreter

A simple Python program that allows you to **encrypt** and **decrypt** messages using a custom "secret code language." This project is beginner-friendly and demonstrates concepts like **string manipulation**, **randomization**, and **control flow**.

---

## ✨ Features

* 🔑 **Encryption (Code)**:

  * If a word has 3 or more characters:

    * Remove the first letter and append it at the end.
    * Add 3 random letters at the start and 3 random letters at the end.
  * If a word has fewer than 3 characters:

    * Simply reverse the word.

* 🔓 **Decryption (Decode)**:

  * If a word has fewer than 3 characters:

    * Reverse the word.
  * If a word has 3 or more characters:

    * Remove 3 characters from the start and 3 from the end.
    * Move the last letter to the beginning.

* 📜 **Interactive Menu**:

  * Code a message
  * Decode a message
  * Exit the program

---

## ▶️ Demo

📺 Watch the demonstration video here:
[![Demo Video](thumbnail.png)](demo-video.mp4)

---

## 🛠️ Installation & Usage

1. Clone the repository:

   ```bash
   git clone https://github.com/your-username/secret-code-language.git
   cd secret-code-language
   ```

2. Run the script:

   ```bash
   python Secret\ code\ language.py
   ```

3. Follow the on-screen menu:

   ```
   ___Welcome to Secret code language interpreter___

   1. Code
   2. Decode
   3. Exit
   Enter your choice :
   ```

---

## 📖 Example

**Input (Code mode):**

```
Hello world
```

**Possible Output (Encrypted):**

```
qweelloHxyz abcorldwdef
```

**Input (Decode mode):**

```
qweelloHxyz abcorldwdef
```

**Output (Decrypted):**

```
Hello world
```

---

## 📂 Project Structure

```
secret-code-language/
│-- Secret code language.py   # Main script
│-- README.md                 # Project documentation
```

---

## 🤝 Contributing

Pull requests are welcome! If you’d like to suggest major changes, please open an issue first to discuss.

---

## 📜 License

This project is licensed under the **MIT License**.
