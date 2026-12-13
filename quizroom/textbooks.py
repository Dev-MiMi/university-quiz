"""Course sources and assigned readings. Textbook ranges use printed page numbers."""

from .numerical_readings import READINGS as NUMERICAL_READINGS
from .structure_readings import READINGS as STRUCTURE_READINGS


COURSES = {
    "cpe301": {
        "code": "CPE 301",
        "name": "Low-Level Language",
        "unit": "Topic",
        "title": "Assembly Language for x86 Processors",
        "credit": "Kip Irvine · 7th edition",
        "drive_id": "1lSOOrdohWYqxEg0F33mOvXg_R_QH0E_9",
        "pdf_offset": 35,
        "full_length": 873,
        "pdf_bytes": 12061106,
        "fingerprint": "2f7d8d2f97904cfd7d50a8a0201fe442",
    },
    "csc311": {
        "code": "CSC 311",
        "name": "Introduction to Information Systems",
        "unit": "Module",
        "title": "Principles of Information Systems",
        "credit": "Ralph M. Stair and George W. Reynolds · 9th edition",
        "drive_id": "1IWIFp9SApjertLrAbXdoYYmt3ajy8W90",
        "pdf_offset": 47,
        "full_length": 705,
        "pdf_bytes": 24300628,
        "fingerprint": "a285cabd3aadf8658278506abf61e219",
    },
    "csc305": {
        "code": "CSC 305",
        "name": "Introduction to Database Systems",
        "unit": "Module",
        "title": "Database Systems: Design, Implementation, and Management",
        "credit": "Peter Rob and Carlos Coronel · 8th edition",
        "drive_id": "1atuAmVo83G5T2TH9AN815WtLalEDSSVY",
        "pdf_offset": 29,
        "full_length": 1119,
        "pdf_bytes": 56194575,
        "fingerprint": "99de98dce9d3df1120691b26de6bf5b1",
    },
    "csc307": {
        "code": "CSC 307", "name": "Numerical Computations I", "unit": "Topic",
        "title": "Applied Numerical Methods with MATLAB for Engineers and Scientists",
        "credit": "Steven C. Chapra · 4th edition",
        "pdf_offset": 17, "full_length": 714,
        "fingerprint": "43012022f16b238e8f0fa799510d4934",
        "edition_key": "chapra4",
        "device_pdf": "5_2022_05_24!09_18_28_PM.pdf",
        "previous_source": "FNC Book",
    },
    "csc315": {
        "code": "CSC 315",
        "name": "Data Structures and Analysis of Algorithms",
        "unit": "Topic",
        "title": "CSC 315 lecture readings",
        "catalog_title": "Computer Algorithms (Baase and Van Gelder), lectures and C/C++ practicals",
        "further_reading": (
            "Design and Analysis of Algorithms · S. R. Jena and S. Patro",
            "Computer Algorithms: Introduction to Design and Analysis · Sara Baase and Allen Van Gelder",
        ),
        "credit": "Lectures 1a and 1b · supplementary CSC 305 slides",
    },
}


