"""CSC 307 readings in Chapra's fourth edition. Ranges use printed page numbers."""

CLASS_NOTES = "https://drive.google.com/file/d/1pZ5MK7FSq8J4N4u3kzJ0fGpSMHZ-nOS4/view"
LAB_MANUAL = "https://drive.google.com/file/d/1oBsB0HRkt8VkP32sfTacGeKr98STj1vD/view"
LINEAR_HANDOUT = "https://drive.google.com/file/d/1FVA8AtcpqYxyGaJgMv-aBXneJBZKtX9z/view"
WEEK_ONE = "quizroom/readings/CSC307-Week-1-Lecture.pdf"
LEGACY_PASSAGE_COUNTS = (4, 10, 6, 5, 7, 11, 7)

READINGS = {
    1: {
        "title": "Numerical data representation and floating-point arithmetic",
        "schedule": "Weeks 1–2",
        "scope": "A four-part reading. Part 1 sets up positional number systems and the computer word. Part 2 covers signed-integer storage — unsigned and signed ranges, signed magnitude, two’s complement and overflow — from Chapra’s fourth edition. Parts 3 and 4 cover fixed- and floating-point representation, rounding error and unit roundoff, floating-point arithmetic and the IEEE 754 standard from Eldén, Wittmeyer-Koch and Nielsen. Each part opens with a cover page naming its source, so the two books are not confused.",
        "source_title": "Introduction to Numerical Computation · Applied Numerical Methods with MATLAB",
        "credit": "Lars Eldén, Linde Wittmeyer-Koch and Hans Bruun Nielsen; Steven C. Chapra · 4th ed.",
        "pdf_offset": 0,
        "edition": "numcomp-hybrid-1",
        "previous_source": "Chapra 4th ed.",
        "sections": (
            ("Part 1 · Positional number systems and the computer word · Eldén et al., pp. 20–21", 1, 3),
            ("Part 2 · Storing integers: signed magnitude, two’s complement, range and overflow · Chapra, pp. 107–108", 4, 6),
            ("Part 3 · Storing real numbers: fixed-point and floating-point · Eldén et al., pp. 22–23", 7, 9),
            ("Part 4 · §2.5 Rounding errors in floating-point representation · Eldén et al., pp. 24–26", 10, 13),
            ("Part 4 · §2.6 Arithmetic operations with floating-point numbers · Eldén et al., pp. 27–30", 14, 17),
            ("Part 4 · §2.7 Accumulated errors in summation · Eldén et al., pp. 31–33", 18, 20),
            ("Part 4 · §2.8 IEEE standard for floating-point arithmetic · Eldén et al., pp. 34–37", 21, 24),
        ),
        "lecture_pdf": WEEK_ONE, "lecture_page": 3,
        "references": (("Class notes · numbers, storage and machine arithmetic", CLASS_NOTES),
                       ("OAU lab manual · number systems and machine precision", LAB_MANUAL)),
    },
    2: {
        "title": "Numerical error, stability and convergence",
        "schedule": "Weeks 3–4",
        "scope": "Measure approximation errors, see how they accumulate, and test whether repeated calculations converge. Euler’s method provides a worked example of a calculation becoming unstable.",
        "sections": (
            ("Accuracy, precision and measuring error", 99, 105),
            ("How rounding introduces error", 106, 113),
            ("Truncation error and Taylor approximations", 114, 124),
            ("Total error, error control and uncertain data", 125, 131),
            ("When fixed-point iteration converges or diverges", 165, 169),
            ("How sensitive is a linear system to errors?", 292, 297),
            ("Stability and step size in Euler’s method", 585, 586),
        ),
        "clips": {131: (0, .651), 165: (.653, 1), 169: (0, .179),
                  292: (.780, 1), 297: (0, .349), 585: (.343, 1), 586: (0, .194)},
        "references": (("OAU lab manual · errors and error propagation", LAB_MANUAL),),
    },
    3: {
        "title": "Formulating and designing numerical algorithms",
        "schedule": "Week 5",
        "scope": "Follow a model from a physical problem to a sequence of calculations, write the algorithm in MATLAB, then count the work in an elimination algorithm. The lab manual applies algorithm design and flowcharts to Horner’s polynomial method.",
        "sections": (
            ("From a physical problem to a numerical model", 4, 12),
            ("Writing reusable scripts and functions", 53, 61),
            ("Designing decisions, loops and nested steps", 65, 81),
            ("Building and generalizing a numerical solver", 87, 90),
            ("Counting operations in an algorithm", 258, 261),
        ),
        "clips": {12: (0, .197), 61: (0, .398), 65: (.557, 1), 81: (0, .550),
                  87: (.327, 1), 258: (.845, 1), 261: (0, .139)},
        "references": (("OAU lab manual · polynomial algorithms, flowcharts and Horner’s method", LAB_MANUAL),),
    },
    4: {
        "title": "MATLAB or Octave for engineering applications",
        "schedule": "Week 6",
        "scope": "Enter data, perform calculations, draw graphs and write MATLAB programs. The circuit case study uses these tools to find currents and voltages. Use the linked lecture and labs for the course’s GNU Octave exercises.",
        "sections": (
            ("The MATLAB environment and storing values", 27, 35),
            ("Mathematical operations and built-in functions", 36, 41),
            ("Plotting and exploring measured data", 42, 48),
            ("Writing programs and handling input and output", 53, 65),
            ("Solving a system in MATLAB and analysing a circuit", 238, 243),
        ),
        "clips": {65: (0, .557), 238: (.722, 1)},
        "lecture_pdf": WEEK_ONE, "lecture_page": 19,
        "references": (("OAU lab manual · Octave programs and practical tasks", LAB_MANUAL),),
    },
    5: {
        "title": "Newton’s method for nonlinear systems",
        "schedule": "Week 7",
        "scope": "Derive Newton’s update for one equation, extend it to simultaneous equations with a Jacobian matrix, and follow the iterations through a chemical-equilibrium example.",
        "sections": (
            ("Newton–Raphson for one equation", 169, 174),
            ("Setting up simultaneous nonlinear equations", 312, 313),
            ("Newton–Raphson for systems and the Jacobian", 314, 319),
            ("Solving a chemical-equilibrium problem", 320, 322),
        ),
        "clips": {169: (.179, 1), 174: (0, .844), 312: (.387, 1)},
        "references": (("Class notes · Newton–Raphson, scanned pages 43–44", CLASS_NOTES),),
    },
    6: {
        "title": "Numerical solution of linear systems",
        "schedule": "Week 8",
        "scope": "Solve systems by elimination and substitution, factor a matrix into L and U, then compare Jacobi and Gauss–Seidel iteration. The class handout also identifies Gauss–Jordan elimination and works a Jacobi example.",
        "sections": (
            ("Writing a system as a matrix equation", 227, 237),
            ("Solving a system using MATLAB", 238, 240),
            ("Small systems and elimination", 248, 253),
            ("Gaussian elimination and back substitution", 254, 260),
            ("Choosing a pivot and exchanging rows", 261, 264),
            ("LU factorization and triangular solves", 274, 283),
            ("Gauss–Seidel, Jacobi iteration and convergence", 305, 312),
        ),
        "clips": {240: (0, .624), 264: (0, .635), 283: (0, .499), 312: (0, .387)},
        "references": (("CSC 307 handout · Gaussian elimination and worked Jacobi iteration", LINEAR_HANDOUT),),
    },
    7: {
        "title": "Numerical computation of eigenvalues and eigenvectors",
        "schedule": "Weeks 9–10",
        "scope": "Build the characteristic equation, calculate eigenvectors and trace the power method. Check the results with MATLAB’s eig function, then use them to analyse a building under earthquake loading.",
        "sections": (
            ("Eigenvalues, eigenvectors and the characteristic equation", 326, 330),
            ("Interpreting vibration modes", 331, 332),
            ("Computing the dominant eigenvalue and eigenvector", 333, 335),
            ("Checking eigenpairs with MATLAB’s eig function", 336, 336),
            ("Eigenvalues and earthquakes", 337, 339),
            ("Practice with eigenvalues and eigenvectors", 340, 342),
        ),
        "references": (("Class notes · characteristic polynomial and power method", CLASS_NOTES),),
    },
}
