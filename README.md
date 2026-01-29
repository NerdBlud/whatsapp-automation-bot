---

# WhatsApp Business Automation Bot

A Python-based WhatsApp automation tool for businesses that automatically responds to customer messages using customizable prompts defined in a JSON configuration file.

---

## Features

* Automatic responses based on keywords
* JSON-based configuration using `prompts.json`
* Automatic welcome messages for new contacts
* Runtime enable/disable without restarting
* Exact and partial keyword matching
* Interactive menu with numbered options
* Simple setup and configuration

---

## Requirements

* Python 3.7 or higher
* Google Chrome browser
* ChromeDriver (matching your Chrome version)
* Active WhatsApp account

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/nerdblud/WhatsappBot.git
cd WhatsappBot
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Download ChromeDriver:

* Visit [https://chromedriver.chromium.org/downloads](https://chromedriver.chromium.org/downloads)
* Download the version matching your Chrome browser
* Place `chromedriver` in your PATH or project directory

4. Run the bot:

```bash
python whatsapp_bot.py
```

5. First-time setup:

* Scan the QR code with your WhatsApp mobile app
* The session will be saved for future runs

---

## Usage

### Starting the Bot

Run the bot and choose from the menu:

```
1. Start Bot          - Begin monitoring messages
2. Toggle Bot         - Enable or disable automation
3. View Prompts       - Display all configured responses
4. Add New Prompt     - Add new auto-responses
5. Exit               - Close the application
```

---

## Configuration File: `prompts.json`

The bot automatically creates `prompts.json` on first run:

```json
{
    "enabled": true,
    "auto_reply_delay": 2,
    "welcome_message": {
        "text": "Welcome! Thank you for contacting us.\n\nHow can we help you today?\n\nType:\n1 - Products\n2 - Support\n3 - Speak to Agent",
        "enabled": true,
        "send_to_new_contacts": true
    },
    "responses": {
        "hello": {
            "response": "Hello! Welcome to our business. How can I help you today?",
            "enabled": true
        },
        "1": {
            "response": "Product Information:\n\nWe offer a wide range of products...",
            "enabled": true
        }
    }
}
```

---

## Adding Custom Responses

### Method 1: Using the Menu

* Run the bot
* Select option `4. Add New Prompt`
* Enter the trigger word and response

### Method 2: Edit JSON Directly

```json
"responses": {
    "your_trigger": {
        "response": "Your custom response here",
        "enabled": true
    }
}
```

---

## Enabling and Disabling the Bot

### Toggle via Menu

* Select option `2. Toggle Bot`

### Toggle via JSON

```json
{
    "enabled": false
}
```

---

## Configuration Options

| Option                                 | Description                    | Default |
| -------------------------------------- | ------------------------------ | ------- |
| `enabled`                              | Enable or disable bot          | `true`  |
| `auto_reply_delay`                     | Delay before sending (seconds) | `2`     |
| `welcome_message.enabled`              | Enable welcome message         | `true`  |
| `welcome_message.send_to_new_contacts` | Send welcome to new contacts   | `true`  |
| `responses.[trigger].enabled`          | Enable specific response       | `true`  |

---

## Example Prompts

```json
"price": {
    "response": "For pricing info, visit: example.com/pricing",
    "enabled": true
},
"hours": {
    "response": "We're open Mon-Fri, 9AM-6PM",
    "enabled": true
}
```

---

## Important Notes

* Use in compliance with WhatsApp Terms of Service
* Keep your session folder secure
* Avoid sending large volumes of messages to reduce ban risk
* Test thoroughly before production use
* Back up your `prompts.json` configuration

---

## Security Best Practices

* Do not share your session data
* Use strong account security for WhatsApp
* Regularly review and update prompts
* Monitor bot activity
* Keep ChromeDriver and dependencies updated

---

## Troubleshooting

### QR Code Not Appearing

* Ensure Chrome is installed
* Verify ChromeDriver version matches Chrome
* Clear the session folder and retry

### Messages Not Sending

* Verify `enabled: true` in prompts.json
* Check internet connection
* Ensure WhatsApp Web is connected

### Bot Not Responding

* Confirm trigger keywords match
* Verify response is enabled
* Check that configuration auto-reload is working

---

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to your branch
5. Open a Pull Request

---

## License

This project is licensed under the MIT License. See the LICENSE file for details.

---

## Acknowledgments

* Selenium
* WhatsApp Web

---

## Support

* Issues: [https://github.com/nerdblud/WhatsappBot/issues](https://github.com/nerdblud/WhatsappBot/issues)
* Feature requests: [https://github.com/nerdblud/WhatsappBot/issues](https://github.com/nerdblud/WhatsappBot/issues)
* Documentation: [https://github.com/nerdblud/WhatsappBot/wiki](https://github.com/nerdblud/WhatsappBot/wiki)

---
