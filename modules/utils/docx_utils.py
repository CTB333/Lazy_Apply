from docx import Document as Doc
from docx.document import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.shared import Pt, Cm
from docx.oxml.shared import OxmlElement
from docx.oxml.ns import qn

from ..models.project import get_projects, Project

import os
import re

SKILLS = [
    "AI",
    "Node",
    "NodeJS",
    "Node.JS",
    "Socket.IO",
    "Typescript",
    "Javascript",
    "Java",
    "Python",
    "Agile",
    "Trello",
    "SQL",
    "Mediator",
    "Factory",
    "Command",
    "CLI",
    "ChatGPT",
    "UI",
    "UX",
    "Software",
    "Engineer",
    "Design",
    "Leadership",
    "Spring",
    "Summer",
    "Fall",
    "architecture",
    "patterns",
    "system",
    "communicator",
    "algorithms",
]


def separate_string(text: str):
    words = re.findall(r"\b\w+\b|[.,;!?\/-]", text)
    return words


def is_punctuation_only(input_string):
    return re.fullmatch(r"[.,;!?/\-]+", input_string) is not None


def is_hyphen(input_string):
    return re.fullmatch(r"[\/-]+", input_string) is not None


def font_run(run):
    run.font.name = "Arial"


def bold_run(run):
    run.bold = True
    font_run(run)


def regular_run(run):
    run.bold = False
    font_run(run)


def size_one_run(run):
    run.font.size = Pt(13)


def size_two_run(run):
    run.font.size = Pt(12)


def resize_doc(doc):
    sections = doc.sections
    for section in sections:
        section.top_margin = Cm(1.25)
        section.bottom_margin = Cm(1.25)
        section.left_margin = Cm(1.25)
        section.right_margin = Cm(1.25)


def regular_line_space(para):
    para.paragraph_format.line_spacing = 1
    para.paragraph_format.space_after = 0


def bold_key_words(para, text: str, keywords=SKILLS):
    separated = separate_string(text)

    unique_bold = set()

    keywords_lower = [word.lower() for word in keywords]

    # para = doc.add_paragraph("")

    for index in range(len(separated)):
        word = separated[index]
        next_word = ""
        keyword_match = False
        spacing = " "

        if index < len(separated) - 1:
            next_word = separated[index + 1]

        if next_word.lower() == "js" or next_word.lower() == "io":
            spacing = ""

        if is_punctuation_only(next_word):
            spacing = ""

        if is_hyphen(word):
            spacing = ""

        for keyword in keywords_lower:
            if word in unique_bold:
                break
            if word.lower() in keyword and len(word) == len(keyword):
                keyword_match = True
                break

        run = para.add_run(word + spacing)

        if keyword_match:
            bold_run(run)
            size_one_run(run)
            unique_bold.add(word)
        else:
            size_two_run(run)
            regular_run(run)

    regular_line_space(para)
    # _format_text(para, size, weight=None)

    return para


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


def create_list(doc: Document, info=[["", ""], ["", ""]]):
    table = doc.add_table(rows=1, cols=len(info))

    for index in range(len(info)):
        info_arr = info[index]
        cell = table.rows[0].cells[index]
        for info_index in range(len(info_arr)):
            text = info_arr[info_index]

            if info_index < len(cell.paragraphs):
                cell.paragraphs[info_index].style = "List Bullet"
                cell.paragraphs[info_index].text = ""
                bold_key_words(cell.paragraphs[info_index], text)
                # add_run(cell.paragraphs[info_index], text, size=2)
            else:
                para = bold_key_words(cell.add_paragraph(), text)
                para.style = "List Bullet"
                # add_list_item(cell, text, size=2)

    return table


def create_table(doc: Document, info=[["", ""]], rows=1, cols=2):
    table = doc.add_table(rows=rows, cols=cols)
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
    bold_key_words(
        doc.add_paragraph(),
        f"{project.name}\t- {project.desc}",
        [project.name] + SKILLS,
    )
    create_list(doc, [project.bullets])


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

    bold_key_words(doc.add_paragraph(), intro.strip())

    create_list(doc, intro_items)

    create_title(doc, "Education")
    add_paragraph(doc, education, size=2)

    create_title(doc, "Projects")

    project_string = ""

    for project in all_projects:
        project_string += project.data_str() + "\n\n"
        create_project(doc, project)

    project_string = project_string.strip()
    print(project_string)
    print(len(project_string))

    resize_doc(doc)

    # add_paragraph(doc, "PKP", size=2)

    doc.save("resumes/test.docx")
    os.system("open resumes/test.docx")


def main():
    write_resume()
    pass


if __name__ == "__main__":
    main()
