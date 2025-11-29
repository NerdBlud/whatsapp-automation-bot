# 🤖 WhatsApp Business Automation Bot

A powerful Python-based WhatsApp automation tool for businesses that automatically responds to customer messages based on customizable prompts defined in JSON configuration.

## ✨ Features

- 🔄 **Automatic Responses** - Responds to customer messages based on keywords
- 📝 **JSON Configuration** - Easy-to-edit prompts in `prompts.json`
- 👋 **Welcome Messages** - Automatically greet new contacts
- ⚙️ **Runtime Configuration** - Enable/disable bot without restarting
- 🎯 **Keyword Matching** - Exact and partial keyword matching
- 💬 **Interactive Menu** - Numbered options (1, 2, 3) for customer choices
- 🔧 **Easy Setup** - Simple installation and configuration

## 📋 Requirements

- Python 3.7+
- Google Chrome browser
- ChromeDriver (matching your Chrome version)
- Active WhatsApp account

## 🚀 Installation

1. **Clone the repository**
```bash
git clone https://github.com/nerdblud/whatsapp-automation-bot.git
cd whatsapp-automation-bot
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Download ChromeDriver**
   - Visit [ChromeDriver Downloads](https://chromedriver.chromium.org/downloads)
   - Download the version matching your Chrome browser
   - Extract and place `chromedriver` in your PATH or project directory

4. **Run the bot**
```bash
python whatsapp_bot.py
```

5. **First-time setup**
   - Scan the QR code with your WhatsApp mobile app
   - Your session will be saved for future runs

## 📖 Usage

### Starting the Bot

Run the bot and choose from the menu:

```
1. 🚀 Start Bot          - Begin monitoring messages
2. ⚙️  Toggle Bot         - Enable/disable automation
3. 📝 View Prompts       - See all configured responses
4. ➕ Add New Prompt     - Add new auto-responses
5. ❌ Exit              - Close the application
```

### Configuration File: `prompts.json`

The bot automatically creates `prompts.json` on first run:

```json
{
    "enabled": true,
    "auto_reply_delay": 2,
    "welcome_message": {
        "text": "👋 Welcome! Thank you for contacting us.\n\nHow can we help you today?\n\nType:\n1 - Products\n2 - Support\n3 - Speak to Agent",
        "enabled": true,
        "send_to_new_contacts": true
    },
    "responses": {
        "hello": {
            "response": "Hello! Welcome to our business. How can I help you today?",
            "enabled": true
        },
        "1": {
            "response": "📦 Product Information:\n\nWe offer a wide range of products...",
            "enabled": true
        }
    }
}
```

### Adding Custom Responses

**Method 1: Using the Menu**
- Run the bot
- Select option `4. ➕ Add New Prompt`
- Enter trigger word and response

**Method 2: Edit JSON Directly**
```json
"responses": {
    "your_trigger": {
        "response": "Your custom response here",
        "enabled": true
    }
}
```

### Enabling/Disabling the Bot

**Toggle via Menu:**
- Select option `2. ⚙️ Toggle Bot`

**Toggle via JSON:**
```json
{
    "enabled": false
}
```

## 🔧 Configuration Options

| Option | Description | Default |
|--------|-------------|---------|
| `enabled` | Enable/disable bot | `true` |
| `auto_reply_delay` | Delay before sending (seconds) | `2` |
| `welcome_message.enabled` | Send welcome to new contacts | `true` |
| `welcome_message.send_to_new_contacts` | Auto-send on first message | `true` |
| `responses.[trigger].enabled` | Enable specific response | `true` |

## 💡 Use Cases

### Customer Service
- Instant FAQ responses
- Business hours information
- Product catalog links

### Lead Generation
- Collect customer information
- Qualify leads with menu options
- Route to sales team

### E-commerce
- Order status updates
- Product information
- Payment instructions

### Support
- Troubleshooting guides
- Ticket creation
- Agent handoff

## 📝 Example Prompts

### English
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

## ⚠️ Important Notes

- **WhatsApp Terms of Service**: Use this bot responsibly and in compliance with WhatsApp's terms
- **Session Security**: Keep your `whatsapp_session` folder secure
- **Rate Limiting**: Avoid sending too many messages to prevent bans
- **Testing**: Test thoroughly before deploying to production
- **Backup**: Keep backups of your `prompts.json` configuration

## 🔒 Security Best Practices

1. Don't share your `whatsapp_session` folder
2. Use strong authentication for your WhatsApp account
3. Regularly review and update your prompts
4. Monitor bot activity for unusual patterns
5. Keep ChromeDriver and dependencies updated

## 🐛 Troubleshooting

### QR Code Not Appearing
- Ensure Chrome is properly installed
- Check ChromeDriver version matches Chrome
- Clear `whatsapp_session` folder and retry

### Messages Not Sending
- Verify `enabled: true` in prompts.json
- Check internet connection
- Ensure WhatsApp Web is connected

### Bot Not Responding
- Reload prompts.json (bot auto-reloads every 3 seconds)
- Check trigger keywords match exactly
- Verify `enabled: true` for specific responses

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with [Selenium](https://www.selenium.dev/)
- Powered by [WhatsApp Web](https://web.whatsapp.com/)

## 📞 Support

- 🐛 [Report a bug](https://github.com/nerdblud/ai-code-reviewer/issues)
- 💡 [Request a feature](https://github.com/nerdblud/ai-code-reviewer/issues)
- 📖 [Read the docs](https://github.com/nerdblud/ai-code-reviewer/wiki)


---

Made with ❤️ by Nerdblud | ⭐ the repository if you find it useful