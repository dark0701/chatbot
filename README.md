 Cloud Institution Chatbot
This repository contains a Python Tkinter application that functions as an interactive chatbot.
It leverages Google's Gemini API for natural language processing and SerpAPI for performing web searches, providing a dynamic and informative user experience.
Features
Interactive GUI Chat Interface: A user-friendly graphical interface built with Tkinter.
Gemini API Integration: Utilizes the Gemini API to generate intelligent and context-aware responses.
Web Search Capability: Integrates with SerpAPI to fetch real-time information from Google search results.
Asynchronous Operations: Employs asyncio and aiohttp for non-blocking network requests, ensuring a responsive UI.
Configurable API Keys: Easily set up your Gemini and SerpAPI keys.
Prerequisites
Python 3.7+
tkinter (usually included with standard Python installations)
aiohttp library. Install it using pip:
A valid Google Gemini API Key.
A valid SerpAPI Key.
Installation
Clone this repository to your local machine.
Navigate to the project directory.
Install the required Python package:
Configuration
Before running the application, you need to set your API keys. You can do this by modifying the following constants at the beginning of the Python script:
GEMINI_API_KEY: Replace "AIzaSyCN0niD2hAkY748mlyAtxZDZyBlM-m9ZYg" with your actual Gemini API key.
SERPAPI_KEY: Replace "YOUR_SERPAPI_KEY" with your actual SerpAPI key.
Usage
Ensure you have configured your API keys as described above.
Run the Python script from your terminal:
python your_script_name.py (Replace your_script_name.py with the actual filename)
The chatbot GUI will launch.
Type your messages into the input field at the bottom.
Press Enter or click the "Send ➤" button to send your message.
To perform a Google search, preface your query with search: (e.g., search: latest AI news).
Notes
The Gemini API key used in the example is a placeholder and should not be used.
The SerpAPI key also needs to be replaced with your personal key.
This application is designed for demonstration and may require further error handling or features for production use.
