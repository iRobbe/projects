import os
import sys
from dotenv import load_dotenv
import google.generativeai as genai

# Lataa avaimet .env-tiedostosta
load_dotenv()

class BasicAgent:
    def __init__(self):
        #haetaan API-avain
        api_key = os.getenv("GEMINI_API_KEY")

        #tarkistetaan avaimen olemassaolo
        if not api_key:
            print("VIRHE: GEMINI_API_KEY puuttuu .env-tiedostosta!")
            sys.exit(1)
            
        # Alustetaan Googlen AI
        genai.configure(api_key=api_key)
        
        # Määritellään malli ja turvaohjeet (System Instruction)
        self.model = genai.GenerativeModel(
            model_name="gemini-2.5-flash",
            system_instruction="Olet erittäin kokenut asiakaspalvelija. Vastaat lyhyesti ja ytimekkäästi. Saat asiakkaan aina hyvälle mielelle ja tuntemaan itsensä kohdatuksi."
        )
        
        # Käynnistetään chat-sessio (muisti)
        self.chat = self.model.start_chat(history=[])

    def ask_ai(self, user_prompt):
        try:
            # Lähetetään viesti
            response = self.chat.send_message(user_prompt)
            return response.text
        except Exception as e:
            return f"Virhe yhteydessä: {e}"

if __name__ == "__main__":
    agent = BasicAgent()
    print("Olen ilmainen Gemini-Agentti (kirjoita 'exit' lopettaaksesi)")
    
    while True:
        user_input = input("\nSinä: ")
        if user_input.lower() in ['exit', 'lopeta']:
            break
            
        vastaus = agent.ask_ai(user_input)
        print(f"AI: {vastaus}")