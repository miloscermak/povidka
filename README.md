# 🖊️ Generátor pokračování povídek

Jednoduchá aplikace pro automatické generování pokračování povídek pomocí Claude AI ve stylu Miloše Čermáka.

## ✨ Vlastnosti

- Generování originálních pokračování povídek ve stylu Miloše Čermáka
- Nečekané a překvapivé konce
- Bohatý jazyk a živé popisy
- Interaktivní CLI rozhraní
- Možnost uložení vygenerovaných povídek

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

### Základní spuštění

```bash
python app.py
```

### Interaktivní režim

Po spuštění aplikace:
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
├── app.py                  # Hlavní CLI aplikace
├── story_generator.py      # Modul pro generování povídek
├── requirements.txt        # Python závislosti
├── .env.example           # Vzorový soubor pro API klíč
└── README.md              # Dokumentace
```

## 🔧 Moduly

### `story_generator.py`
Obsahuje funkci `generate_story(first_sentence)`, která:
- Přijímá začátek povídky jako vstup
- Volá Claude AI API s detailním promptem
- Vrací vygenerovanou povídku

### `app.py`
CLI aplikace, která:
- Získává vstup od uživatele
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
