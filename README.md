# 🖊️ Generátor pokračování povídek

Jednoduchá aplikace pro automatické generování pokračování povídek pomocí Claude AI ve stylu Miloše Čermáka.

## 🌐 Online verze

**Vyzkoušejte aplikaci přímo v prohlížeči:** [https://povidka.streamlit.app](https://share.streamlit.io)

*(Po nasazení na Streamlit Cloud zde bude správný odkaz)*

## ✨ Vlastnosti

- Generování originálních pokračování povídek ve stylu Miloše Čermáka
- Nečekané a překvapivé konce
- Bohatý jazyk a živé popisy
- **Webové rozhraní (Streamlit)** - použitelné přímo v prohlížeči
- **CLI rozhraní** - pro terminál
- Možnost uložení a stažení vygenerovaných povídek

## 📋 Požadavky

- Python 3.7+
- Anthropic API klíč

## 🚀 Instalace

1. Naklonujte nebo stáhněte tento repozitář
2. Nainstalujte závislosti:

```bash
pip install -r requirements.txt
```

3. Nastavte API klíč:

**Varianta A - pomocí .env souboru:**
```bash
cp .env.example .env
# Upravte .env a vložte svůj API klíč
```

**Varianta B - pomocí environment proměnné:**
```bash
export ANTHROPIC_API_KEY='váš-api-klíč'
```

## 💡 Použití

### 🌐 Webové rozhraní (Streamlit)

**Lokální spuštění:**
```bash
streamlit run streamlit_app.py
```

Aplikace se otevře v prohlížeči na `http://localhost:8501`

**Online verze:**
Použijte nasazenou verzi na Streamlit Cloud (viz odkaz výše)

### 🖥️ CLI rozhraní

**Spuštění:**
```bash
python app.py
```

**Interaktivní režim:**
1. Zadejte začátek povídky (první větu nebo více vět)
2. Ukončete zadávání stisknutím Enter 2x
3. Počkejte na vygenerování pokračování
4. Vyberte, zda chcete povídku uložit do souboru

### Příklad

```bash
$ python app.py

============================================================
🖊️  Generátor pokračování povídek - ve stylu Miloše Čermáka
============================================================

Zadejte začátek povídky (první větu nebo několik vět):
(Pro ukončení zadávání stiskněte Enter 2x)
------------------------------------------------------------
Když se toho rána probudil, zjistil, že jeho kočka umí mluvit.


⏳ Generuji pokračování povídky...
(Toto může trvat několik sekund)

============================================================
📖 Vygenerovaná povídka:
============================================================

[zde se zobrazí vygenerovaná povídka]
```

## 🎨 Styl povídek

Aplikace generuje povídky inspirované stylem Miloše Čermáka:
- Délka přibližně 700 slov
- Zajímavá zápletka s jasným závěrem
- Nečekané a překvapivé zakončení
- Bez moralizování
- Bohatý jazyk a živé popisy
- Přirozené dialogy

## 📁 Struktura projektu

```
povidka/
├── streamlit_app.py        # Webová aplikace (Streamlit)
├── app.py                  # CLI aplikace
├── story_generator.py      # Modul pro generování povídek
├── requirements.txt        # Python závislosti
├── .env.example           # Vzorový soubor pro API klíč
├── .streamlit/            # Streamlit konfigurace
│   ├── config.toml        # Nastavení vzhledu
│   └── secrets.toml.example # Vzorový soubor pro API klíč
└── README.md              # Dokumentace
```

## 🔧 Moduly

### `story_generator.py`
Obsahuje funkci `generate_story(first_sentence)`, která:
- Přijímá začátek povídky jako vstup
- Volá Claude AI API s detailním promptem
- Vrací vygenerovanou povídku

### `streamlit_app.py`
Webová aplikace s moderním UI, která:
- Poskytuje interaktivní webové rozhraní
- Umožňuje víceřádkový vstup textu
- Zobrazuje vygenerované povídky v elegantním formátu
- Umožňuje stažení povídek jako TXT soubor
- Obsahuje příklady začátků povídek
- Může běžet lokálně nebo na Streamlit Cloud

### `app.py`
CLI aplikace, která:
- Získává vstup od uživatele v terminálu
- Volá generátor povídek
- Zobrazuje výsledek
- Umožňuje uložení do souboru

## 🤝 Model a API

Aplikace používá:
- **Model:** Claude 3.7 Sonnet (`claude-3-7-sonnet-20250219`)
- **Temperature:** 0.8 (pro kreativitu)
- **Max tokens:** 5000

## 📝 Příklady začátků povídek

- "Zaťukala na dveře a nahlédla dovnitř."
- "Sedli si ke stolu a číšník jim přinesl dvě piva."
- "Režisér řekl, že kamera běží, a poprosil kolegu, aby tlesknul."
- "Podíval se na hodinky, bylo půl druhé v noci a na zastávce stáli tři lidé."

## 🚢 Deployment na Streamlit Cloud

### Postup nasazení:

1. **Pushněte kód na GitHub**
   ```bash
   git push origin main
   ```

2. **Přejděte na [Streamlit Cloud](https://share.streamlit.io)**
   - Přihlaste se pomocí GitHub účtu

3. **Vytvořte novou aplikaci:**
   - Klikněte na "New app"
   - Vyberte váš repozitář: `miloscermak/povidka`
   - Main file path: `streamlit_app.py`
   - Klikněte na "Advanced settings"

4. **Nastavte Secrets (API klíč):**
   V sekci "Secrets" vložte:
   ```toml
   ANTHROPIC_API_KEY = "váš-api-klíč"
   ```

5. **Deploy:**
   - Klikněte na "Deploy"
   - Aplikace se během 2-3 minut nasadí

6. **Sdílejte:**
   - Získáte URL ve tvaru: `https://username-povidka-streamlit-app-xxx.streamlit.app`
   - Tuto URL můžete sdílet s kýmkoliv

### Poznámky k deploymentu:

- ✅ Streamlit Cloud je **zdarma** pro veřejné projekty
- ✅ Automaticky se aktualizuje při každém push do GitHub
- ✅ Podpora pro secrets (API klíče)
- ⚠️ Spí po 7 dnech nečinnosti (probudí se při první návštěvě)
- ⚠️ Omezené zdroje (ale pro tuto aplikaci dostačující)

## ⚠️ Důležité poznámky

- Ujistěte se, že máte platný Anthropic API klíč
- Generování jedné povídky může trvat 10-30 sekund
- Za použití API se účtují poplatky podle Anthropic ceníku
- Vygenerované povídky jsou originální díla AI

## 🐛 Řešení problémů

### "ANTHROPIC_API_KEY není nastaven"
Ujistěte se, že jste nastavili API klíč pomocí .env souboru nebo environment proměnné.

### "Error generating story"
Zkontrolujte:
- Platnost API klíče
- Připojení k internetu
- Dostupnost Anthropic API

## 📄 Licence

Tento projekt je poskytován "tak jak je" pro vzdělávací a osobní účely.

## 👨‍💻 Autor

Vytvořeno s pomocí Claude AI
