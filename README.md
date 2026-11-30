# AI Quality Inspector

Experimenteller KI-gestützter Demonstrator für die industrielle Sichtprüfung. Ziel ist die Verbindung von Qualitätssicherung und multimodalen KI-Modellen.

## Entwicklungsstand
V0.1: Quellcode für Bild-Upload, KI-Befund und JSON-Prüfbericht. Die Anwendung wurde KI-gestützt erstellt. Ein erfolgreicher End-to-End-Test und eine öffentliche Demo stehen noch aus.

## Lokal starten
Python 3.10+ installieren, Repository herunterladen und im Projektordner ausführen:

```bash
pip install -r requirements.txt
streamlit run app.py
```

In der Seitenleiste einen eigenen OpenRouter-API-Schlüssel und eine aktuell verfügbare, bildfähige Modell-ID eingeben. Je nach Modell können Kosten entstehen. Keine Schlüssel im Repository speichern.

## Grenzen
Keine validierte industrielle Fehlererkennung, keine Messung, keine automatische Freigabe. KI-Befunde können falsch sein. Nur freigegebene Testbilder verwenden; bei der Analyse werden Bilder an externe KI-Dienste übertragen.

## Nächste Schritte
- Testbilder mit bekannten Fehlern und fehlerfreien Teilen auswählen.
- Befunde gegen Referenzbewertungen prüfen und Fehlalarme dokumentieren.
- Bedienbarkeit und Fehlerbehandlung testen.
- Öffentliche Demo bereitstellen.
