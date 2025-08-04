# DemoQA Automation Script

This project uses **Selenium WebDriver** in Python to automate interaction with the [DemoQA](https://demoqa.com/) website. It demonstrates browser automation including login, form filling, file download, and basic UI navigation.

---

## 🚀 Features

- Automated login to a demo account
- Navigation between multiple sections
- Input form automation with user details
- File download automation
- Element interaction with wait and JavaScript click
- Custom download directory setup

---

## 📁 Project Structure

```
.
├── chromedriver-win64/
│   └── chromedriver.exe        # ChromeDriver binary
├── main.py                     # Automation script
├── README.md                   # Project documentation
```

---

## 🧰 Requirements

- Python 3.x
- Google Chrome installed
- ChromeDriver (version compatible with your Chrome browser)

Install the required Python packages using pip:

```bash
pip install selenium
```

---

## ⚙️ How It Works

### 1. **Browser Configuration**
- Disables Chrome search engine choice screen
- Sets the default download directory to the current working folder

### 2. **Login Automation**
- Navigates to https://demoqa.com/login
- Inputs username and password
- Submits login form using JavaScript click

### 3. **Form Filling**
- Opens the text box section
- Enters full name, email, and addresses
- Submits the form

### 4. **Download File**
- Navigates to upload/download section
- Clicks the download button to save a file locally

---

## 🧪 Run the Script

```bash
python main.py
```

Make sure:
- You have `chromedriver.exe` in the `chromedriver-win64` folder
- You are connected to the internet
- Chrome browser is installed and not blocked by firewall/antivirus

---

## 💡 Notes

- If you encounter SSL handshake errors, try adding the following to your options:
  ```python
  chrome_options.add_argument("--ignore-certificate-errors")
  ```

- You can change the download directory by modifying:
  ```python
  download_path = os.getcwd()  # or your custom path
  ```

---


