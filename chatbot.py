import tkinter as tk
from tkinter import scrolledtext
import asyncio
import aiohttp
import threading

# --- CONFIGURATION ---
GEMINI_API_KEY = "AIzaSyCN0niD2hAkY748mlyAtxZDZyBlM-m9ZYg"
GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-05-20:generateContent"

SERPAPI_KEY = "YOUR_SERPAPI_KEY"  # Replace with your SerpAPI key

# GLOBALS
loop = None
is_sending = False


# ---------------- GUI HELPERS ----------------
def update_gui(text, tag=None):
    chat_history.config(state=tk.NORMAL)
    if tag:
        chat_history.insert(tk.END, text, tag)
    else:
        chat_history.insert(tk.END, text)
    chat_history.config(state=tk.DISABLED)
    chat_history.see(tk.END)


# ---------------- CHATBOT ----------------
async def get_bot_response(user_input):
    update_gui("Bot: Thinking...\n", "bot")
    payload = {"contents": [{"role": "user", "parts": [{"text": user_input}]}]}

    try:
        async with aiohttp.ClientSession() as session:
            async with session.post(f"{GEMINI_API_URL}?key={GEMINI_API_KEY}", json=payload, timeout=30) as response:
                if response.status != 200:
                    return f"⚠️ API Error {response.status}: {await response.text()}"
                result = await response.json()
                if (
                    result.get("candidates")
                    and result["candidates"][0].get("content")
                    and result["candidates"][0]["content"].get("parts")
                ):
                    reply = result["candidates"][0]["content"]["parts"][0]["text"]
                    # Remove any "##" prefix or markdown headers
                    reply = reply.replace("##", "").strip()
                    return reply
                return "Error: Unexpected response structure."
    except Exception as e:
        return f"Bot: Connection error: {e}"
    finally:
        chat_history.config(state=tk.NORMAL)
        start = chat_history.search("Thinking...", "1.0", tk.END)
        if start:
            end = f"{start}+{len('Thinking...')}c"
            chat_history.delete(start, end)
        chat_history.config(state=tk.DISABLED)


# ---------------- GOOGLE SEARCH ----------------
async def google_search(query):
    update_gui("Bot: Searching Google...\n", "bot")
    try:
        search_url = f"https://serpapi.com/search.json?q={query}&api_key={SERPAPI_KEY}"
        async with aiohttp.ClientSession() as session:
            async with session.get(search_url) as response:
                data = await response.json()
                results = data.get("organic_results", [])
                if not results:
                    return "No results found."
                formatted_results = ""
                for i, res in enumerate(results[:5], start=1):
                    formatted_results += (
                        f"{i}. {res.get('title')}\n"
                        f"{res.get('link')}\n"
                        f"{res.get('snippet', '')}\n\n"
                    )
                return formatted_results
    except Exception as e:
        return f"Search error: {e}"
    finally:
        chat_history.config(state=tk.NORMAL)
        start = chat_history.search("Searching Google...", "1.0", tk.END)
        if start:
            end = f"{start}+{len('Searching Google...')}c"
            chat_history.delete(start, end)
        chat_history.config(state=tk.DISABLED)


# ---------------- SEND MESSAGE ----------------
async def send_message(event=None):
    global is_sending
    user_input = user_entry.get().strip()
    if not user_input or is_sending:
        return

    is_sending = True
    update_gui(f"You: {user_input}\n", "user")
    user_entry.delete(0, tk.END)

    if user_input.lower().startswith("search:"):
        query = user_input[7:].strip()
        bot_response = await google_search(query)
    else:
        bot_response = await get_bot_response(user_input)

    update_gui(f"Bot: {bot_response}\n\n", "bot")
    is_sending = False


def on_send_click():
    asyncio.run_coroutine_threadsafe(send_message(), loop)


# ---------------- GUI ----------------
def start_gui():
    global loop, chat_history, user_entry

    root = tk.Tk()
    root.title("Cloud Institution Chatbot")
    root.geometry("550x650")
    root.configure(bg="#121212")
    root.resizable(False, False)

    # Title
    title_label = tk.Label(
        root,
        text="💬 Cloud Institution Chatbot",
        font=("Helvetica", 18, "bold"),
        bg="#121212",
        fg="#00bfff",
        pady=15,
    )
    title_label.pack(fill=tk.X)

    # Chat frame
    chat_frame = tk.Frame(root, bg="#1e1e1e", bd=2, relief="ridge")
    chat_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 10))

    chat_history = scrolledtext.ScrolledText(
        chat_frame,
        wrap=tk.WORD,
        state=tk.DISABLED,
        bg="#1e1e1e",
        fg="#f5f5f5",
        insertbackground="#ffffff",
        font=("Segoe UI", 12),
        borderwidth=0,
    )
    chat_history.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

    chat_history.tag_configure("user", foreground="#00bfff", justify="right")
    chat_history.tag_configure("bot", foreground="#ffffff", justify="left")

    # Input frame
    input_frame = tk.Frame(root, bg="#121212")
    input_frame.pack(fill=tk.X, padx=15, pady=(0, 15))

    user_entry = tk.Entry(
        input_frame,
        font=("Segoe UI", 12),
        bg="#2a2a2a",
        fg="#ffffff",
        insertbackground="#ffffff",
        relief="flat",
        bd=8,
        highlightthickness=2,
        highlightcolor="#00bfff",
        highlightbackground="#2a2a2a",
    )
    user_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8), ipady=6)
    user_entry.bind("<Return>", lambda event: on_send_click())

    send_button = tk.Button(
        input_frame,
        text="Send ➤",
        command=on_send_click,
        bg="#00bfff",
        fg="#ffffff",
        activebackground="#0095cc",
        activeforeground="#ffffff",
        font=("Helvetica", 12, "bold"),
        bd=0,
        relief="flat",
        padx=15,
        pady=5,
        cursor="hand2",
    )
    send_button.pack(side=tk.RIGHT)

    # Footer
    footer_label = tk.Label(
        root,
        text="Powered by Gemini API + SerpAPI",
        font=("Helvetica", 9),
        bg="#121212",
        fg="#888888",
        pady=5,
    )
    footer_label.pack(side=tk.BOTTOM, fill=tk.X)

    # Start asyncio loop in a thread
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    threading.Thread(target=loop.run_forever, daemon=True).start()

    root.mainloop()


# ---------------- MAIN ----------------
if __name__ == "__main__":
    start_gui()
