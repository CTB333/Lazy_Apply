from docx import Document as Doc
from docx.document import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.shared import Pt
from docx.oxml.shared import OxmlElement
from docx.oxml.ns import qn

from ..models.project import get_projects, Project

import os


def font_run(run):
    run.font.name = "Arial"


def bold_run(run):
    run.bold = True
    font_run(run)


def regular_run(run):
    run.bold = False
    font_run(run)


def size_one_run(run):
    run.font.size = Pt(14)


def size_two_run(run):
    run.font.size = Pt(12)


def regular_line_space(para):
    para.paragraph_format.line_spacing = 1
    para.paragraph_format.space_after = 0


def add_horizontal_line(paragraph):
    p = paragraph._p  # p is the <w:p> XML element
    pPr = p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    pPr.insert_element_before(
        pBdr,
        "w:shd",
        "w:tabs",
        "w:suppressAutoHyphens",
        "w:kinsoku",
        "w:wordWrap",
        "w:overflowPunct",
        "w:topLinePunct",
        "w:autoSpaceDE",
        "w:autoSpaceDN",
        "w:bidi",
        "w:adjustRightInd",
        "w:snapToGrid",
        "w:spacing",
        "w:ind",
        "w:contextualSpacing",
        "w:mirrorIndents",
        "w:suppressOverlap",
        "w:jc",
        "w:textDirection",
        "w:textAlignment",
        "w:textboxTightWrap",
        "w:outlineLvl",
        "w:divId",
        "w:cnfStyle",
        "w:rPr",
        "w:sectPr",
        "w:pPrChange",
    )
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "2")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "auto")
    pBdr.append(bottom)


def _format_text(para, size, weight):
    regular_line_space(para)
    for run in para.runs:
        if size == 1:
            size_one_run(run)
        if size == 2:
            size_two_run(run)

        if weight == 1:
            regular_run(run)
        if weight == 2:
            bold_run(run)


def add_paragraph(doc, text, size=1, weight=1):
    para = doc.add_paragraph(text)
    _format_text(para, size, weight)
    return para


def add_run(para, text, size=1, weight=1):
    para.add_run(text)
    _format_text(para, size, weight)


def add_list_item(doc, text, size=1, weight=1):
    para = doc.add_paragraph("", style="List Bullet")
    add_run(para, text, size, weight)
    return para


def create_list(doc: Document, info=[[""], [""]]):
    table = create_table(doc)

    for index in range(len(info)):
        info_arr = info[index]
        cell = table.rows[0].cells[index]
        for info_index in range(len(info_arr)):
            text = info_arr[info_index]

            if info_index < len(cell.paragraphs):
                cell.paragraphs[info_index].style = "List Bullet"
                add_run(cell.paragraphs[info_index], text, size=2)
            else:
                add_list_item(cell, text, size=2)

    return table


def create_table(
    doc: Document,
    info=[["", ""]],
):
    table = doc.add_table(rows=1, cols=len(info[0]))
    for index in range(len(info)):
        if index > 0:
            table.add_row()
        cells = table.rows[index].cells
        collection = info[index]

        # print(f"\n{collection}\n")
        for cell_index in range(len(collection)):
            text = collection[cell_index]
            cell = cells[cell_index]
            para = cell.paragraphs[0]

            run = para.add_run(text)
            size_two_run(run)
            regular_line_space(para)

    return table


def create_header(doc, name, info):
    hdr = create_table(doc, [[name, info]])

    # hdr = doc.add_table(rows=1, cols=2)
    hdr_cells = hdr.rows[0].cells

    name_para = hdr_cells[0].paragraphs[0]
    info_para = hdr_cells[1].paragraphs[0]
    info_para.alignment = 2

    for run in name_para.runs:
        bold_run(run)
        size_one_run(run)


def create_title(doc, title, underline=True):
    title_para = add_paragraph(doc, title, size=2, weight=2)
    if underline:
        add_horizontal_line(title_para)


def create_project(doc, project: Project):
    para = add_paragraph(doc, f"{project.name} - {project.desc}", size=2)
    for bullet in project.bullets:
        add_list_item(doc, bullet, size=2)


def write_resume():
    intro = "Results-driven Software Engineer with a proven track record in software design, implementation, and team leadership. Specialized in creating captivating user experiences through front-end technologies while demonstrating proficiency in back-end system architecture design and implementation. Passionate about integrating cutting-edge technologies to enhance workflow efficiency. Eager to contribute expertise and leadership to a dynamic team during a 2024 Spring/Summer/Fall CO-OP opportunity."
    intro_items = [
        [
            "Versatile UI designer creating engaging elements",
            "Extensive background in crafting algorithms for mathematical computations",
            "Advocate for non-nesting to produce clean and readable code",
        ],
        [
            "Proficient in advanced software system design patterns",
            "Effective communicator and presenter with a thoughtful approach",
        ],
    ]
    education = "Rochester Institute of Technology, September 2021 - May 2026, Software Engineering Major, GPA 3.54"

    all_projects = get_projects()

    doc: Document = Doc()

    create_header(doc, "Colin Tondreau", "LinkedIn\nEmailz")

    add_paragraph(doc, intro.strip(), size=2)

    create_list(doc, intro_items)

    create_title(doc, "Education")
    add_paragraph(doc, education, size=2)

    create_title(doc, "Projects")

    for project in all_projects:
        create_project(doc, project)

    # add_paragraph(doc, "PKP", size=2)

    doc.save("resumes/test.docx")
    os.system("open resumes/test.docx")


def main():
    write_resume()
    pass


if __name__ == "__main__":
    main()
