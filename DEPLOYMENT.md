# 🚢 Návod na nasazení aplikace na Streamlit Cloud

## Rychlý start (5 minut)

### 1️⃣ Připravte GitHub repozitář

Ujistěte se, že máte tyto soubory v repozitáři:
- ✅ `streamlit_app.py` - hlavní aplikace
- ✅ `story_generator.py` - generátor povídek
- ✅ `requirements.txt` - závislosti
- ✅ `.streamlit/config.toml` - konfigurace

```bash
git push origin main
```

### 2️⃣ Přihlaste se na Streamlit Cloud

1. Jděte na: **https://share.streamlit.io**
2. Klikněte na "Sign in with GitHub"
3. Autorizujte Streamlit přístup k vašemu GitHub účtu

### 3️⃣ Vytvořte novou aplikaci

1. Klikněte na tlačítko **"New app"** (pravý horní roh)

2. Vyplňte formulář:
   - **Repository:** `miloscermak/povidka`
   - **Branch:** `main` (nebo název vaší hlavní větve)
   - **Main file path:** `streamlit_app.py`

3. Klikněte na **"Advanced settings..."**

### 4️⃣ Nastavte API klíč (Secrets)

V sekci **"Secrets"** vložte:

```toml
ANTHROPIC_API_KEY = "sk-ant-api03-xxx-your-key-here-xxx"
```

⚠️ **Důležité:**
- Nahraďte hodnotu vaším skutečným API klíčem z Anthropic
- API klíč získáte na: https://console.anthropic.com/
- Formát musí být přesně jako výše (TOML formát)

### 5️⃣ Nasaďte aplikaci

1. Klikněte na tlačítko **"Deploy!"**
2. Počkejte 2-3 minuty na dokončení buildu
3. Aplikace se automaticky otevře v novém okně

### 6️⃣ Sdílejte URL

Po úspěšném nasazení získáte URL ve tvaru:
```
https://your-username-povidka-streamlit-app-xyz123.streamlit.app
```

Tuto URL můžete sdílet s kýmkoliv!

---

## 🔧 Pokročilé nastavení

### Změna názvu aplikace

1. Jděte do nastavení aplikace (Settings)
2. Změňte "App name"
3. URL se automaticky aktualizuje

### Aktualizace aplikace

Jakmile pushněte změny na GitHub, aplikace se **automaticky aktualizuje** během několika minut.

```bash
git add .
git commit -m "Aktualizace aplikace"
git push origin main
```

### Monitoring

V dashboardu Streamlit Cloud můžete sledovat:
- 📊 Počet návštěvníků
- 🔄 Status aplikace (running/sleeping)
- 📝 Logy aplikace
- ⚙️ Nastavení

### Uspávání aplikace

- Aplikace **usne po 7 dnech** nečinnosti
- Při první návštěvě se **automaticky probudí** (trvá ~30 sekund)
- Pro udržení aplikace aktivní ji stačí pravidelně navštěvovat

---

## ❓ Řešení problémů

### "Failed to build app"

**Příčina:** Chyba v `requirements.txt` nebo Python kódu

**Řešení:**
1. Zkontrolujte logy v Streamlit Cloud
2. Ověřte, že `requirements.txt` obsahuje všechny závislosti
3. Otestujte aplikaci lokálně: `streamlit run streamlit_app.py`

### "ModuleNotFoundError"

**Příčina:** Chybí závislost v `requirements.txt`

**Řešení:**
Přidejte chybějící balíček do `requirements.txt`:
```
anthropic>=0.39.0
streamlit>=1.28.0
python-dotenv>=1.0.0
```

### "API Key not found"

**Příčina:** API klíč není správně nastaven v Secrets

**Řešení:**
1. Jděte do Settings → Secrets
2. Ověřte formát (TOML):
   ```toml
   ANTHROPIC_API_KEY = "váš-klíč"
   ```
3. Uložte a restartujte aplikaci

### "Rate limit exceeded"

**Příčina:** Překročen limit API volání

**Řešení:**
- Zkontrolujte kredit na Anthropic účtu
- Případně implementujte rate limiting v aplikaci

---

## 💰 Náklady

### Streamlit Cloud
- ✅ **ZDARMA** pro veřejné projekty
- ✅ Neomezený počet aplikací
- ✅ Neomezený počet návštěvníků

### Anthropic API
- ⚠️ **Placené** podle použití
- Claude 3.7 Sonnet: ~$3 za 1M input tokenů
- Jedna povídka: ~$0.01-0.03
- Viz: https://www.anthropic.com/pricing

---

## 🔒 Bezpečnost

### Secrets
- ✅ Secrets jsou šifrované
- ✅ Nejsou viditelné v kódu ani logech
- ✅ Přístup má pouze vaše aplikace

### Doporučení
- ❌ Nikdy necommitujte API klíče do Gitu
- ✅ Používejte `.gitignore` pro `.env` a `secrets.toml`
- ✅ Pravidelně rotujte API klíče

---

## 📚 Další zdroje

- [Streamlit dokumentace](https://docs.streamlit.io/)
- [Streamlit Cloud dokumentace](https://docs.streamlit.io/streamlit-community-cloud)
- [Anthropic dokumentace](https://docs.anthropic.com/)
- [GitHub repozitář](https://github.com/miloscermak/povidka)

---

## ✅ Checklist před deploymentem

- [ ] Kód je na GitHubu
- [ ] `requirements.txt` obsahuje všechny závislosti
- [ ] Aplikace funguje lokálně (`streamlit run streamlit_app.py`)
- [ ] Máte Anthropic API klíč
- [ ] Přihlásili jste se na Streamlit Cloud
- [ ] Nastavili jste Secrets (API klíč)
- [ ] Kliknuli jste na Deploy

---

**Potřebujete pomoc?** Otevřete issue na GitHubu nebo kontaktujte podporu Streamlit.
