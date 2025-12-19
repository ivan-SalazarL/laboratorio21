import json

equipos = [
    {"nombre": "Barcelona", "pais": "España", "nivelAtaque": 90, "nivelDefensa": 85},
    {"nombre": "Bayern", "pais": "Alemania", "nivelAtaque": 92, "nivelDefensa": 88},
    {"nombre": "River", "pais": "Argentina", "nivelAtaque": 85, "nivelDefensa": 80}
]

print(json.dumps(equipos, indent=4, ensure_ascii=False))
