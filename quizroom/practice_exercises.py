"""End-of-chapter practice exercises from the course textbooks.

Each course maps a study-guide topic slug (the values in ``STUDY_GUIDES``) to a
small set of exercises reproduced from the assigned textbook. Only the three
courses whose textbook is available to the site are covered here:

* CPE 301 — Kip Irvine, *Assembly Language for x86 Processors*, 7th ed., Ch. 1.
* CSC 311 — Stair & Reynolds, *Principles of Information Systems*, 9th ed., Ch. 1.
* CSC 307 — Chapra, *Applied Numerical Methods with MATLAB*, 4th ed., Ch. 4.

CSC 315 is intentionally left out: its reading set is assembled from lecture
handouts and the Baase/Van Gelder book, which does not ship a scanned exercise
bank the site can faithfully reproduce.

Every entry is plain data so the templates only render what exists. ``question``
is the exercise text; ``answer`` is optional and, when present, is tucked behind
a disclosure widget. ``source`` labels the printed location in the textbook.
"""

PRACTICE_EXERCISES = {
    "cpe301": {
        "introduction": {
            "source": "Irvine · Chapter 1, review 1.7.1",
            "items": (
                {"question": "In an 8-bit binary number, which is the most significant bit (MSB)?"},
                {"question": "What is the minimum number of binary bits needed to represent the unsigned decimal integer 4095?"},
                {"question": "How many selector bits are required for a four-input multiplexer?"},
            ),
        },
        "virtual-machines": {
            "source": "Irvine · Section 1.2 review",
            "items": (
                {"question": "In your own words, describe the virtual machine concept."},
                {"question": "Why do translated programs often execute more quickly than interpreted ones?"},
                {"question": "Name the four virtual machine levels named in the chapter, from lowest to highest."},
                {"question": "Machine language is used at which level of the virtual machine shown in Figure 1-1?"},
            ),
        },
        "binary-and-storage": {
            "source": "Irvine · Section 1.3 review",
            "items": (
                {"question": "Explain the term least significant bit (LSB)."},
                {"question": "What is the decimal representation of the unsigned binary integer 11111000?"},
                {"question": "How many bytes are contained in a word, a doubleword, a quadword, and a double quadword?"},
                {"question": "What is the minimum number of binary bits needed to represent the unsigned decimal integer 65?"},
            ),
        },
        "octal-and-hex": {
            "source": "Irvine · Section 1.3 review",
            "items": (
                {"question": "What is the hexadecimal representation of the binary number 0011 0101 1101 1010?"},
                {"question": "What is the binary representation of the hexadecimal number A4693FBC?"},
                {"question": "What is the unsigned decimal representation of the hexadecimal integer 3A?"},
            ),
        },
        "signed-integers": {
            "source": "Irvine · Review 1.7.1",
            "items": (
                {"question": "What is the 16-bit hexadecimal representation of the signed decimal integer −24?"},
                {"question": "What is the 8-bit binary (two's-complement) representation of the signed decimal integer −42?"},
                {"question": "The 16-bit hexadecimal number C123 represents a signed integer. Convert it to decimal."},
            ),
        },
        "boolean-logic": {
            "source": "Irvine · Section 1.4 review",
            "items": (
                {"question": "Describe the boolean expression ¬X ∨ Y."},
                {"question": "What is the value of the boolean expression (T ∧ F) ∨ T?"},
                {"question": "What is the value of the boolean expression ¬(F ∨ T)?"},
                {"question": "Create a truth table to show all possible inputs and outputs for ¬(A ∨ B)."},
            ),
        },
        "revision": {
            "source": "Irvine · Review Questions 1.7.1",
            "items": (
                {"question": "What is the sum of the binary integers 10101111 + 11011011?"},
                {"question": "What are the hexadecimal and decimal representations of the ASCII character capital B?"},
                {"question": "Challenge: what is the largest decimal value you can represent using a 129-bit unsigned integer?"},
            ),
        },
    },
    "csc311": {
        "introduction": {
            "source": "Stair & Reynolds · Chapter 1 self-assessment",
            "items": (
                {"question": "A(n) ________ is a set of interrelated components that collect, manipulate, and disseminate data and information and provide a feedback mechanism to meet an objective.", "answer": "information system"},
                {"question": "A(n) ________ is a set of elements or components that interact to accomplish a goal.", "answer": "system"},
                {"question": "What are computer literacy and information systems literacy, and why are they important?"},
            ),
        },
        "data-information-knowledge": {
            "source": "Stair & Reynolds · Chapter 1 review questions",
            "items": (
                {"question": "Numbers, letters, and other characters are represented by which of the following: image data, numeric data, alphanumeric data, or symmetric data?", "answer": "alphanumeric data"},
                {"question": "Knowledge workers are usually professionals in science, engineering, business, and other areas. True or false?", "answer": "True"},
                {"question": "What is the difference between data, information, and knowledge? Give an example of each."},
            ),
        },
        "quality": {
            "source": "Stair & Reynolds · Chapter 1 review questions",
            "items": (
                {"question": "A measure of what is produced divided by what is consumed is known as which of the following: efficiency, effectiveness, performance, or productivity?", "answer": "productivity"},
                {"question": "A specific objective of a system is called effectiveness. True or false?", "answer": "True"},
                {"question": "How is system performance measured?"},
            ),
        },
        "components": {
            "source": "Stair & Reynolds · Chapter 1 review questions",
            "items": (
                {"question": "A(n) ________ consists of hardware, software, databases, telecommunications, people, and procedures.", "answer": "computer-based information system"},
                {"question": "Computer programs that govern the operation of a computer system are called which of the following: feedback, feedforward, software, or transaction processing systems?", "answer": "software"},
                {"question": "What are the components of any information system?"},
            ),
        },
        "classifications-and-models": {
            "source": "Stair & Reynolds · Chapter 1 discussion questions",
            "items": (
                {"question": "What is the difference between e-commerce and m-commerce?"},
                {"question": "What is the difference between a DSS (decision support system) and knowledge management?"},
                {"question": "Describe the input, processing, output, and feedback associated with an automated vehicle license-plate renewal system."},
            ),
        },
        "system-performance": {
            "source": "Stair & Reynolds · Chapter 1 self-assessment",
            "items": (
                {"question": "Payroll and order processing are examples of a computerized management information system. True or false?", "answer": "False"},
                {"question": "______________ literacy is a knowledge of how data and information are used by individuals, groups, and organizations.", "answer": "Information systems"},
                {"question": "What are some of the benefits organizations seek to achieve through using information systems?"},
            ),
        },
        "revision": {
            "source": "Stair & Reynolds · Chapter 1 review questions",
            "items": (
                {"question": "What is feedback? What are possible consequences of inadequate feedback?"},
                {"question": "What is a knowledge management system? Give an example."},
                {"question": "Identify the steps in the systems development process and state the goal of each."},
            ),
        },
    },
    "csc307": {
        "introduction": {
            "source": "Chapra · Chapter 4 problems (printed pp. 131–133)",
            "items": (
                {"question": "Although it is not commonly used, MATLAB allows numbers to be expressed in single precision. Each value is stored in 4 bytes with 1 bit for the sign, 23 bits for the mantissa, and 8 bits for the signed exponent. Determine the smallest and largest positive floating-point numbers as well as the machine epsilon for single-precision representation. The exponents range from −126 to 127."},
                {"question": "For the hypothetical base-10 computer in Example 4.2, prove that the machine epsilon is 0.05."},
                {"question": "The derivative of f(x) = 1/(1 − 3x²) is given by 6x/(1 − 3x²)². Do you expect to have difficulties evaluating this function at x = 0.577? Try it using 3- and 4-digit arithmetic."},
                {"question": "Use zero- through third-order Taylor series expansions to predict f(3) for f(x) = 25x³ − 6x² + 7x − 88 using a base point at x = 1. Compute the true percent relative error for each approximation."},
            ),
        },
    },
}

