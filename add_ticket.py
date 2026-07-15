import fitz  # PyMuPDF
import random

def add_ticket_elements(input_pdf, output_pdf, output_image=None):
    # PDF öffnen
    doc = fitz.open(input_pdf)
    page = doc[0]  # Erste Seite auswählen

    # Maße der Seite ermitteln
    width, height = page.rect.width, page.rect.height

    # 1. Gestrichelte Trennlinie zeichnen (ca. 60 Pixel über dem unteren Rand)
    y_line = height - 60
    p1 = fitz.Point(30, y_line)
    p2 = fitz.Point(width - 30, y_line)

    # Zeichnet eine gestrichelte schwarze Linie
    page.draw_line(p1, p2, color=(0, 0, 0), width=1.5, dashes="[4 4] 0")

    # 2. Individuelle 9-stellige Ticketnummer generieren (Format: XXX-XXX-XXX)
    ticket_num = "".join([str(random.randint(0, 9)) for _ in range(9)])
    ticket_str = f"Ticket-Nr: {ticket_num[:3]}-{ticket_num[3:6]}-{ticket_num[6:]}"

    # Text unter der Linie platzieren
    text_pos = fitz.Point(30, height - 30)
    page.insert_text(text_pos, ticket_str, fontsize=12, color=(0, 0, 0))

    # Speichern unter neuem Namen
    doc.save(output_pdf)

    # "um bild schärfer zu machen" - Render a high-resolution sharp image of the modified PDF page
    if output_image:
        # 300 DPI is approximately a zoom factor of 4.167 (300 / 72)
        # Using a zoom factor of 4 to generate a very sharp and high-quality image
        zoom = 4
        mat = fitz.Matrix(zoom, zoom)
        pix = page.get_pixmap(matrix=mat)
        pix.save(output_image)
        print(f"Scharfes Bild erfolgreich gespeichert als '{output_image}'")

    doc.close()
    print(f"Erfolgreich! Gespeichert als '{output_pdf}' mit Ticket-Nummer: {ticket_str}")

if __name__ == "__main__":
    add_ticket_elements(
        "260926_MOVE_Logos.pdf",
        "260926_MOVE_mit_Ticket.pdf",
        "260926_MOVE_mit_Ticket_sharp.png"
    )
