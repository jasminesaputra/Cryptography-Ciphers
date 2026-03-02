
PROJECT: CLASSIC CRYPTOGRAPHY WEB-BASED CALCULATOR
SEMESTER: GENAP 2025/2026
============================================================

1. PROJECT OVERVIEW
This application is a Streamlit-based encryption and decryption suite 
implementing five classic cryptographic algorithms:
a) Vigenere Cipher Standard
b) Affine Cipher
c) Playfair Cipher
d) Hill Cipher (2x2 Matrix)
e) Enigma Machine (M3 Simulation)

2. SYSTEM LOGIC & ALGORITHMS

--- Vigenere Cipher ---
- Logic: Uses a keyword to apply a shifting Caesar cipher to each letter.
- Formula: Ci = (Pi + Ki) mod 26.
- Implementation: Text is cleaned to A-Z, the key is repeated to match length,
  and numeric indices are summed or subtracted for En/Decryption.

--- Affine Cipher ---
- Logic: A monoalphabetic substitution using a linear function.
- Formula: E(x) = (ax + b) mod 26.
- Implementation: Validates that 'a' is coprime to 26. Uses Extended Euclidean 
  Algorithm to find the modular inverse for decryption.

--- Playfair Cipher ---
- Logic: Substitutes pairs of letters (digraphs) using a 5x5 matrix.
- Implementation: Generates a matrix from a keyword. Handles duplicate letters 
  in pairs by inserting 'X' and swaps letters based on Rectangle, Row, or Column rules.

--- Hill Cipher ---
- Logic: Polygraphic substitution using linear algebra.
- Formula: C = K * P mod 26.
- Implementation: Uses a 2x2 matrix as the key. Decryption involves finding 
  the modular inverse of the matrix determinant and the adjugate matrix.

--- Enigma Machine ---
- Logic: Mechanical polyalphabetic substitution.
- Components: Rotors (I-V), Ring Settings, Reflector (UKW), and Plugboard.
- Implementation: Simulates the electrical path of the M3 Enigma. The 
  reflector ensures the machine is "reciprocal" (Encryption = Decryption).

3. NON-TEXT DATA PROCESSING (Images/Audio/Video/Database)
To fulfill the requirement of processing non-text files:
- The application reads the raw binary data of the file (Image, Audio, etc.).
- The bytes (values 0-255) are treated as the numeric stream.
- The mathematical logic (Shifting/XOR/Substitution) is applied to the 
  bytes instead of alphabet indices.
- The modified byte-stream is saved back to its original extension.

4. SETUP INSTRUCTIONS

Step 1: Create a Virtual Environment (venv)
   python -m venv venv

Step 2: Activate the venv
   # Windows:
   .\venv\Scripts\activate
   # Mac/Linux:
   source venv/bin/activate

Step 3: Install Dependencies
   Create a requirements.txt containing:
   - streamlit
   - pandas
   - numpy
   Then run:
   pip install -r requirements.txt

Step 4: Run the Application
   streamlit run ciphers_web.py

5. PROJECT STRUCTURE
- ciphers_web.py: Main source code containing UI and Algorithm logic.
- requirements.txt: List of necessary Python libraries.
- README.txt: Logic documentation and setup guide.

