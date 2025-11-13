# CS50 Web Programming with Python and JavaScript

## Project 2: Commerce

### Description

This is an e-commerce web application built using Django for CS50W Project 2. Users can:

- Register and log in
- Create auction listings
- Place bids
- Comment on listings
- Add or remove listings from their watchlist
- Close auctions as listing owners
- Browse active listings by categories

### Features

- User authentication (register, login, logout)
- Secure bidding system with validation
- Django models for users, listings, bids, comments, and watchlists
- Comments section for each listing
- Watchlist system per user
- Auction closing with winner declaration
- Category filtering

### Technologies Used

- Python 3
- Django Web Framework
- HTML/CSS
- Django Template Language
- Bootstrap (optional styling)
- SQLite (Django's default database)

### How to Run Locally

1. Clone the repository:

```bash
git clone https://github.com/me50/YOUR_USERNAME.git
cd commerce
````

2. Create a virtual environment and activate it:

```bash
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies (if you have `requirements.txt`):

```bash
pip install -r requirements.txt
```

4. Run migrations:

```bash
python manage.py migrate
```

5. Start the development server:

```bash
python manage.py runserver
```

6. Open your browser and visit:

```
http://127.0.0.1:8000/
```

### Walkthrough Video

[Click to Watch on YouTube](https://youtu.be/UrD11v9HFx0)

### Author

Paul Victor
CS50w 2025




### 📝 Final Step

Make sure to replace `YOUR_USERNAME` in the clone URL with your actual GitHub username.

Let me know once you paste this file or if you want me to help you push it to GitHub!```
