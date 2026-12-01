import io
from xml.sax.saxutils import escape
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4

def make_pdf(report, jpeg):
    out = io.BytesIO()
    styles = getSampleStyleSheet()
    story = [Paragraph("AI Quality Inspector | Prüfbericht", styles["Title"])]
    for label, key in [("Prüfnummer","id"),("Datum (UTC)","zeit_utc"),("Datei","datei"),("Modell","modell"),("Prüfkriterien","pruefkriterien")]:
        story.append(Paragraph(escape(label)+": "+escape(str(report.get(key,""))), styles["BodyText"]))
    photo = Image(io.BytesIO(jpeg))
    scale = min(420/photo.imageWidth, 220/photo.imageHeight)
    photo.drawWidth = photo.imageWidth*scale
    photo.drawHeight = photo.imageHeight*scale
    story.extend([Spacer(1,12),photo,Spacer(1,12),Paragraph("KI-Befund und Maßnahmen",styles["Heading2"])])
    for line in report["ki_befund"].splitlines():
        if line.strip():
            story.append(Paragraph(escape(line.replace("**","").replace("### ","")),styles["BodyText"]))
    story.extend([Spacer(1,12),Paragraph("Experimenteller KI-Befund. Manuelle Nachprüfung erforderlich. Keine Bauteilfreigabe.",styles["BodyText"])])
    SimpleDocTemplate(out,pagesize=A4).build(story)
    return out.getvalue()
