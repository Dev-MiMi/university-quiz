"""Assigned passages in the authors' MATLAB edition, in handbook and teaching order."""

BOOK_URL = "https://fncbook.com/matlab/"
CLASS_NOTES = "https://drive.google.com/file/d/1pZ5MK7FSq8J4N4u3kzJ0fGpSMHZ-nOS4/view"
LAB_MANUAL = "https://drive.google.com/file/d/1oBsB0HRkt8VkP32sfTacGeKr98STj1vD/view"

# Each entry selects one heading and its complete passage on the authors' website.
TOPICS = {
    1: ("Numerical data representation and floating-point arithmetic", "Weeks 1–2",
        "Read how a computer represents and rounds numbers. The Week 1 lecture also works through number-base conversions, signed and unsigned integers, and the CPU’s role in calculation.",
        (("floating-point", (
            ("section-intro-floating-point", "Representing numbers in a computer"),
            ("precision-and-accuracy", "Precision, accuracy and significant digits"),
            ("double-precision", "Double precision and the range of machine numbers"),
            ("floating-point-arithmetic", "Arithmetic with rounded operands"),
        )),),
        (("Class notes · numbers, storage and machine arithmetic", CLASS_NOTES),
         ("OAU laboratory manual · number systems and machine precision", LAB_MANUAL))),
    2: ("Numerical error, stability and convergence", "Weeks 3–4",
        "Start with the sensitivity of a problem, then examine the stability of an algorithm and the convergence of successive approximations.",
        (("conditioning", (
            ("section-intro-conditioning", "What it means for a problem to be sensitive"),
            ("condition-numbers", "Condition numbers"),
            ("section-conditioning-errors", "Estimating numerical errors"),
        )), ("stability", (
            ("section-intro-stability", "Stable and unstable algorithms"),
            ("case-study", "A case study in loss of accuracy"),
            ("backward-error", "Backward error"),
        )), ("fixed-point", (
            ("section-nonlineqn-fixed-point", "Fixed-point iteration"),
            ("series-analysis", "How the error changes between iterations"),
            ("linear-convergence", "Recognizing linear convergence"),
            ("contraction-maps", "When convergence is guaranteed"),
        ))), (("OAU laboratory manual · errors and error propagation", LAB_MANUAL),)),
    3: ("Formulating and designing numerical algorithms", "Week 5",
        "Follow a problem from a polynomial expression to an algorithm, a MATLAB function and an estimate of the work it performs.",
        (("algorithms", (
            ("section-intro-algorithms", "Choosing a procedure for the same calculation"),
            ("algorithms-as-code", "Horner’s method as an algorithm and as code"),
            ("writing-your-own-functions", "Designing and writing numerical functions"),
        )), ("efficiency", (
            ("section-linsys-efficiency", "Measuring computational work"),
            ("asymptotic-analysis", "How cost grows with problem size"),
            ("flop-counting", "Counting floating-point operations"),
        ))), (("OAU laboratory manual · algorithms for evaluating polynomials", LAB_MANUAL),)),
    4: ("MATLAB or Octave for engineering applications", "Week 6",
        "Use the MATLAB edition for the worked calculations. The OAU lab manual provides the course’s GNU Octave commands and experiments.",
        (("setup", (("section-setup-matlab", "Setting up MATLAB for the examples"),)),
         ("matrices", (("vector-and-matrix-basics", "Entering and manipulating vectors and matrices"),
                       ("row-and-column-operations", "Computing with rows and columns"))),
         ("rootproblem", (("section-nonlineqn-rootproblem", "Modelling vibrations of a circular drum"),)),
         ("polyinterp", (("interpolation-as-a-linear-system", "Using measured data to fit a polynomial"),))),
        (("OAU laboratory manual · Octave functions and laboratory tasks", LAB_MANUAL),)),
    5: ("Newton’s method for nonlinear systems", "Week 7",
        "Begin with a single unknown, then use a Jacobian matrix to solve several nonlinear equations together.",
        (("newton", (
            ("section-nonlineqn-newton", "Newton’s method for one equation"),
            ("convergence", "Quadratic convergence"),
            ("implementation", "Implementing and stopping the iteration"),
        )), ("newtonsys", (
            ("section-nonlineqn-newtonsys", "Systems of nonlinear equations"),
            ("linear-model", "The Jacobian and the linear model"),
            ("the-multidimensional-newton-iteration", "Updating several unknowns together"),
            ("implementation", "A worked MATLAB implementation for systems"),
        ))), (("Class notes · Newton–Raphson, scanned pages 43–44", CLASS_NOTES),)),
    6: ("Numerical solution of linear systems", "Week 8",
        "Work from triangular systems to Gaussian elimination, LU factorization and row pivoting. The course handout also illustrates Jacobi iteration.",
        (("linear-systems", (("section-linsys-linear-systems", "Writing a system as Ax = b"),
                             ("dont-use-the-inverse", "Solving the system in MATLAB"),
                             ("section-linsys-triangular", "Forward and backward substitution"),
                             ("implementation", "Implementing triangular solves"))),
         ("lu", (("triangular-product", "Products of triangular factors"),
                 ("triangular-factorization", "Building an LU factorization"),
                 ("section-lu-gausselim", "Gaussian elimination and the solution"))),
         ("pivoting", (("section-linsys-pivoting", "Why an algorithm needs row pivoting"),
                       ("choosing-a-pivot", "Choosing a pivot row"), ("permutations", "Keeping track of row exchanges"),
                       ("linear-systems", "Solving a pivoted system")))),
        (("CSC 307 handout · Gaussian elimination and Jacobi iteration",
          "https://drive.google.com/file/d/1FVA8AtcpqYxyGaJgMv-aBXneJBZKtX9z/view"),)),
    7: ("Numerical computation of eigenvalues and eigenvectors", "Weeks 9–10",
        "Read the eigenvalue equation and characteristic polynomial, then trace how power iteration estimates an eigenvalue and its eigenvector.",
        (("evd", (("section-matrixanaly-evd", "Eigenvalues, eigenvectors and characteristic polynomials"),
                  ("complex-matrices", "Complex eigenvalues and matrix operations"),
                  ("eigenvalue-decomposition", "Eigenvalue decomposition and MATLAB eig"))),
         ("power", (("section-krylov-power", "Estimating an eigenvector by repeated multiplication"),
                    ("dominant-eigenvalue", "The dominant eigenvalue"), ("algorithm", "The power method, step by step"),
                    ("convergence-rate", "Convergence of the power method")))),
        (("Class notes · characteristic polynomial and power method", CLASS_NOTES),)),
}


def make_reading(title, schedule, scope, chapters, references):
    pages = []
    for slug, passages in chapters:
        for anchor, label in passages:
            pages.append({"number": len(pages) + 1, "section": label, "url": f"{BOOK_URL}{slug}/", "anchor": anchor})
    return {"title": title, "schedule": schedule, "scope": scope, "references": references,
            "web_pages": pages, "sections": [(p["section"], p["number"], p["number"]) for p in pages]}


READINGS = {number: make_reading(*topic) for number, topic in TOPICS.items()}

for number, page in ((1, 3), (4, 19)):
    READINGS[number]["lecture_pdf"] = "quizroom/readings/CSC307-Week-1-Lecture.pdf"
    READINGS[number]["lecture_page"] = page
