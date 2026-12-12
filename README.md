Basilico by Sara – AI Customer Support Chatbot

An AI-powered customer support chatbot for Basilico by Sara, a restaurant in Lahore, Pakistan.

The chatbot answers customer questions using the restaurant's website content and provides the source page link with every answer.

Features

- Answers restaurant-related customer questions.
- Provides menu and food price information.
- Answers questions about restaurant opening hours and location.
- Uses website content collected through Olostep.
- Extracts information from the restaurant's menu PDF.
- Provides source page links with answers.
- Offers an interactive web-based chat interface.

Technologies Used

- Python – Backend programming.
- Flask – Web application framework.
- Olostep – Website crawling and data extraction.
- Gemini API – AI-powered answer generation.
- HTML – Chatbot interface.

How I Used Olostep

- "crawl.py" starts an Olostep crawl of https://basilicobysara.com/ with a maximum of 15 pages.
- "fetch.py" retrieves crawled website pages and their Markdown content through the Olostep API.
- The collected content is saved in "site.json".
- Olostep also extracts information from the restaurant's menu PDF, allowing the chatbot to answer menu and price questions.
- "Basilico by Sara is a sample business, this is not an official project of theirs." 

Project Structure

- "app.py" – Application-related Python file.
- "crawl.py" – Starts the website crawling process.
- "fetch.py" – Retrieves website content and saves it to "site.json".
- "site.json" – Stores the collected website information.
- "server.py" – Handles customer questions and generates AI answers.
- "index.html" – Provides the chatbot interface.
- "README.md" – Project documentation.

How It Works

1. Olostep crawls the restaurant website and collects its content.
2. "fetch.py" retrieves the collected pages and stores their content in "site.json".
3. The customer enters a question through the chatbot interface.
4. "server.py" sends the question and restaurant website content to the Gemini API.
5. Gemini generates an answer based on the provided restaurant information.
6. The chatbot displays the answer along with its source page URL.

Installation and Setup

1. Install Dependencies

pip install langchain-olostep flask requests

2. Configure API Keys

Set the following environment variables:

- "OLOSTEP_API_KEY"
- "GEMINI_API_KEY"

Keep API keys private and never upload them to GitHub.

3. Collect Restaurant Website Data

Run the following commands:

python crawl.py
python fetch.py

These scripts collect website information and save it in "site.json".

4. Run the Chatbot

Start the Flask server:

python server.py

The Flask server starts, and the chatbot automatically opens in your default web browser.

The local chatbot address is:

"http://127.0.0.1:5000"

No need to open the browser manually.

Notes

- The catering and about pages were blocked by the website's bot protection, so their content is not included in the chatbot's knowledge base.
- The chatbot uses the collected restaurant website content to answer customer questions.
- API keys are stored in environment variables and are not hardcoded in the source code.

Project Purpose

The purpose of this project is to provide restaurant customers with an easy way to get information about the restaurant through an AI-powered chatbot.
