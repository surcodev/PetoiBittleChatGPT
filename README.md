"# PetoiBittleChatGPT" 
This Project provides a conversation between a robot dog Petoi and Chat GPT.
I used this robot. https://www.petoi.com/
I have a command set for the robot and while I am chatting with the robot, the robot can find the right command.
For example 
me:Hey buddy, let's walk
robot:I love walking. Let's do it. The command is The relevant command for your greeting is:##kwkF##"

I catch the "##kwkF##" command and I send it to robot with bluetooth.

I used OPEN AI api and ChatGPT 4oMini model.

You can see the action here.
https://www.youtube.com/watch?v=zfnB-2Yf6jM

![Slayt11](https://github.com/user-attachments/assets/5fa66cb9-1ba5-4434-bd65-db6a352ed8ba)
![Slayt12](https://github.com/user-attachments/assets/9a827418-ca5a-43f5-91d2-1055fc9b0e89)
![Slayt16](https://github.com/user-attachments/assets/ca566104-b64f-4216-b76b-47d8eca0b815)
![Slayt17](https://github.com/user-attachments/assets/e7d83d9a-bb19-4814-ad7d-f5a3cfe13047)
![Slayt18](https://github.com/user-attachments/assets/042c213a-ea39-45b4-a8d2-e51af5149a34)
![Slayt19](https://github.com/user-attachments/assets/f911c47b-8502-4eab-ad7d-a5deb096f90e)
![Slayt20](https://github.com/user-attachments/assets/e47ee475-34c8-4780-b20f-c92df31745fe)
![Slayt21](https://github.com/user-attachments/assets/c8c3f29d-36b4-42f1-b28c-355c395892f6)
![Slayt22](https://github.com/user-attachments/assets/ce2ed3ad-f3a6-4ca9-84f1-916a767300b3)

---

## Comandos de voz personalizados (en español)

Esta parte permite decirle tus propias frases al robot usando el micrófono de la
computadora. No hace falta comprar nada ni tocar el firmware del Bittle.

### Cómo funciona

1. `speechtotextEn.py` escucha el micrófono y convierte tu voz en texto.
2. `frases_personalizadas.py` compara ese texto con tus frases de
   **`FrasesPersonalizadas.json`**. Si coincide, manda el comando al robot al
   instante, sin llamar a ChatGPT (gratis y sin equivocarse de movimiento).
3. Si no coincide, va a ChatGPT, que elige un comando de **`Commands.json`** y
   además te contesta hablando.

### Grabar una frase nueva

Abre `FrasesPersonalizadas.json` y agrega un bloque:

```json
{
  "frases": ["modo fiesta", "pon la fiesta"],
  "comando": "kchr",
  "respuesta": "Que empiece la fiesta!"
}
```

- **`frases`**: todas las formas en que puedas decirlo. Pon varias, así acierta más.
- **`comando`**: un token de `Commands.json` (por ejemplo `kchr`, `kwkF`, `ksit`).
- **`respuesta`**: lo que el robot dice en voz alta. Puedes dejarlo vacío.

No hay límite de frases, y no hay que reiniciar nada más que el programa.

### Probar sin robot ni micrófono

```bash
python frases_personalizadas.py "pon la fiesta"
```

Te dice qué comando habría enviado, o si se lo pasaría a ChatGPT.

### Configuración (`.env`)

Copia `.env.example` a `.env` y rellena:

| Variable | Para qué sirve |
|---|---|
| `OPENAI_API_KEY` | Tu clave de OpenAI |
| `GOOGLE_TTS_API_KEY` | Tu clave de Google Text-to-Speech (la voz del robot) |
| `SPEECH_LANGUAGE` | Idioma del micrófono, por defecto `es-ES` |
| `TTS_LANGUAGE` | Idioma de la voz, por defecto `es-ES` |
| `CUSTOM_PHRASES_THRESHOLD` | Qué tan parecida tiene que ser la frase (0 a 1), por defecto `0.82` |

El `.env` ya no se sube a GitHub, así que tus claves se quedan en tu computadora.

### La otra vía: el módulo de voz de Petoi (sin internet)

El módulo de voz de Petoi graba hasta 10 frases propias dentro del robot, sin
computadora ni internet. En la **BiBoard V0_2** va al puerto serie 2
(pines `Tx2`/`Rx2`, GPIO 17 y 16), que está en el conector de expansión `P16`, o
integrado en el *BiBoard Extension Hat V1.0*, que se compra aparte. En el
firmware hay que activar `#define BiBoard_V0_2` y `#define VOICE` en
`OpenCatEsp32.ino`. Luego se dice "start learning", se graban las frases en
orden, y se asocia cada una a un movimiento editando `voice.h`.
