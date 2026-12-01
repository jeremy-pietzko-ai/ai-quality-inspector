# AI Quality Inspector

Experimenteller KI-Demonstrator für industrielle Sichtprüfung. Verbindet Erfahrungen in der Qualitätssicherung mit multimodalen KI-Modellen. Quellcode KI-gestützt erstellt.

## Entwicklungsstand
V0.3: Bild-Upload, KI-Befund, Maßnahmenempfehlung, JSON- und PDF-Prüfbericht. Streamlit-Webanwendung mit OpenRouter-Anbindung. Der Betreiber berichtet drei erfolgreiche Bildanalysen, darunter zwei beschädigte Rohre mit automatisch geladenem API-Schlüssel. Dies sind Funktionstests, keine Messung der Erkennungsgenauigkeit. PDF und neue Schutzmaßnahmen müssen noch im Deployment getestet werden.

## Architektur
Streamlit → Bildaufbereitung (Pillow) → OpenRouter Free Models Router → KI-Befund → JSON/PDF (ReportLab).

## Lokal starten
Python 3.10+ installieren:
```bash
pip install -r requirements.txt
streamlit run app.py
```
Eigenen OpenRouter-Schlüssel eingeben oder OPENROUTER_API_KEY als Umgebungsvariable bzw. Streamlit Secret setzen. Keine Schlüssel veröffentlichen.

## Kosten und Schutz
Fest vorgegebener kostenloser Modellrouter. Maximal 20 Analyseversuche in 24 Stunden pro laufender App-Instanz, mindestens 10 Sekunden Abstand. Das gemeinsame Limit liegt im Arbeitsspeicher und wird bei Neustarts zurückgesetzt; es ist keine dauerhafte Zugriffskontrolle. Anbieterlimits gelten zusätzlich. Kostenlose Modelle können ausfallen oder überlastet sein.

## Grenzen
Keine validierte Fehlererkennung, Messung oder Bauteilfreigabe. Nur freigegebene Testbilder verwenden; Bilder werden an externe KI-Dienste übertragen. PDF enthält ein für die Analyse verkleinertes Bild, kein unverändertes Original.

## Nächste Schritte
- PDF und Nutzungsbegrenzung im Deployment testen.
- Mindestens zehn Bilder mit bekannten Referenzbefunden prüfen, darunter fehlerfreie Teile.
- Fehlalarme, übersehene Schäden und Unsicherheiten dokumentieren.
- Bewerbungsdemo und Dokumentation finalisieren.
