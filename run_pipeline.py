#!/usr/bin/env python3
"""Pipeline de creación de imagen por voz: navegador → generador gratuito → screenshot → artefacto."""
import asyncio
import os
import sys
from browser_controller import BrowserController

PROMPT = os.environ.get("PROMPT", "Valentina, dark street, lace-up boots, standing, cinematic lighting")
TARGET_URL = os.environ.get("TARGET_URL", "https://perchance.org/ai-character-generator")

async def main():
    ctrl = BrowserController(headless=True, user_data_dir=None)
    await ctrl.initialize()
    try:
        print(f"Navegando a {TARGET_URL}")
        r = await ctrl.goto(TARGET_URL)
        print(r)
        await ctrl.wait(seconds=3)
        # Intento de relleno genérico del prompt
        content = await ctrl.get_content(max_chars=3000)
        print(content.get("text_preview", "")[:1500])
        # Screenshot del estado inicial
        await ctrl.screenshot(path="output_initial.png")
        # Intento de fill en textarea común
        for sel in ["textarea", "#prompt", "input[type=text]"]:
            fr = await ctrl.fill(sel, PROMPT)
            if fr.get("status") == "success":
                print(f"Prompt cargado en {sel}")
                break
        await ctrl.screenshot(path="output.png")
        print("Pipeline ejecutado. Artefacto: output.png")
    finally:
        await ctrl.close()

if __name__ == "__main__":
    asyncio.run(main())
