import cohere
import os
from dotenv import load_dotenv

load_dotenv()

class AIEngine:
    def __init__(self):
        api_key = os.getenv("COHERE_API_KEY")
        if not api_key:
            self.co = None
            self.api_available = False
        else:
            self.co = cohere.Client(api_key)
            self.api_available = True

    def _fallback_text(self, prompt):
        """Provide a simple fallback response when the Cohere API is unavailable."""
        if "hospital" in prompt.lower():
            return "[doctor leans forward menacingly] El hospital... está muerto."
        if "village" in prompt.lower():
            return "[villager points urgently towards church] ¡La llave! ¡Corre!"
        if "church" in prompt.lower():
            return "[priest's voice echoes] ¡Rápido! ¡La puerta!"
        if "spirit" in prompt.lower() or "final" in prompt.lower():
            return "[ghostly figure materializes] ¡Corre rápido! ¡Está aquí!"
        return "[figure trembles] La escena es peligrosa..."

    def generate_dialogue(self, prompt):
        """Generate creepy villager dialogue or narration."""
        if not self.api_available:
            return self._fallback_text(prompt)

        response = self.co.generate(
            model='command',
            prompt=prompt,
            max_tokens=50,
            temperature=0.6,
            stop_sequences=["\n"]
        )
        return response.generations[0].text.strip()

    def generate_hint(self, context):
        """Generate a hint for the player."""
        prompt = f"Provide a subtle hint in Spanish about: {context}. Keep it short and mysterious."
        if not self.api_available:
            return self._fallback_text(prompt)
        return self.generate_dialogue(prompt)

    def generate_narration(self, scene_description):
        """Generate immersive scene narration."""
        prompt = f"Write a creepy narration for this scene: {scene_description}. Use short sentences, build suspense. Max 2 sentences."
        if not self.api_available:
            return self._fallback_text(prompt)
        return self.generate_dialogue(prompt)