READINGS = {
    "csc305": {
        1: {
            "title": "Database systems and their users",
            "schedule": "Module 1 · Chapters 1–2",
            "scope": "Chapter 1, printed pages 4–26, followed by Chapter 2, printed pages 48–52 for the degrees of data abstraction. The reading covers data versus information, the database and the DBMS, types of databases, the database-system components and users, and the external, conceptual, internal and physical models with logical and physical independence.",
            "sections": (
                ("Introduction", 4, 4),
                ("Data versus information", 5, 6),
                ("Introducing the database and the DBMS", 6, 9),
                ("Why database design is important", 10, 10),
                ("File systems and their problems", 10, 17),
                ("Database systems", 18, 19),
                ("The database system environment", 19, 21),
                ("DBMS functions", 21, 25),
                ("Managing the database system", 25, 26),
                ("Degrees of data abstraction (Chapter 2)", 48, 49),
                ("The external and conceptual models (Chapter 2)", 50, 50),
                ("The internal and physical models (Chapter 2)", 51, 52),
            ),
            "clips": {26: (0, .80)},
        },
    },
    "csc307": NUMERICAL_READINGS,
    "cpe301": {
        1: {
            "title": "Basic concepts",
            "schedule": "Weeks 1–2 · Chapter 1",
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
        2: {
            "title": "x86 processor architecture",
            "schedule": "Weeks 3–4 · Chapter 2",
            "sections": (
                ("Computer design and the instruction cycle", 32, 36),
                ("32-bit modes, registers and memory", 37, 41),
                ("64-bit modes and registers", 42, 43),
                ("Motherboard and memory components", 44, 46),
                ("Input and output", 47, 50),
            ),
            "clips": {50: (0, .201)},
        },
        3: {
            "title": "Assembly language fundamentals",
            "schedule": "Weeks 5–6 · Chapter 3",
            "sections": (
                ("Language elements and instructions", 53, 62),
                ("Writing and debugging the AddTwo program", 63, 70),
                ("Assembling, linking and running programs", 71, 73),
                ("Defining and storing data", 74, 83),
                ("Symbolic constants", 84, 87),
                ("64-bit programming", 88, 90),
            ),
            "clips": {90: (0, .194)},
        },
        4: {
            "title": "Data transfer, addressing and arithmetic",
            "schedule": "Weeks 7–8 · Chapter 4",
            "sections": (
                ("Moving and exchanging data", 95, 104),
                ("Addition, subtraction and flags", 105, 111),
                ("Data-related operators and directives", 112, 116),
                ("Indirect addressing, arrays and pointers", 117, 122),
                ("Jumping and looping", 123, 127),
                ("64-bit data transfer and arithmetic", 128, 132),
            ),
            "clips": {132: (0, .257)},
        },
        5: {
            "title": "Procedures",
            "schedule": "Week 9 · Chapter 5",
            "sections": (
                ("The stack", 139, 144),
                ("Defining, calling and returning from procedures", 145, 152),
                ("Linking to an external library", 153, 154),
                ("Using the Irvine32 library", 155, 177),
                ("Procedures in 64-bit assembly", 178, 181),
            ),
        },
        6: {
            "title": "Conditional processing and integer arithmetic",
            "schedule": "Week 10 · Chapters 6–7",
            "sections": (
                ("Branching, Boolean instructions and comparisons", 189, 198),
                ("Conditional jumps and loops", 199, 209),
                ("Conditional structures", 210, 218),
                ("Finite-state machines", 219, 224),
                ("Conditional control flow directives", 225, 232),
                ("Shifts and rotates", 242, 250),
                ("Applying shifts and rotates", 251, 254),
                ("Multiplication and division", 255, 268),
                ("Extended addition and subtraction", 269, 272),
                ("ASCII, unpacked and packed decimal arithmetic", 273, 279),
            ),
            "clips": {232: (0, .78), 279: (0, .412)},
        },
        7: {
            "title": "Data structures",
            "schedule": "Week 11 · Chapters 9–10",
            "sections": (
                ("Strings and string instructions", 352, 356),
                ("String procedures", 357, 367),
                ("Two-dimensional arrays", 368, 372),
                ("Searching and sorting integer arrays", 373, 381),
                ("String processing in Java bytecode (optional)", 382, 383),
                ("Defining and using structures", 390, 404),
                ("Macros", 405, 419),
                ("Conditional assembly", 420, 432),
                ("Repeat blocks", 433, 438),
            ),
            "clips": {383: (0, .551), 438: (0, .614)},
        },
        8: {
            "title": "Microsoft Windows programming",
            "schedule": "Week 12 · Chapter 11",
            "sections": (
                ("The Win32 console and message boxes", 445, 454),
                ("Console input and output", 455, 462),
                ("Reading and writing files", 463, 472),
                ("The console window, cursor and text attributes", 473, 483),
                ("Writing a graphical Windows application", 484, 491),
                ("Dynamic memory allocation", 492, 498),
                ("x86 memory management and page translation", 499, 505),
            ),
            "clips": {505: (0, .357)},
        },
    },
    "csc311": {
        1: {
            "title": "Foundations of information systems",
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
        2: {
            "title": "Information system structure, configuration and management",
            "sections": (
                ("How the components of a computer-based system work together", 10, 15),
                ("Business system configurations and transaction processing", 16, 20),
                ("Decision support and specialized information systems", 22, 26),
                ("Managing IS operations, development and support", 68, 72),
                ("Networks, distributed processing and client/server configurations", 236, 240),
                ("Batch and online transaction processing", 358, 360),
                ("Decision making and problem solving", 394, 398),
                ("Management information systems, reports and controls", 399, 405),
            ),
            "clips": {26: (0, .663), 68: (.34, 1), 72: (0, .474),
                      236: (.368, 1), 240: (0, .612), 358: (.766, 1),
                      394: (.68, 1), 405: (0, .154)},
        },
        3: {
            "title": "Systems development and information systems in society",
            "sections": (
                ("Introducing systems development and its stages", 26, 28),
                ("Information systems in society, business and industry", 29, 33),
                ("Development teams, planning and objectives", 486, 495),
                ("Life cycles, prototypes and development approaches", 496, 503),
                ("Investigation and feasibility", 510, 513),
                ("Analysis, requirements and the systems analysis report", 514, 523),
                ("Logical, physical and interface design", 536, 539),
                ("Implementation, testing and acceptance", 552, 559),
                ("Operation, maintenance and review", 560, 565),
            ),
            "clips": {26: (.664, 1), 486: (.746, 1), 503: (0, .778),
                      510: (.704, 1), 536: (.67, 1), 539: (0, .844), 552: (.43, 1)},
        },
        4: {
            "title": "Organizations, competitive advantage and IS performance",
            "sections": (
                ("Organizations, processes and the value chain", 44, 47),
                ("Organizational structures and virtual teams", 48, 52),
                ("Culture, change and process improvement", 53, 56),
                ("Technology acceptance, quality and outsourcing", 57, 58),
                ("Competitive forces, strategy and performance indicators", 59, 63),
                ("Productivity, return on investment and risk", 64, 66),
            ),
            "clips": {44: (.617, 1), 66: (0, .77)},
        },
        5: {
            "title": "The Internet, its services and application development",
            "sections": (
                ("Internet infrastructure, addressing, access and service providers", 269, 275),
                ("Building Internet applications and connecting web services", 280, 282),
                ("Search, messaging and business uses of the Internet", 283, 287),
                ("File transfer, publishing and conferencing", 288, 291),
                ("Social networks, streaming, online commerce and cloud services", 292, 299),
                ("Intranets and extranets", 300, 300),
                ("Planning, hosting and maintaining an online application", 334, 337),
                ("Servers, application software and transactions", 338, 341),
            ),
            "clips": {269: (.55, 1), 300: (0, .855), 334: (.173, 1)},
        },
        6: {
            "title": "The World Wide Web, page design and HTTP",
            "scope": "The book illustrates HTML, CSS, web authoring, and how servers handle HTTP requests. Its page-design examples use Dreamweaver and Visual Studio. The outline also names MS Outlook and practical HTTP programming; this edition gives no Outlook page-design tutorial or step-by-step HTTP coding lab.",
            "references": (
                ("Lecture reference · Internet, WWW and HTTP", "https://drive.google.com/file/d/1xCdHGYpYTNa2j0z_T2xm0GIlyKMSjvmV/view"),
                ("Lecture reference · Web design", "https://drive.google.com/file/d/1b-gllW2kfvHraRDuDs0c-JKqoGkjo-65/view"),
            ),
            "sections": (
                ("Browsers, URLs, HTML, XML and CSS", 276, 278),
                ("Interactive websites and the social web", 279, 279),
                ("Web programming languages, authoring tools and web services", 280, 282),
                ("Planning, publishing and improving a website", 334, 337),
                ("Web servers, HTTP requests and page delivery", 338, 339),
            ),
            "clips": {282: (0, .676), 334: (.173, 1), 337: (0, .722), 339: (0, .645)},
        },
    },
    "csc315": {
        1: {
            "title": "Data representation and data definition languages",
            "scope": "Handbook topic (a). Read Lecture 1a p. 1, Lecture 1b pp. 2–6, then Lecture 1a pp. 10–13. The DDL supplement comes from T. O. Omodunbi’s CSC 305 slides 90–94 and 99 and a worked CSC 305 SQL exercise.",
            "sections": (
                ("Lecture 1a · Interfaces, implementation and the need for data structures", 1, 1),
                ("Lecture 1b · Data items, fields, records and classification", 2, 6),
                ("Lecture 1a · Choosing a representation and its operations", 7, 10),
                ("CSC 305 supplement · Database languages and SQL domains", 11, 13),
                ("CSC 305 supplement · Defining a table and adding a field", 14, 15),
            ),
            "static_pdf": "quizroom/readings/CSC315-Topic-1-Lectures.pdf",
            "references": (
                ("Original CSC 305 slides", "https://drive.google.com/file/d/1_U91uMAKlS6uOESau4XCtXbkmixp2pdX/view"),
                ("Worked CSC 305 SQL exercise", "https://drive.google.com/file/d/1mXcbAgJgxH_qAbYKS5ryFPJh3Nbdhi59/view"),
            ),
        },
        **STRUCTURE_READINGS,
    },
}


def reading_pages(course, reading):
    offset = COURSES[course].get("pdf_offset", 0)
    clips = reading.get("clips", {})
    return [
        {"number": n, "source": n + offset, "section": title, "clip": clips.get(n, (0, 1))}
        for title, first, last in reading["sections"]
        for n in range(first, last + 1)
    ]


def selection_name(course, module):
    return f"{course.upper()}-Topic-{module}-Textbook.pdf"


def selection_title(course, module):
    title = READINGS[course][module].get("source_title", COURSES[course]["title"])
    return f"{course.upper()} · {title} · Assigned Topic {module} reading"
