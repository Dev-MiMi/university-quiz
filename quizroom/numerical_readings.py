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
        "scope": "Chapter 2, \u201cComputer Arithmetic and Computational Errors, pp. 17\u201336, in one continuous reading. It moves from the properties of computer arithmetic to how integers and reals are stored in a fixed word (integer representation and its signed range, fixed- and floating-point representation, overflow and underflow), machine constants and machine epsilon, rounding and catastrophic cancellation, then the sources of error in scientific computing, truncation versus rounding error, the optimal step size for difference quotients, and extrapolation. The Week 1 lecture adds binary, octal and hexadecimal conversion, two\u2019s complement and the IEEE 754 single-precision layout; the study notes for this topic present those.",
        "source_title": "Numerical Methods and Software",
        "credit": "David Kahaner, Cleve Moler and Stephen Nash \u00b7 1st ed.",
        "pdf_offset": 0,
        "edition": "kahaner-ch2-1",
        "previous_source": "Chapra 4th ed.",
        "sections": (
            ("\u00a72.1 Introduction", 1, 4),
            ("\u00a72.2 Representation of numbers", 5, 7),
            ("\u00a72.3 Machine constants", 8, 10),
            ("\u00a72.4 Errors in scientific computing", 11, 14),
            ("\u00a72.5 Extrapolation", 15, 16),
            ("\u00a72.6 Historical perspective: Eckert and Mauchly", 17, 18),
            ("\u00a72.7 Problems", 19, 20),
        ),
        "lecture_pdf": WEEK_ONE, "lecture_page": 3,
        "references": (("Class notes \u00b7 numbers, storage and machine arithmetic", CLASS_NOTES),
                       ("OAU lab manual \u00b7 number systems and machine precision", LAB_MANUAL)),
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