# CSC 307 exercises keyed by reading module number (its study pages are the
# reading pages under /study/csc307/module-N/).
CSC307_READING_EXERCISES = {
    1: {
        "source": "Chapra · Chapter 4 problems (printed pp. 131–133)",
        "items": (
            {"question": "Although it is not commonly used, MATLAB allows numbers to be expressed in single precision. Each value is stored in 4 bytes with 1 bit for the sign, 23 bits for the mantissa, and 8 bits for the signed exponent. Determine the smallest and largest positive floating-point numbers as well as the machine epsilon for single-precision representation. The exponents range from −126 to 127."},
            {"question": "For the hypothetical base-10 computer in Example 4.2, prove that the machine epsilon is 0.05."},
            {"question": "The derivative of f(x) = 1/(1 − 3x²) is given by 6x/(1 − 3x²)². Do you expect to have difficulties evaluating this function at x = 0.577? Try it using 3- and 4-digit arithmetic."},
            {"question": "Use zero- through third-order Taylor series expansions to predict f(3) for f(x) = 25x³ − 6x² + 7x − 88 using a base point at x = 1. Compute the true percent relative error for each approximation."},
        ),
    },
    2: {
        "source": "Chapra · Chapter 4 problems (printed pp. 131–133)",
        "items": (
            {"question": "Use zero- through fourth-order Taylor series expansions to predict f(2) for f(x) = ln x using a base point at x = 1."},
            {"question": "Use zero- through third-order Taylor series expansions to predict f(3) for f(x) = 25x³ − 6x² + 7x − 88 using a base point at x = 1. Compute the true percent relative error for each approximation."},
            {"question": "Prove that Eq. (4.11) is exact for all values of x if f(x) = ax² + bx + c."},
        ),
    },
    3: {
        "source": "Chapra · Chapter 2 problems (printed p. 49)",
        "items": (
            {"question": "What is the output when the following commands are implemented? A = [1:3;2:2:6;3:−1:1]; A = A'; A(:,3) = []; A = [A(:,1) [4 5 7]' A(:,2)]; A = sum(diag(A))"},
            {"question": "The command linspace(a, b, n) generates a row vector of n equally spaced points between a and b. Use colon notation to write an alternative one-line command to generate the same vector. Test your formulation for a = −3, b = 5, n = 6."},
        ),
    },
    4: {
        "source": "Chapra · Chapter 2 problems (printed p. 49)",
        "items": (
            {"question": "The following matrix is entered in MATLAB: >> A = [3 2 1; 0:0.5:1; linspace(6, 8, 3)]. (a) Write out the resulting matrix. (b) Use colon notation to write a single-line MATLAB command to generate the middle row."},
            {"question": "Write MATLAB equations to compute a vector of y values using y = (6t³ − 3t − 4)/(3t²) for a range of t."},
        ),
    },
    5: {
        "source": "Chapra · Chapter 6 problems (printed p. 191)",
        "items": (
            {"question": "Employ fixed-point iteration to locate the root of f(x) = sin(√x) − x. Use an initial guess of x0 = 0.5 and iterate until εa ≤ 0.01%. Verify that the process is linearly convergent."},
            {"question": "Use (a) fixed-point iteration and (b) the Newton-Raphson method to determine a root of f(x) = −0.9x² + 1.7x + 2."},
            {"question": "The “divide and average” method for approximating the square root of any positive number a uses x(i+1) = (xi + a/xi)/2. Prove that this formula is based on the Newton-Raphson algorithm."},
        ),
    },
    6: {
        "source": "Chapra · Chapter 9 problems (printed p. 270)",
        "items": (
            {"question": "Use the graphical method to solve 4x1 − 8x2 = −24 and x1 + 6x2 = 34. Check your results by substituting them back into the equations."},
            {"question": "Given −1.1x1 + 10x2 = 120 and −2x1 + 17.4x2 = 174: (a) solve graphically and check your results; (b) solve by Gauss elimination with partial pivoting."},
            {"question": "Given 2x1 − 6x2 − x3 = −38, −3x1 − x2 + 7x3 = −34, and −8x1 + x2 − 2x3 = −20: solve by Gauss elimination with partial pivoting and use the diagonal elements to calculate the determinant."},
        ),
    },
    7: {
        "source": "Chapra · Chapter 13 problems (printed p. 340)",
        "items": (
            {"question": "Use the power method to determine the highest eigenvalue and corresponding eigenvector for the matrix [2 − λ, 8, 10; 8, 4 − λ, 5; 10, 5, 7 − λ]."},
            {"question": "Use the power method to determine the lowest eigenvalue and corresponding eigenvector for the matrix in the previous problem."},
            {"question": "Repeat Example 13.1 for three masses with m's = 40 kg and k's = 240 N/m. Produce a plot to identify the principal modes of vibration."},
        ),
    },
}


def practice_exercises(course, topic):
    """Return the exercise section for a course topic, or ``None``."""
    return PRACTICE_EXERCISES.get(course, {}).get(topic)


def reading_exercises(course, module):
    """Return the exercise section for a reading module, or ``None``."""
    if course == "csc307":
        return CSC307_READING_EXERCISES.get(module)
    return None

