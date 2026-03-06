# Elderly Scam Alert Assistant

An AI-powered system that detects scam messages using a hybrid approach:

• Rule-based detection  
• BERT spam classification model  
• Risk scoring system  
• Web interface for analysis  

## Features

- Detects phishing, lottery scams, OTP scams
- Hybrid ML + rule-based detection
- Risk levels: LOW / MEDIUM / HIGH
- Red flag explanation
- Safe response guidance

## Tech Stack

Python  
BERT (Transformers)  
Torch  
HTTP Server UI  

## Run Locally

Install dependencies:

pip install -r requirements.txt

Start the web app:

python app.py --web

Open:

http://127.0.0.1:8000

## Example Scam Message

"Congratulations! You won ₹10,00,000 lottery. Send OTP immediately to claim."

## Project Structure
