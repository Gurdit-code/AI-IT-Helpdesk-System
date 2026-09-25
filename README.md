# AI IT Helpdesk

An AI-powered IT Helpdesk system built with Django and Machine Learning.

## Features

- Create IT support tickets
- AI-based ticket category prediction
- AI-based priority prediction
- Ticket status management
- Technician assignment
- Search and filter tickets
- Dashboard with ticket statistics
- Charts for category and priority
- REST API
- Docker support

## AI Classification

The system uses Machine Learning to automatically predict:

- **Category:** Network, Hardware, Software, Access
- **Priority:** Low, Medium, High, Critical

The ML models use **TF-IDF** and **Logistic Regression**.

## Technologies

- Python
- Django
- Django REST Framework
- Scikit-learn
- Pandas
- SQLite
- HTML
- CSS
- JavaScript
- Chart.js
- Docker

## Run with docker
docker compose up --build    # only for first time

docker compose up
then open application http://127.0.0.1:8000/

if the model need to trained again:
python ml/train.py

## Example 
Enter:
Title: wifi not working 
desciption: my office wi-fi is not working

The System autometically classify it as: 
Category: Network
Priority: High

## Auther
Gurditta