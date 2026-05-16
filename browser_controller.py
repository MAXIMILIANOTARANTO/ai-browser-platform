#!/usr/bin/env python3
"""
BrowserController mejorado para la Plataforma AI Browser.
Soporta persistent context, stealth básico y acciones JSON.
"""

import asyncio
import json
import random
from typing import Any, Dict, Optional
from playwright.async_api import async_playwright, Page, BrowserContext, Browser

class BrowserController:
    def __init__(self, headless: bool = True, user_data_dir: Optional[str] = "./user_profile"):
        self.headless = headless
        self.user_data_dir = user_data_dir
        self.playwright = None
        self.browser: Optional[Browser] = None
        self.context: Optional[BrowserContext] = None
        self.page: Optional[Page] = None
        self._initialized = False

    async def initialize(self):
        if self._initialized:
            return
        self.playwright = await async_playwright().start()

        launch_args = {
            "headless": self.headless,
            "args": [
                "--disable-blink-features=AutomationControlled",
                "--no-sandbox",
            ]
        }

        if self.user_data_dir:
            self.context = await self.playwright.chromium.launch_persistent_context(
                self.user_data_dir,
                **launch_args,
                viewport={"width": 1366, "height": 768},
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
            )
            pages = self.context.pages
            self.page = pages[0] if pages else await self.context.new_page()
        else:
            self.browser = await self.playwright.chromium.launch(**launch_args)
            self.context = await self.browser.new_context(
                viewport={"width": 1366, "height": 768},
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
            )
            self.page = await self.context.new_page()

        self._initialized = True
        print("✅ Navegador inicializado con perfil persistente.")

    async def close(self):
        if self.page:
            await self.page.close()
        if self.context:
            await self.context.close()
        if self.browser:
            await self.browser.close()
        if self.playwright:
            await self.playwright.stop()
        self._initialized = False

    async def _human_delay(self, min_sec=0.3, max_sec=1.5):
        await asyncio.sleep(random.uniform(min_sec, max_sec))

    async def goto(self, url: str):
        await self.page.goto(url, wait_until="domcontentloaded")
        await self._human_delay()
        return {"status": "success", "url": self.page.url, "title": await self.page.title()}

    async def click(self, selector: str):
        try:
            await self.page.click(selector, timeout=8000)
            await self._human_delay()
            return {"status": "success", "clicked": selector}
        except Exception as e:
            return {"status": "error", "message": str(e)}

    async def fill(self, selector: str, value: str):
        try:
            await self.page.fill(selector, value, timeout=8000)
            await self._human_delay()
            return {"status": "success", "filled": selector}
        except Exception as e:
            return {"status": "error", "message": str(e)}

    async def get_content(self, max_chars: int = 8000):
        try:
            title = await self.page.title()
            url = self.page.url
            text = await self.page.inner_text("body") if await self.page.query_selector("body") else ""
            return {
                "status": "success",
                "url": url,
                "title": title,
                "text_preview": text[:max_chars]
            }
        except Exception as e:
            return {"status": "error", "message": str(e)}

    async def screenshot(self, path: Optional[str] = None):
        if not path:
            path = f"screenshot_{int(asyncio.get_event_loop().time())}.png"
        await self.page.screenshot(path=path, full_page=False)
        return {"status": "success", "path": path}

    async def perform_action(self, action: Dict[str, Any]) -> Dict:
        action_type = action.get("action", "").lower()
        params = action.get("params", action)

        if action_type == "goto":
            return await self.goto(params.get("url"))
        elif action_type == "click":
            return await self.click(params.get("selector"))
        elif action_type == "fill":
            return await self.fill(params.get("selector"), params.get("value", ""))
        elif action_type == "get_content":
            return await self.get_content(params.get("max_chars", 8000))
        elif action_type == "screenshot":
            return await self.screenshot(params.get("path"))
        elif action_type == "wait":
            seconds = params.get("seconds", 1)
            await asyncio.sleep(seconds)
            return {"status": "success", "waited": seconds}
        else:
            return {"status": "error", "message": f"Acción no soportada: {action_type}"}