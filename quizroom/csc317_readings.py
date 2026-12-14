"""CSC 317 readings in Linz, An Introduction to Formal Languages and Automata (6th ed.).

This calibre edition has no printed folio numbers, so every range uses PDF page
numbers. Chapter and section starts were read from the PDF text layer.
"""

READINGS = {
    1: {
        "title": "Foundations: sets, languages, grammars and automata",
        "schedule": "Handbook points: sets and languages",
        "scope": "Chapter 1 introduces the three ideas the course rests on: languages, grammars and automata. It also revises the set notation, functions, relations, graphs, trees and proof techniques used throughout the book.",
        "sections": (
            ("Mathematical preliminaries: sets, functions, relations, graphs", 19, 30),
            ("Proof techniques", 31, 42),
            ("Languages", 43, 49),
            ("Grammars", 50, 58),
            ("Automata", 59, 64),
            ("Some applications", 65, 73),
        ),
    },
    2: {
        "title": "Finite automata: DFA, NFA and equivalence",
        "schedule": "Handbook points: DFAs, NFAs, equivalence of DFAs and NFAs",
        "scope": "Chapter 2 defines the deterministic finite accepter and the language it accepts, introduces nondeterministic accepters, proves the two models are equivalent, and shows how to reduce the number of states.",
        "sections": (
            ("Deterministic finite accepters and transition graphs", 76, 94),
            ("Nondeterministic finite accepters", 95, 107),
            ("Equivalence of deterministic and nondeterministic accepters", 108, 119),
            ("Reduction of the number of states", 120, 130),
        ),
    },
    3: {
        "title": "Regular expressions and regular grammars",
        "schedule": "Handbook point: regular expressions",
        "scope": "Chapter 3 defines regular expressions, connects them to regular languages and finite automata, and shows the equivalence of regular languages and regular (right- or left-linear) grammars.",
        "sections": (
            ("Regular expressions", 133, 141),
            ("Regular expressions and regular languages", 142, 162),
            ("Regular grammars", 163, 179),
        ),
    },
    4: {
        "title": "Properties of regular languages and the pumping lemma",
        "schedule": "Handbook point: the pumping lemma for regular expressions",
        "scope": "Chapter 4 studies closure properties, elementary decision questions, and how the pumping lemma is used to prove that a language is not regular.",
        "sections": (
            ("Closure properties of regular languages", 182, 201),
            ("Elementary questions about regular languages", 202, 206),
            ("Identifying nonregular languages (pumping lemma)", 207, 225),
        ),
    },
    5: {
        "title": "Context-free grammars and their properties",
        "schedule": "Handbook points: context-free grammars, properties of context-free grammars",
        "scope": "Chapter 5 defines context-free grammars, derivations, parse trees and ambiguity. Chapter 6 covers grammar simplification and normal forms. Chapter 8 gives the pumping lemma, closure and decision properties for context-free languages.",
        "sections": (
            ("Context-free grammars", 228, 244),
            ("Parsing and ambiguity", 245, 261),
            ("Context-free grammars and programming languages", 262, 265),
            ("Simplifying context-free grammars", 268, 292),
            ("Normal forms", 293, 308),
            ("Pumping lemma for context-free languages", 360, 373),
            ("Closure and decision properties of context-free languages", 374, 385),
        ),
    },
    6: {
        "title": "Pushdown automata and context-free languages",
        "schedule": "Handbook points: pushdown automata, relationship of PDAs and context-free grammars",
        "scope": "Chapter 7 defines nondeterministic pushdown automata, proves they accept exactly the context-free languages (with both directions of the PDA/grammar relationship), and introduces deterministic pushdown automata.",
        "sections": (
            ("Nondeterministic pushdown automata", 311, 325),
            ("Pushdown automata and context-free languages", 326, 344),
            ("Deterministic pushdown automata and deterministic context-free languages", 345, 358),
        ),
    },
    7: {
        "title": "Turing machines and Turing's thesis",
        "schedule": "Handbook points: Turing machines, non-deterministic Turing machines",
        "scope": "Chapter 9 defines the standard Turing machine, shows how machines are combined for complicated tasks and states Turing's thesis. Chapter 10 covers variants, including nondeterministic Turing machines, the universal Turing machine and linear bounded automata.",
        "sections": (
            ("The standard Turing machine", 388, 414),
            ("Combining Turing machines for complicated tasks", 415, 422),
            ("Turing's thesis", 423, 427),
            ("Minor variations on the Turing machine", 430, 443),
            ("Turing machines with more complex storage", 444, 452),
            ("Nondeterministic Turing machines", 453, 457),
            ("A universal Turing machine", 458, 464),
            ("Linear bounded automata", 465, 469),
        ),
    },
    8: {
        "title": "The Chomsky hierarchy and limits of computation",
        "schedule": "Handbook points: Chomsky hierarchy, uncomputable functions, the halting problem, implications of uncomputability",
        "scope": "Chapter 11 builds the hierarchy from recursive and recursively enumerable languages through unrestricted and context-sensitive grammars to the Chomsky hierarchy. Chapter 12 shows problems that cannot be solved by Turing machines, including undecidability and the Post correspondence problem.",
        "sections": (
            ("Recursive and recursively enumerable languages", 472, 483),
            ("Unrestricted grammars", 484, 493),
            ("Context-sensitive grammars and languages", 494, 502),
            ("The Chomsky hierarchy", 503, 506),
            ("Problems that cannot be solved by Turing machines", 509, 522),
            ("Undecidable problems for recursively enumerable languages", 523, 527),
            ("The Post correspondence problem", 528, 538),
            ("Undecidable problems for context-free languages", 539, 543),
        ),
    },
    9: {
        "title": "Computational complexity: tractable and intractable problems",
        "schedule": "Handbook point: tractable and intractable problems",
        "scope": "Chapter 14 introduces the efficiency of computation, Turing machine models of complexity, the language families and complexity classes, the classes P and NP, polynomial-time reduction and NP-completeness.",
        "sections": (
            ("Efficiency of computation", 580, 582),
            ("Turing machine models and complexity", 583, 587),
            ("Language families and complexity classes", 588, 593),
            ("The complexity classes P and NP", 594, 596),
            ("Some NP problems", 597, 602),
            ("Polynomial-time reduction", 603, 606),
            ("NP-completeness and an open question", 607, 609),
        ),
    },
    10: {
        "title": "Finite-state transducers: Mealy and Moore machines",
        "schedule": "Lecture topic: finite state transducers (Moore and Mealy machines)",
        "scope": "Appendix A develops finite-state transducers: the general framework, Mealy machines, Moore machines, their equivalence, minimisation, and the limits of finite-state transducers.",
        "sections": (
            ("A general framework", 611, 612),
            ("Mealy machines", 613, 615),
            ("Moore machines", 616, 618),
            ("Moore and Mealy machine equivalence", 619, 626),
            ("Mealy machine minimization", 627, 633),
            ("Moore machine minimization", 634, 635),
            ("Limitations of finite-state transducers", 636, 639),
        ),
        "clips": {639: (0, .7)},
    },
}
