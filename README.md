# 🛒 Amazon Price Tracker

An automated Amazon price tracking tool built with Python.

This project monitors the price of a product on Amazon and sends an email notification whenever the price drops below a target value that you define.

Instead of manually checking product prices every day, the script does it automatically and alerts you when it's time to buy.

---

## 🚀 Features

* Scrapes live product data from Amazon
* Extracts product name and current price
* Compares the current price against a target price
* Sends email notifications automatically
* Uses environment variables for sensitive credentials
* Can be scheduled to run automatically on PythonAnywhere

---

## 🧠 How It Works

1. Send a request to an Amazon product page.
2. Extract the product title and current price using BeautifulSoup.
3. Clean and format the scraped data.
4. Compare the current price with a predefined target price.
5. If the price is below the target:

   * Generate an alert message.
   * Send an email notification using SMTP.

---

## 📁 Project Structure

```text
amazon-price-tracker/
│
├── main.py
├── .env
├── .gitignore
└── README.md
```

---

## 🔧 Technologies Used

* Python
* Requests
* BeautifulSoup4
* SMTP
* python-dotenv
* lxml

---

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/Mohammad-Riaz/amazon-price-tracker.git
cd amazon-price-tracker
```

Install dependencies:

```bash
pip install requests beautifulsoup4 python-dotenv lxml
```

---

## 🔐 Environment Variables

Create a `.env` file:

```env
SMTP_ADDRESS=smtp.gmail.com

EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
```

### Gmail Users

If you use Gmail, create an App Password:

1. Enable Two-Factor Authentication.
2. Open Google Account Settings.
3. Navigate to Security → App Passwords.
4. Generate a new App Password.
5. Use the generated password in your `.env` file.

---

## ⚙️ Configuration

Change the product URL:

```python
url = "YOUR_AMAZON_PRODUCT_URL"
```

Change your target price:

```python
BUY_PRICE = 6000
```

When the product price falls below this value, an email notification will be sent.

---

## ▶️ Run

```bash
python main.py
```

---

## Example Email

```text
Subject: Amazon Price Alert!

Apple iPhone 16 Pro Max 256GB is on sale for SAR 5599.00!

https://amazon.sa/...
```

---

## ☁️ Running on PythonAnywhere

### Step 1: Create an Account

Create a free account on:

https://www.pythonanywhere.com

---

### Step 2: Upload Your Project

Open a Bash Console and clone your repository:

```bash
git clone https://github.com/Mohammad-Riaz/amazon-price-tracker.git
```

---

### Step 3: Install Dependencies

```bash
pip install --user requests beautifulsoup4 python-dotenv lxml
```

---

### Step 4: Create Your .env File

Inside your project directory:

```bash
nano .env
```

Add:

```env
SMTP_ADDRESS=smtp.gmail.com

EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
```

Save the file.

---

### Step 5: Test the Script

```bash
python main.py
```

Verify that it runs successfully.

---

### Step 6: Schedule the Script

Open:

```text
Tasks
```

Create a new scheduled task:

```bash
python3.13 /home/yourusername/amazon-price-tracker/main.py
```

Choose how often you want it to run:

* Daily
* Hourly
* Every few hours

PythonAnywhere will automatically execute the script and send alerts when the price drops below your target.

---

## 🧠 What I Learned

* Web scraping with BeautifulSoup
* Parsing HTML content
* Cleaning scraped text
* Working with HTTP headers
* Using environment variables
* Sending emails with SMTP
* Automating real-world tasks

---

## ⚠️ Notes

* Amazon may occasionally change its HTML structure.
* Scraping may stop working if Amazon updates their page layout.
* Some Amazon pages may require updated request headers.
* Free PythonAnywhere accounts have scheduling limitations.

---

## 🎯 Summary

This project combines web scraping and automation to create a practical price monitoring tool. Simply provide a product URL and a target price, and the script will notify you when the product becomes affordable.
