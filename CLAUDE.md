# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## O projektu

Generátor pokračování povídek ve stylu Miloše Čermáka. Dvě rozhraní (CLI a web) sdílejí společný generovací modul, který volá Anthropic API (Claude Opus 4.6).

## Spuštění

```bash
# Webová aplikace (Streamlit)
streamlit run streamlit_app.py

# CLI aplikace
python app.py

# Instalace závislostí
pip install -r requirements.txt
```

## Architektura

```
app.py (CLI)  ──┐
                 ├──► story_generator.py ──► Anthropic API (Claude Opus 4.6)
streamlit_app.py ┘    generate_story()        model: claude-opus-4-6
(Web UI)                                      temp: 0.8, max_tokens: 5000
```

- `story_generator.py` – jádro aplikace. Obsahuje `generate_story(first_sentence)`, která sestaví XML prompt s příkladem a stylovými pokyny, zavolá API a vrátí text povídky.
- `streamlit_app.py` – webové UI se session state (`generated_story`, `input_text`, `example`), vlastním CSS a možností stáhnout výstup jako TXT.
- `app.py` – CLI rozhraní s víceřádkovým vstupem (2x Enter = konec) a uložením do souboru.

## API klíč

`ANTHROPIC_API_KEY` se načítá z:
1. `.env` souboru (přes `load_dotenv()`) – lokální vývoj
2. Streamlit Secrets – produkce na Streamlit Cloud

## Deployment

Streamlit Cloud, automatický deploy z GitHubu. API klíč se nastavuje v Settings → Secrets. Viz `DEPLOYMENT.md`.

## Co NEDĚLAT

- Neměň `.env.example` bez konzultace
- Neměň deployment konfiguraci (`.streamlit/config.toml`) bez důvodu
- Neměň prompt v `story_generator.py` bez konzultace – je pečlivě vyladěný na styl a kvalitu výstupu
