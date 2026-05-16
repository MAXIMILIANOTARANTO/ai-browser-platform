# AI Browser Platform - Plataforma Digital de Navegador Code-Driven

**Objetivo**: Crear una plataforma que funcione como un navegador completo (estilo Internet Explorer/Chrome), controlada 100% por código por el modelo IA Grok. La web la percibe como un usuario humano legítimo gracias a perfiles persistentes y técnicas stealth.

Esta plataforma permite que Grok navegue e interactúe con cualquier sitio web (Google Colab, webs de modelos IA, formularios, etc.) generando acciones JSON o código.

## Características principales
- Control total vía JSON actions (goto, click, fill, screenshot, etc.).
- Persistent user profile (hereda logins reales hechos por humano).
- Stealth y comportamiento humano (delays, perfiles reales).
- Bucle agente: Observe → Generar acción → Ejecutar → Repetir.
- Backend FastAPI + Frontend Streamlit opcional.
- Fácil integración con habilidades como google-colab-execution y full-web-interaction.
- Totalmente local y controlado por ti.

## Instalación rápida

```bash
cd ai-browser-platform
python -m venv venv
source venv/bin/activate
pip install fastapi uvicorn playwright streamlit
playwright install chromium
```

## Uso rápido

1. **Configura tu perfil persistente** (importante para parecer humano):
   - Ejecuta una vez con headed browser para hacer logins reales.
   - El perfil se guarda en `./user_profile`.

2. **Inicia el backend**:
   ```bash
   uvicorn main:app --reload --port 8000
   ```

3. **Inicia el frontend**:
   ```bash
   streamlit run streamlit_app.py
   ```

4. **Usa con Grok**:
   Activa full-web-interaction y envía acciones JSON al endpoint.

## Estructura
- browser_controller.py
- main.py (FastAPI)
- streamlit_app.py
- README.md

Creado con autorización total. Listo para ejecutar como herramienta.