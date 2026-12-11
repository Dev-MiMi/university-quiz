"""Assigned readings in the supplied editions. Page numbers are the printed folios."""

TEXTBOOKS = {
    "cpe301": {
        "title": "Assembly Language for x86 Processors",
        "credit": "Kip Irvine · 7th edition",
        "drive_id": "1lSOOrdohWYqxEg0F33mOvXg_R_QH0E_9",
        "pdf_offset": 35,
        "full_length": 873,
        "pdf_bytes": 12061106,
        "fingerprint": "2f7d8d2f97904cfd7d50a8a0201fe442",
        "scope": "Chapter 1, Basic Concepts, sections 1.1–1.4. The reading ends after the Boolean expressions section review on printed page 26.",
        "sections": (
            ("Welcome to assembly language", 1, 6),
            ("Virtual machines and translation", 7, 8),
            ("Machine levels, binary integers and addition", 9, 12),
            ("Integer storage and hexadecimal", 13, 15),
            ("Signed integers and subtraction", 16, 18),
            ("Character storage and digit strings", 19, 21),
            ("Boolean expressions and truth tables", 22, 26),
        ),
        "clips": {26: (0, .473)},
    },
    "csc311": {
        "title": "Principles of Information Systems",
        "credit": "Ralph M. Stair and George W. Reynolds · 9th edition",
        "drive_id": "1IWIFp9SApjertLrAbXdoYYmt3ajy8W90",
        "pdf_offset": 47,
        "full_length": 705,
        "pdf_bytes": 24300628,
        "fingerprint": "a285cabd3aadf8658278506abf61e219",
        "scope": "Chapter 1 supplies the core reading. Chapters 2, 6, 7 and 12 supply the passages on organizational boundaries, communication, Internet history and models. Figure 1.8 and Table 7.1 are the book’s two timelines. The lecture’s Pascal and Hollerith chronology and its four-part classification of models have no matching account in this edition.",
        "sections": (
            ("Introducing information systems", 3, 4),
            ("Data, information, knowledge and value", 5, 7),
            ("Systems, performance and standards", 8, 9),
            ("Input, processing, output and feedback", 10, 11),
            ("Components of a computer-based information system", 12, 15),
            ("The business information systems timeline", 16, 16),
            ("Transaction processing and enterprise systems", 19, 20),
            ("Management information and decision support", 22, 24),
            ("Information flow and organizational boundaries", 44, 45),
            ("How a telecommunications system works", 225, 226),
            ("ARPANET and the history of the Internet", 269, 270),
            ("Data models and activity models", 516, 518),
        ),
        # Fractions measured down the original PDF crop box. Shared pages end
        # at a complete paragraph, figure or table before the next reading.
        "clips": {
            16: (0, .52),
            19: (.415, 1),
            24: (0, .20),
            44: (.617, 1),
            45: (0, .496),
            225: (.44, 1),
            226: (0, .729),
            269: (.55, 1),
            270: (0, .865),
            516: (.663, 1),
            518: (0, .516),
        },
    },
}


def reading_pages(book):
    return [
        {
            "number": number,
            "source": number + book["pdf_offset"],
            "section": title,
            "clip": book["clips"].get(number, (0, 1)),
        }
        for title, first, last in book["sections"]
        for number in range(first, last + 1)
    ]
