# -*- coding: utf-8 -*-
"""
ATS uyumlu CV uretici.

Kurallar: tek sutun, tablo/metin kutusu/ustbilgi/altbilgi/gorsel yok,
standart yazi tipi, standart bolum basliklari, duz yazilmis baglantilar.

Kullanim:  python cv/build_cv.py
Cikti:     public/Tuna_Parlak_CV_TR.docx ve _EN.docx
"""
import datetime
import os
import sys

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cv_content import CONTACT, EN, TR  # noqa: E402

FONT = "Calibri"
BLACK = RGBColor(0, 0, 0)


def setup(document, lang):
    style = document.styles["Normal"]
    style.font.name = FONT
    style.font.size = Pt(10)
    style.font.color.rgb = BLACK
    # Turkce karakterlerin dogru yazi tipiyle cizilmesi icin
    style.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    style.element.rPr.rFonts.set(qn("w:cs"), FONT)
    style.paragraph_format.space_after = Pt(2)
    style.paragraph_format.space_before = Pt(0)
    style.paragraph_format.line_spacing = 0.95

    for section in document.sections:
        section.top_margin = section.bottom_margin = Pt(26)
        section.left_margin = section.right_margin = Pt(40)


def para(document, text="", size=10, bold=False, space_before=0, space_after=2,
         align=None, color=BLACK):
    p = document.add_paragraph()
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    if align is not None:
        p.alignment = align
    if text:
        run = p.add_run(text)
        run.bold = bold
        run.font.size = Pt(size)
        run.font.name = FONT
        run.font.color.rgb = color
    return p


def styled_run(paragraph, text, size, bold=False):
    run = paragraph.add_run(text)
    run.bold = bold
    run.font.size = Pt(size)
    run.font.name = FONT
    run.font.color.rgb = BLACK
    return run


def add_hyperlink(paragraph, text, url, size):
    """Clickable link whose visible text is the plain address, so ATS still reads it."""
    rid = paragraph.part.relate_to(url, RT.HYPERLINK, is_external=True)
    link = paragraph._p.makeelement(qn("w:hyperlink"), {qn("r:id"): rid})
    run = styled_run(paragraph, text, size)
    link.append(run._r)  # moves the run inside the hyperlink element
    paragraph._p.append(link)


def heading(document, text):
    """Standart, buyuk harfli bolum basligi; ATS bunlari bolum siniri sayar."""
    p = para(document, text, size=10.5, bold=True, space_before=6, space_after=2)
    border = p._p.get_or_add_pPr()
    bottom = border.makeelement(qn("w:pBdr"), {})
    line = bottom.makeelement(qn("w:bottom"), {
        qn("w:val"): "single", qn("w:sz"): "6",
        qn("w:space"): "1", qn("w:color"): "888888",
    })
    bottom.append(line)
    border.append(bottom)
    return p


def entry(document, left, right):
    """Tek satirda baslik ve tarih; tablo yerine sag sekme kullanilir."""
    p = document.add_paragraph()
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(0)
    tab_stops = p.paragraph_format.tab_stops
    tab_stops.add_tab_stop(Pt(527), 2)  # 2 = WD_TAB_ALIGNMENT.RIGHT
    run = p.add_run(left)
    run.bold = True
    run.font.size = Pt(10)
    run.font.name = FONT
    date_run = p.add_run("\t" + right)
    date_run.font.size = Pt(9.5)
    date_run.font.name = FONT
    return p


def bullets(document, items):
    for item in items:
        p = document.add_paragraph(style="List Bullet")
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.left_indent = Pt(13)
        run = p.add_run(item)
        run.font.size = Pt(10)
        run.font.name = FONT


def set_metadata(doc, data):
    """The Word file is downloadable, so replace python-docx's template metadata."""
    now = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0, tzinfo=None)
    cp = doc.core_properties
    cp.author = cp.last_modified_by = "Tuna Parlak"
    cp.title = "Tuna Parlak - " + ("Özgeçmiş" if data["lang"].startswith("tr") else "CV")
    cp.comments = ""
    cp.created = cp.modified = now
    cp.revision = 1
    pkg = doc.part.package
    for rid, rel in list(pkg.rels.items()):
        if rel.reltype.endswith("/thumbnail"):  # blank template preview
            del pkg.rels[rid]


def build(data, out_path):
    doc = Document()
    setup(doc, data["lang"])

    # Fotograf varsa metin akisinin icinde, ortali ve satir ici olarak eklenir;
    # kayan/cerceveli gorseller ATS ayristiricilarini bozabiliyor.
    photo = data.get("photo")
    if photo:
        photo_path = photo if os.path.isabs(photo) else os.path.join(
            os.path.dirname(os.path.dirname(os.path.abspath(__file__))), photo)
        if os.path.exists(photo_path):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_after = Pt(2)
            p.add_run().add_picture(photo_path, height=Cm(2.6))

    # Basliksiz iletisim blogu: ustbilgi degil, govde metni (ATS ustbilgiyi okuyamaz)
    para(doc, CONTACT["name"], size=18, bold=True, space_after=1,
         align=WD_ALIGN_PARAGRAPH.CENTER)
    para(doc, data["title"], size=11, space_after=2,
         align=WD_ALIGN_PARAGRAPH.CENTER)
    para(doc, f"{CONTACT['email']} | {CONTACT['phone']} | {data['location']}",
         size=10, space_after=1, align=WD_ALIGN_PARAGRAPH.CENTER)
    links = para(doc, size=10, space_after=2, align=WD_ALIGN_PARAGRAPH.CENTER)
    for i, address in enumerate(CONTACT["links"]):
        if i:
            styled_run(links, " | ", 10)
        add_hyperlink(links, address, f"https://{address}", 10)

    s = data["sections"]

    heading(doc, s["summary"])
    para(doc, data["summary"])

    heading(doc, s["skills"])
    skill_rows = list(data["skills"]) + [(
        s["languages"].capitalize().replace("\u0307", ""),
        ", ".join(f"{name} ({level})" for name, level in data["languages"]),
    )]
    for label, value in skill_rows:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(1)
        run = p.add_run(f"{label}: ")
        run.bold = True
        run.font.size = Pt(10)
        run.font.name = FONT
        run2 = p.add_run(value)
        run2.font.size = Pt(10)
        run2.font.name = FONT

    heading(doc, s["experience"])
    for job in data["experience"]:
        entry(doc, job["role"], job["date"])
        para(doc, f"{job['org']} – {job['place']}", size=9.5, space_after=1)
        bullets(doc, job["bullets"])

    heading(doc, s["projects"])
    for project in data["projects"]:
        entry(doc, project["title"], "")
        para(doc, project["tech"], size=9.5, space_after=1)
        bullets(doc, project["bullets"])

    heading(doc, s["education"])
    for program, school, place, date in data["education"]:
        # Tek satir: "Program – Okul, Sehir" solda, tarih sagda
        entry(doc, f"{program} – {school}, {place}", date)

    set_metadata(doc, data)
    doc.save(out_path)
    print("yazildi:", out_path)


if __name__ == "__main__":
    # The site serves the Word files for download, so they live in public/.
    public = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "public")
    build(TR, os.path.join(public, "Tuna_Parlak_CV_TR.docx"))
    build(EN, os.path.join(public, "Tuna_Parlak_CV_EN.docx"))
