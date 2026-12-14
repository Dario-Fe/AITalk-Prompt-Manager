<div align="center">

<img src="assets/icon-128x128.png" alt="PromptUp logo" width="96" height="96">

# PromptUp

### Prompt Manager

Gestisci, organizza e copia i tuoi prompt per le chat AI — in un attimo.

[🚀 Prova l'app](https://github.com/Dario-Fe/AITalk-Prompt-Manager) · [📦 Segnala un problema](https://github.com/Dario-Fe/AITalk-Prompt-Manager/issues)

![Static HTML](https://img.shields.io/badge/stack-HTML%20%C2%B7%20CSS%20%C2%B7%20JS-8b5cf6?style=flat-square)
![PWA](https://img.shields.io/badge/PWA-installabile-a855f7?style=flat-square)
![Offline](https://img.shields.io/badge/offline-sì-10b981?style=flat-square)
![Privacy](https://img.shields.io/badge/privacy-100%25%20locale-f59e0b?style=flat-square)
![License](https://img.shields.io/badge/progetto-indipendente-ef4444?style=flat-square)

</div>

---

## ✨ Caratteristiche

| | Funzione | Dettagli |
|:-:|---|---|
| 📁 | **Cartelle** | Organizza i prompt per argomento o modello AI |
| 🔍 | **Ricerca istantanea** | Filtra per titolo e contenuto mentre scrivi |
| 📋 | **Copia rapida** | Un click e il prompt è nella clipboard |
| 💾 | **Backup** | Esporta e importa tutti i dati in JSON |
| ⌨️ | **Scorciatoie** | `Ctrl+N` nuovo prompt · `Esc` chiude le finestre |
| 📱 | **PWA** | Installabile come app nativa, funziona offline |

## 🔒 Privacy prima di tutto

> **Progetto indipendente — senza pubblicità e senza profilazione.**

Tutti i dati sono salvati **esclusivamente nel browser del tuo dispositivo** (localStorage):

- ❌ Nessun server
- ❌ Nessun database
- ❌ Nessun tracciamento

> [!WARNING]
> Poiché i dati risiedono solo nel browser:
> - **non si sincronizzano** tra dispositivi o browser diversi;
> - cancellando i dati di navigazione **si perdono i prompt salvati**.
>
> Usa regolarmente **📤 Backup → Esporta Dati** per conservare una copia JSON, e **📥 Importa Dati** per ripristinarla o trasferirla.

## 🚀 Uso

### Online
Visita la versione ospitata su Netlify *(link in arrivo dopo il deploy)* e installa l'app: compare l'icona di installazione nella barra del browser, oppure "Aggiungi alla schermata Home" su mobile.

### In locale

```bash
git clone https://github.com/Dario-Fe/AITalk-Prompt-Manager.git
cd AITalk-Prompt-Manager
# apri index.html nel browser — nessun build, nessuna dipendenza
```

## 🛠️ Sviluppo

Nessuna dipendenza, nessun build: modifica `index.html` e ricarica la pagina.

| File | Ruolo |
|---|---|
| `index.html` | Tutta l'app (HTML + CSS + JS) |
| `manifest.json` | Manifest PWA (nome, icone, tema) |
| `sw.js` | Service worker per la modalità offline |

**Deploy su Netlify:** collega il repository → build command vuoto → publish directory: root del progetto. Fatto. ✅

## 👤 Autore

Feito con ❤️ da **Dario Ferrero**

[![GitHub](https://img.shields.io/badge/GitHub-Dario--Fe-181717?style=flat-square&logo=github)](https://github.com/Dario-Fe)
