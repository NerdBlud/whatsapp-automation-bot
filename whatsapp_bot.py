import json
import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

class WhatsAppBot:
    def __init__(self):
        self.driver = None
        self.prompts = {}
        self.processed_messages = set()  
        
        self.init_prompts_file()
        
        self.load_prompts()
    
    def init_prompts_file(self):
        
        if not os.path.exists('prompts.json'):
            default_prompts = {
                "enabled": True,
                "auto_reply_delay": 2,
                "welcome_message": {
                    "text": "👋 Welcome! Thank you for contacting us.\n\nHow can we help you today?\n\nType:\n1 - Products\n2 - Support\n3 - Speak to Agent",
                    "enabled": True,
                    "send_to_new_contacts": True
                },
                "responses": {
                    "hello": {
                        "response": "Hello! Welcome to our business. How can I help you today?",
                        "enabled": True
                    },
                    "hi": {
                        "response": "Hi there! 👋 Thanks for reaching out. What can I do for you?",
                        "enabled": True
                    },
                    "1": {
                        "response": "📦 Product Information:\n\nWe offer a wide range of products. Visit our website: example.com/products\n\nWould you like specific product details?",
                        "enabled": True
                    },
                    "2": {
                        "response": "🛠 Technical Support:\n\nPlease describe your issue and our support team will assist you shortly.\n\nYou can also check our FAQ: example.com/faq",
                        "enabled": True
                    },
                    "3": {
                        "response": "👤 Connecting you to a human agent...\n\nPlease wait while we find an available representative.",
                        "enabled": True
                    },
                    "price": {
                        "response": "💰 For pricing information, please visit our website or contact our sales team at sales@example.com",
                        "enabled": True
                    },
                    "help": {
                        "response": "ℹ️ Available Commands:\n\n1 - Products\n2 - Support\n3 - Agent\n\nOr just type your question!",
                        "enabled": True
                    }
                }
            }
            
            with open('prompts.json', 'w', encoding='utf-8') as f:
                json.dump(default_prompts, f, indent=4, ensure_ascii=False)
            print("✅ Created prompts.json")
    
    def load_prompts(self):
        """Load prompts from prompts.json"""
        with open('prompts.json', 'r', encoding='utf-8') as f:
            self.prompts = json.load(f)
    
    def save_prompts(self):
        """Save prompts to prompts.json"""
        with open('prompts.json', 'w', encoding='utf-8') as f:
            json.dump(self.prompts, f, indent=4, ensure_ascii=False)
    
    def get_response(self, user_message):
        
        responses = self.prompts.get("responses", {})
        
        check_message = user_message.strip().lower()
        
        for keyword, prompt_data in responses.items():
            if prompt_data.get("enabled", True):
                if keyword.lower() == check_message:
                    return prompt_data["response"]
        
        for keyword, prompt_data in responses.items():
            if prompt_data.get("enabled", True):
                if keyword.lower() in check_message:
                    return prompt_data["response"]
        
        return None
    
    def start_driver(self):
        print("\nInitializing WhatsApp Web...")
        
        options = webdriver.ChromeOptions()
        options.add_argument("user-data-dir=./whatsapp_session")
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        
        self.driver = webdriver.Chrome(options=options)
        self.driver.get("https://web.whatsapp.com")
        
        print("\nPlease scan the QR code with your phone...")
        
        WebDriverWait(self.driver, 90).until(
            EC.presence_of_element_located((By.XPATH, '//div[@contenteditable="true"][@data-tab="3"]'))
        )
        print("WhatsApp Web loaded successfully!\n")
        time.sleep(3)
    
    def get_contact_name(self):
        try:
            name_element = self.driver.find_element(By.XPATH, '//header//span[@dir="auto"]')
            return name_element.text
        except:
            return "Unknown"
    
    def get_last_message(self):
        try:
            messages = self.driver.find_elements(By.XPATH, '//div[contains(@class, "message-in")]//span[@dir="ltr"]')
            if messages:
                return messages[-1].text
            return ""
        except:
            return ""
    
    def send_message(self, message):
        try:
            msg_box = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.XPATH, '//div[@contenteditable="true"][@data-tab="10"]'))
            )
            
            lines = message.split('\n')
            for i, line in enumerate(lines):
                msg_box.send_keys(line)
                if i < len(lines) - 1:
                    msg_box.send_keys(Keys.SHIFT + Keys.ENTER)
            
            time.sleep(self.prompts.get("auto_reply_delay", 1))
            msg_box.send_keys(Keys.ENTER)
            time.sleep(1)
            
            return True
        except Exception as e:
            print(f"Error sending message: {e}")
            return False
    
    def is_new_contact(self, contact):
        return contact not in self.processed_messages
    
    def process_chat(self):
        try:
            contact = self.get_contact_name()
            user_message = self.get_last_message()
            
            if not user_message:
                return
            
            message_id = f"{contact}:{user_message}"
            
            if message_id in self.processed_messages:
                return
            
            print(f"\n💬 From: {contact}")
            print(f"📩 Message: {user_message}")
            
            if self.is_new_contact(contact):
                welcome_config = self.prompts.get("welcome_message", {})
                if welcome_config.get("enabled", False) and \
                   welcome_config.get("send_to_new_contacts", False):
                    
                    welcome_msg = welcome_config.get("text", "")
                    if welcome_msg:
                        print(f"Sending welcome message...")
                        self.send_message(welcome_msg)
                        self.processed_messages.add(contact)
                        self.processed_messages.add(message_id)
                        return
            
            response = self.get_response(user_message)
            
            if response:
                print(f"Auto-reply: {response[:50]}...")
                self.send_message(response)
                self.processed_messages.add(message_id)
            else:
                print(f"No matching prompt found")
                self.processed_messages.add(message_id)
                
        except Exception as e:
            print(f"Error processing chat: {e}")
    
    def run(self):
        """Main bot loop"""
        print("\n" + "="*60)
        print("WhatsApp Automation Bot Started")
        print("="*60)
        print(f"Status: {'✅ ENABLED' if self.prompts.get('enabled', True) else '❌ DISABLED'}")
        print(f"Loaded prompts: {len([p for p in self.prompts.get('responses', {}).values() if p.get('enabled', True)])}")
        print("="*60)
        
        self.start_driver()
        
        print("Monitoring for new messages...\n")
        
        try:
            while True:
                self.load_prompts()
                
                if not self.prompts.get("enabled", True):
                    time.sleep(5)
                    continue
                
                try:
                    unread = self.driver.find_elements(
                        By.XPATH, 
                        '//span[@data-icon="status-unread" or @aria-label and contains(@aria-label, "unread")]'
                    )
                    
                    if unread:
                        print(f"\nFound {len(unread)} unread chat(s)")
                        
                        parent = unread[0].find_element(By.XPATH, './ancestor::div[@role="listitem"]')
                        parent.click()
                        time.sleep(2)
                        
                        self.process_chat()
                        
                except Exception as e:
                    pass  
                
                time.sleep(3)
                
        except KeyboardInterrupt:
            print("Bot stopped by user")
        finally:
            self.cleanup()
    
    def cleanup(self):
        """Clean up resources"""
        if self.driver:
            self.driver.quit()
        print("Goodbye!")

