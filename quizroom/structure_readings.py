"""CSC 315 handbook topics (b)–(g). Ranges in source labels are original printed folios."""

BOOK = "Computer Algorithms: Introduction to Design and Analysis"
AUTHORS = "Sara Baase and Allen Van Gelder · 3rd edition"
SOURCES = {
    "book": "Baase and Van Gelder",
    "arrays": "CSC 315 array handout",
    "linked": "CSC 315 linked-list handout",
    "stacks": "CSC 315 stack handout",
    "ods": "Pat Morin · Open Data Structures (C++)",
    "flow": "Jeff Erickson · Algorithms",
    "lab": "Quizroom · C++ practical",
}

TOPICS = {
    2: ("Lists, strings, trees, heaps and hash tables",
        "Compare sequential and linked storage, follow tree traversals, and see how balancing, heaps and hashing change the cost of an operation.",
        (("arrays", 1, 2, "Sequential lists in an array"),
         ("book", 73, 85, "List and tree representations, properties and traversal"),
         ("linked", 14, 17, "Doubly linked lists and updates"),
         ("book", 253, 260, "Balanced search trees and rotations"),
         ("book", 182, 188, "Representing a heap and restoring heap order"),
         ("book", 275, 282, "Hash tables and collisions"),
         ("book", 484, 487, "Processing and matching strings"))),
    3: ("Sorting, searching, selection and algorithm analysis",
        "Compare worst-case and average-case behaviour, estimate growth, solve recurrences and select a ranked element without sorting the entire input.",
        (("book", 30, 42, "Analysing algorithms and inputs"),
         ("book", 43, 52, "Asymptotic growth rates"),
         ("book", 53, 60, "Searching a sorted array"),
         ("book", 130, 140, "Recurrence equations and recursion trees"),
         ("book", 151, 158, "Insertion sort and divide-and-conquer sorting"),
         ("book", 159, 170, "Quicksort, partitioning and its analysis"),
         ("book", 171, 177, "Merging and mergesort"),
         ("book", 233, 237, "Finding the element of a given rank"))),
    4: ("Divide and conquer, dynamic programming, greedy methods and amortized analysis",
        "Compare designs through sorting, matrix-chain multiplication and a minimum spanning tree. Array doubling illustrates the cost of a sequence of operations.",
        (("book", 157, 162, "Divide and conquer in a sorting algorithm"),
         ("book", 452, 465, "Dynamic programming and matrix-chain multiplication"),
         ("book", 474, 474, "Designing a dynamic programming algorithm"),
         ("book", 388, 396, "Greedy choices and Prim’s algorithm"),
         ("book", 250, 253, "Array doubling and amortized time"))),
    5: ("Data in memory, storage management and linked structures",
        "Read the book’s data and ADT examples, then use the C++ practical to trace storage lifetime, pointers, references and strings.",
        (("book", 3, 10, "Primitive types, fields, arrays and object references"),
         ("lab", 1, 2, "Records, strings, static storage, the stack and the heap"),
         ("book", 73, 79, "Representing linked lists"),
         ("book", 86, 89, "Stack and queue interfaces"),
         ("stacks", 1, 3, "Implementing stacks with lists and arrays"),
         ("ods", 37, 41, "A circular array queue in C++"),
         ("book", 275, 280, "Hash-table implementation and collision handling"))),
    6: ("Graph traversal, connected components and shortest paths",
        "Trace depth-first search, component labelling, topological sorting and shortest paths. The final three sections cover the handbook’s optional extensions.",
        (("book", 328, 345, "Graph traversal, depth-first search and components"),
         ("book", 351, 354, "Topological ordering"),
         ("book", 357, 365, "Strong components and undirected graphs"),
         ("book", 403, 411, "Single-source shortest paths"),
         ("flow", 327, 335, "Optional · network flow and augmenting paths"),
         ("book", 484, 490, "Optional · string searching"),
         ("book", 612, 617, "Optional · parallel computation"))),
    7: ("Implementing and manipulating data structures in C and C++",
        "The textbook uses Java. These assigned C and C++ passages implement the handbook’s programming requirement. The final lab includes a complete program and expected output.",
        (("arrays", 1, 4, "An array and its insertion operation in C"),
         ("linked", 6, 13, "A C linked list with insertion, deletion and traversal"),
         ("ods", 63, 66, "C++ linked stacks and queues"),
         ("lab", 3, 4, "Compile, run and modify a C++ program"))),
}

def make_reading(number, title, scope, contents):
    page = 1
    sections = []
    for source, start, end, name in contents:
        label = f"{name} · {SOURCES[source]}, pp. {start}–{end}" if start != end else f"{name} · {SOURCES[source]}, p. {start}"
        sections.append((label, page, page + end - start))
        page += end - start + 1
    refs = []
    links = {
        "arrays": "https://drive.google.com/file/d/1kkUc2OwkkibnMyYiiuDNsJof0g3FYukJ/view",
        "linked": "https://drive.google.com/file/d/1prvjPS5f8UaRsx9Hanv-CLxcktdWqon1/view",
        "stacks": "https://drive.google.com/file/d/1W5NFGJvMMKt-U__hIaULV4BWZ56NxIGQ/view",
        "ods": "https://opendatastructures.org/ods-cpp.pdf",
        "flow": "https://jeffe.cs.illinois.edu/teaching/algorithms/book/Algorithms-JeffE.pdf",
    }
    for source in dict.fromkeys(part[0] for part in contents):
        if source in links:
            refs.append((SOURCES[source], links[source]))
    if any(section[0] == "flow" for section in contents):
        refs.append(("Jeff Erickson · Creative Commons Attribution 4.0", "https://creativecommons.org/licenses/by/4.0/"))
    return {"title": title, "scope": scope, "credit": AUTHORS if number != 7 else "CSC 315 handouts · Pat Morin · Quizroom practical",
            "source_title": BOOK if number != 7 else "C and C++ practical readings",
            "static_pdf": f"quizroom/readings/CSC315-Topic-{number}.pdf", "sections": sections, "references": refs}

READINGS = {n: make_reading(n, *topic) for n, topic in TOPICS.items()}
