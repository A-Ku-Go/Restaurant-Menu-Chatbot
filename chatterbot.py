import tkinter as tk
from tkinter import scrolledtext, messagebox

class Chatbot:
    def __init__(self, master):
        self.master = master
        self.master.title("Chatterbot")

        # Define the hotel menu as a dictionary with descriptions and prices
        self.menu = {
            "idli": {"description": "Soft, fluffy rice cakes served with sambar and chutney.", "price": "₹30"},
            "dosa": {"description": "Crispy rice crepes, served with potato filling and chutney.", "price": "₹50"},
            "sambar": {"description": "A spicy lentil stew with vegetables.", "price": "₹40"},
            "vada": {"description": "Crispy lentil fritters, often served with sambar.", "price": "₹35"},
            "upma": {"description": "Savory semolina porridge with vegetables.", "price": "₹25"},
            "pongal": {"description": "Creamy rice and lentil dish seasoned with ghee and pepper.", "price": "₹45"},
            "rasam": {"description": "Spicy and tangy soup made from tamarind and tomatoes.", "price": "₹20"},
            "filter coffee": {"description": "Strong South Indian coffee made with chicory and served hot.", "price": "₹15"},
            "biryani": {"description": "Fragrant rice dish cooked with spices and marinated meat or vegetables.", "price": "₹150"}
        }

        # Chat display area
        self.chat_area = scrolledtext.ScrolledText(master, state='disabled', width=50, height=20)
        self.chat_area.grid(row=0, column=0, columnspan=2)

        # User input area
        self.user_input = tk.Entry(master, width=40)
        self.user_input.grid(row=1, column=0)
        
        # Bind the Enter key to the send_message method
        self.user_input.bind("<Return>", self.send_message)

        # Send button
        self.send_button = tk.Button(master, text="Send", command=self.send_message)
        self.send_button.grid(row=1, column=1)

        # Clear button
        self.clear_button = tk.Button(master, text="Clear", command=self.clear_chat)
        self.clear_button.grid(row=2, column=0, columnspan=2)

    def send_message(self, event=None):  # Accept an optional event parameter
        user_message = self.user_input.get()
        if not user_message.strip():  # Check for empty input
            messagebox.showwarning("Input Error", "Please enter a message.")
            return
            
        self.chat_area.configure(state='normal')
        self.chat_area.insert(tk.END, "You: " + user_message + "\n")
        self.user_input.delete(0, tk.END)

        # Get bot response based on the message
        bot_response = self.get_bot_response(user_message)
        self.chat_area.insert(tk.END, "Bot: " + bot_response + "\n")
        self.chat_area.configure(state='disabled')
        self.chat_area.see(tk.END)  # Auto-scroll to the bottom

    def clear_chat(self):
        self.chat_area.configure(state='normal')
        self.chat_area.delete(1.0, tk.END)  # Clear all text
        self.chat_area.configure(state='disabled')

    def get_bot_response(self, user_input):
        # Normalize user input
        user_input = user_input.lower()
        menu_list=["idli","dosa","sambar","vada","upma","pongal","rasam","filter coffee","biryani"]
        # Check for menu items
        for i in range(0,9):
            if menu_list[i] in user_input:
                item = self.menu[menu_list[i]]
                return f"{item['description']}\nPrice: {item['price']}"
        if "menu" in user_input:
            return "Here are some items from our menu:\n" + "\n".join(self.menu.keys())
        elif user_input in ["hi", "hello"]:
            return "Hello! How can I help you today?"
        elif user_input in ["how are you?", "how's it going?"]:
            return "I'm just a program, but thanks for asking!"
        elif user_input in ["bye", "exit"]:
            return "Goodbye! Have a great day!"
        else:
            return "I'm sorry, I didn't understand that. Try asking about a menu item!"

if __name__ == "__main__":
    root = tk.Tk()
    chatbot = Chatbot(root)
    root.mainloop()