def display_menu():
    """Display main menu"""
    print("\n" + "="*60)
    print("WhatsApp Automation Bot - Control Panel")
    print("="*60)
    print("1. 🚀 Start Bot")
    print("2. ⚙️ Toggle Bot (Enable/Disable)")
    print("3. 📝 View Prompts")
    print("4. ➕ Add New Prompt")
    print("5. ❌ Exit")
    print("="*60)

def toggle_bot():
    """Toggle bot enabled/disabled"""
    with open('prompts.json', 'r', encoding='utf-8') as f:
        prompts = json.load(f)
    
    current = prompts.get('enabled', True)
    prompts['enabled'] = not current
    
    with open('prompts.json', 'w', encoding='utf-8') as f:
        json.dump(prompts, f, indent=4, ensure_ascii=False)
    
    status = "ENABLED" if prompts['enabled'] else "DISABLED"
    print(f"\nBot is now: {status}")

def view_prompts():
    """View current prompts"""
    with open('prompts.json', 'r', encoding='utf-8') as f:
        prompts = json.load(f)
    
    print("\nCurrent Prompts:")
    print(f"Bot Status: {'ENABLED' if prompts.get('enabled', True) else 'DISABLED'}")
    print(f"\nResponses:")
    
    for trigger, data in prompts.get('responses', {}).items():
        status = "✅" if data.get("enabled", True) else "❌"
        print(f"\n{status} Trigger: '{trigger}'")
        print(f"   Response: {data['response'][:80]}...")

def add_prompt():
    """Add new prompt"""
    with open('prompts.json', 'r', encoding='utf-8') as f:
        prompts = json.load(f)
    
    print("\nAdd New Prompt")
    trigger = input("Enter trigger word/phrase: ").strip()
    
    if not trigger:
        print("Trigger cannot be empty!")
        return
    
    response = input("Enter response message: ").strip()
    
    if not response:
        print("Response cannot be empty!")
        return
    
    if 'responses' not in prompts:
        prompts['responses'] = {}
    
    prompts['responses'][trigger] = {
        "response": response,
        "enabled": True
    }
    
    with open('prompts.json', 'w', encoding='utf-8') as f:
        json.dump(prompts, f, indent=4, ensure_ascii=False)
    
    print(f"Prompt added: '{trigger}' -> '{response[:50]}...'")

if __name__ == "__main__":
    print("Initializing WhatsApp Automation Bot...")
    
    bot = WhatsAppBot()
    
    while True:
        display_menu()
        choice = input("\nSelect option: ").strip()
        
        if choice == "1":
            bot = WhatsAppBot()
            bot.run()
        elif choice == "2":
            toggle_bot()
        elif choice == "3":
            view_prompts()
        elif choice == "4":
            add_prompt()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option!")