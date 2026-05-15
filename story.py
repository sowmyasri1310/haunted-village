from ai_engine import AIEngine

class Story:
    def __init__(self):
        self.ai = AIEngine()
        self.scenes = {
            1: {
                "title": "The Haunted Hospital🏥",
                "description": "You wake up in a dark, abandoned hospital. The air is thick with dust and the scent of decay. You hear distant whispers in Spanish.",
                "action": "[A skeleton doctor stands behind the desk, pointing at a rusty key hanging on the wall]",
                "villager_says": "¡El hospital es peligroso! ¡Toma la llave!",
                "choices": ["Search the room", "Listen carefully", "Try to open the door"],
                "correct_choice": 0,
                "words": {"hospital": "hospital", "doctor": "doctor", "el": "the", "llave": "key"},
                "item": "old key"
            },
            2: {
                "title": "The Mysterious Village🛖",
                "description": "You escape the hospital and enter the foggy village. Shadows move in the corners of your vision. Ancient buildings surround you.",
                "action": "[A hooded villager points urgently towards the dark forest path]",
                "villager_says": "¡No esperes! ¡La llave abre la puerta! ¡Corre rápido!",
                "choices": ["Ask for help", "Look for a place to hide", "Follow the forest path"],
                "correct_choice": 2,
                "words": {"en": "in", "puerta": "door", "corre": "run", "rápido": "quickly", "la": "the"},
                "item": "torn map"
            },
            3: {
                "title": "The Dark Forest🌲",
                "description": "You enter a twisted forest where gnarled trees block out the moonlight. The ground beneath your feet is cold and damp. Strange sounds echo around you.",
                "action": "[A ghostly figure of an old man appears, holding out a weathered map, then fades into mist]",
                "villager_says": "¡Sigue el mapa! ¡El cementerio está cerca! ¡Cuidado!",
                "choices": ["Study the map", "Run deeper into the forest", "Climb a tree"],
                "correct_choice": 0,
                "required_item": "torn map",
                "words": {"mapa": "map", "cuidado": "careful", "cerca": "near", "está": "is"},
                "item": "ancient compass"
            },
            4: {
                "title": "The Old Cemetery🪦",
                "description": "Gravestones rise from the earth like broken teeth. Fog swirls around the crumbling graves. A massive stone tomb stands in the center, covered in mysterious symbols.",
                "action": "[A phantom priest emerges from behind a tombstone, raising a skeletal hand to the tomb entrance]",
                "villager_says": "¡La tumba contiene el secreto final! ¡La puerta está abierta! ¡Entra con la llave!",
                "choices": ["Enter the tomb immediately", "Search the graves", "Run back"],
                "correct_choice": 0,
                "required_item": "old key",
                "words": {"tumba": "tomb", "secreto": "secret", "final": "final", "contiene": "contains"},
                "item": "strange artifact"
            },
            5: {
                "title": "The Ancient Tomb",
                "description": "Inside the tomb, you find walls covered in faded Spanish inscriptions. A glowing portal shimmers in the center of the chamber, pulsing with an eerie light.",
                "action": "[The artifact suddenly glows, and a spectral voice whispers: 'El final está cerca... la llave abre el camino...']",
                "villager_says": "¡La llave! ¡Usa la llave en el portal! ¡Ahora es el momento! ¡Rápido!",
                "choices": ["Use the key on the portal", "Touch the artifact", "Run away"],
                "correct_choice": 0,
                "required_item": "strange artifact",
                "words": {"camino": "path", "momento": "moment", "ahora": "now", "portal": "portal"},
                "item": "glowing key"
            },
            6: {
                "title": "The Village Gate - Escape!🪽",
                "description": "You are transported to the edge of the village. The massive iron gate stands before you, glowing with spectral energy. Behind you, the entire village seems to come alive, reaching towards you with invisible hands.",
                "action": "[The ghost villagers form a barrier behind you, their voices wailing. The gate begins to open, revealing freedom beyond]",
                "villager_says": "¡Corre rápido! ¡Está aquí el final! ¡Escapa ahora! ¡Adiós!",
                "choices": ["Use the glowing key on the gate", "Fight the spirits", "Surrender"],
                "correct_choice": 0,
                "required_item": "glowing key",
                "words": {"escapa": "escape", "adiós": "goodbye", "final": "final", "aquí": "here"},
                "item": None
            }
        }

    def get_scene(self, level):
        """Get scene data for a level."""
        return self.scenes.get(level, None)

    def generate_dialogue(self, level):
        """Generate AI dialogue for the scene."""
        scene = self.get_scene(level)
        if scene:
            return self.ai.generate_dialogue(scene["dialogue_prompt"])
        return "No dialogue available."

    def generate_narration(self, level):
        """Generate narration for the scene."""
        scene = self.get_scene(level)
        if scene:
            return self.ai.generate_narration(scene["description"])
        return "No narration available."