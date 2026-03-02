import streamlit as st
import time
import pandas as pd
import numpy as np

st.set_page_config(layout="wide", page_title="Kriptografi Klasik")
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def clean_text(text):
    return ''.join([c for c in text.upper() if c.isalpha()])

def egcd(a, b):
    if a == 0: return (b, 0, 1)
    g, y, x = egcd(b % a, a)
    return (g, x - (b // a) * y, y)

def modInverse(a, m):
    g, x, y = egcd(a, m)
    if g != 1: return None
    return x % m

# Enigma Machine
class EnigmaMachine:
    def __init__(self, rotors, reflector, positions, rings, plugboard_str):
        self.rotor_configs = {
            "I":   "EKMFLGDQVZNTOWYHXUSPAIBRCJ",
            "II":  "AJDKSIRUXBLHWTMCQGZNPYFVOE",
            "III": "BDFHJLCPRTXVZNYEIWGAKMUSQO",
            "IV":  "ESOVPZJAYQUIRHXLNFTGKDCMWB",
            "V":   "VZBRGITYUPSDNHLXAWMJQOFECK"
        }
        self.reflectors = {
            "UKW A": "EJMZALYXVBWFCRQUONTSPIKHGD",
            "UKW B": "YRUHQSLDPXNGOKMIEBFZCWVJAT",
            "UKW C": "FVPJIAOYEDRZXWGCTKUQSBNMHL"
        }
        self.rotors = [self.rotor_configs[r] for r in rotors]
        self.reflector = self.reflectors[reflector]
        self.positions = list(positions)
        self.rings = list(rings)
        
        self.plugboard = {}
        for pair in plugboard_str.upper().split():
            if len(pair) == 2:
                self.plugboard[pair[0]] = pair[1]
                self.plugboard[pair[1]] = pair[0]

    def _rotor_map(self, char_idx, rotor_str, pos, ring, forward=True):
        shift = (pos - ring) % 26
        if forward:
            idx = (char_idx + shift) % 26
            out = (ALPHABET.index(rotor_str[idx]) - shift) % 26
        else:
            idx = (char_idx + shift) % 26
            target_char = ALPHABET[idx]
            out = (rotor_str.index(target_char) - shift) % 26
        return out % 26

    def process(self, text):
        res = ""
        for char in text:
            self.positions[2] = (self.positions[2] + 1) % 26
            if self.positions[2] == 0:
                self.positions[1] = (self.positions[1] + 1) % 26
                if self.positions[1] == 0:
                    self.positions[0] = (self.positions[0] + 1) % 26

            idx = ALPHABET.index(self.plugboard.get(char, char))

            for i in [2, 1, 0]:
                idx = self._rotor_map(idx, self.rotors[i], self.positions[i], self.rings[i], True)

            idx = ALPHABET.index(self.reflector[idx])

            for i in [0, 1, 2]:
                idx = self._rotor_map(idx, self.rotors[i], self.positions[i], self.rings[i], False)

            res_char = self.plugboard.get(ALPHABET[idx], ALPHABET[idx])
            res += res_char
        return res

#Vignere
def vigenere_page():
    st.title("🔐 Vigenere Cipher")
    col_left, col_right = st.columns([1, 2])
    with col_left:
        decrypt_mode = st.toggle("Switch to Decrypt")
        text = st.text_area("Input Text")
        key = st.text_input("Enter Key")
        run_button = st.button("Run Vigenere")
    with col_right:
        res_p, tab_p = st.empty(), st.empty()
        if run_button:
            p_text = clean_text(text)
            gen_key = ''.join(key.upper()[i % len(key)] for i in range(len(p_text)))
            result, steps = "", []
            for i, (p, k) in enumerate(zip(p_text, gen_key)):
                p_idx, k_idx = ALPHABET.index(p), ALPHABET.index(k)
                char_res = ALPHABET[(p_idx - k_idx) % 26] if decrypt_mode else ALPHABET[(p_idx + k_idx) % 26]
                result += char_res
                steps.append([i+1, p, p_idx, k, k_idx, char_res])
                res_p.success(f"Result: {result}")
                tab_p.dataframe(pd.DataFrame(steps, columns=["Step", "In", "In(n)", "Key", "K(n)", "Out"]), use_container_width=True)
                time.sleep(0.1)

#Affine
def affine_page():
    st.title("🔢 Affine Cipher")
    col_left, col_right = st.columns([1, 2])
    with col_left:
        a = st.number_input("Key 'a'", value=5)
        b = st.number_input("Key 'b'", value=8)
        mode = st.toggle("Decrypt Mode")
        text = st.text_area("Input")
        run = st.button("Run Affine")
    with col_right:
        res_p, tab_p = st.empty(), st.empty()
        if run:
            a_inv = modInverse(a, 26)
            if a_inv is None: st.error("'a' must be coprime to 26!")
            else:
                p_text = clean_text(text)
                result, steps = "", []
                for i, p in enumerate(p_text):
                    p_idx = ALPHABET.index(p)
                    res_idx = (a_inv * (p_idx - b)) % 26 if mode else (a * p_idx + b) % 26
                    char_res = ALPHABET[res_idx]
                    result += char_res
                    steps.append([i+1, p, p_idx, char_res, res_idx])
                    res_p.success(f"Result: {result}")
                    tab_p.dataframe(pd.DataFrame(steps, columns=["Step", "In", "In(n)", "Out", "Out(n)"]))
                    time.sleep(0.1)

#Playfair
def playfair_page():
    st.title("🃏 Playfair Cipher")
    col_left, col_right = st.columns([1, 2])
    with col_left:
        key = st.text_input("Key", value="KEYWORD").upper().replace("J", "I")
        text = st.text_area("Text").upper()
        mode = st.toggle("Decrypt Mode")
        run = st.button("Run Playfair")
    with col_right:
        res_p, mat_p = st.empty(), st.empty()
        if run:
            matrix_chars = ""
            for c in key + ALPHABET:
                if c not in matrix_chars and c != 'J': matrix_chars += c
            matrix = [list(matrix_chars[i:i+5]) for i in range(0, 25, 5)]
            clean_p = clean_text(text).replace("J", "I")
            if len(clean_p) % 2 != 0: clean_p += "X"
            pairs = [clean_p[i:i+2] for i in range(0, len(clean_p), 2)]
            result = ""
            def find_p(char):
                for r in range(5):
                    for c in range(5):
                        if matrix[r][c] == char: return r, c
            shift = -1 if mode else 1
            for pair in pairs:
                r1, c1 = find_p(pair[0]); r2, c2 = find_p(pair[1])
                if r1 == r2: result += matrix[r1][(c1+shift)%5] + matrix[r2][(c2+shift)%5]
                elif c1 == c2: result += matrix[(r1+shift)%5][c1] + matrix[(r2+shift)%5][c2]
                else: result += matrix[r1][c2] + matrix[r2][c1]
                res_p.success(f"Result: {result}")
                mat_p.table(matrix)
                time.sleep(0.2)

#Hill
def hill_page():
    st.title("📐 Hill Cipher")
    col_left, col_right = st.columns([1, 2])
    with col_left:
        k_str = st.text_input("Matrix Key (4 numbers)", "3 3 2 5")
        text = st.text_area("Text")
        mode = st.toggle("Decrypt Mode")
        run = st.button("Run Hill")
    with col_right:
        res_p, tab_p = st.empty(), st.empty()
        if run:
            k_vals = [int(x) for x in k_str.split()]
            K = np.array(k_vals).reshape(2,2)
            det = int(np.round(np.linalg.det(K))) % 26
            det_inv = modInverse(det, 26)
            if det_inv is None: st.error("Invertible error!"); return
            if mode:
                adj = np.array([[K[1,1], -K[0,1]], [-K[1,0], K[0,0]]])
                K = (det_inv * adj) % 26
            p_text = clean_text(text)
            if len(p_text) % 2 != 0: p_text += "X"
            result, steps = "", []
            for i in range(0, len(p_text), 2):
                vec = np.array([ALPHABET.index(p_text[i]), ALPHABET.index(p_text[i+1])])
                res_vec = np.dot(K, vec).astype(int) % 26
                pair = ALPHABET[res_vec[0]] + ALPHABET[res_vec[1]]
                result += pair
                steps.append([f"Block {i//2 + 1}", f"{p_text[i]}{p_text[i+1]}", pair])
                res_p.success(f"Result: {result}")
                tab_p.table(pd.DataFrame(steps, columns=["Block", "In", "Out"]))
                time.sleep(0.2)

#Enigma Page
def enigma_page():
    st.title("⚙️ Enigma Machine")
    col_v1, col_v2, col_v3 = st.columns([1, 2, 1])
    
    with col_v1:
        st.subheader("VIEW")
        st.markdown("**Plaintext**")
        input_text = st.text_area("Input", "RED BULL GIVES YOU WINGS", height=200)

    with col_v2:
        st.markdown("<h3 style='text-align: center;'>ENIGMA M3 SETUP</h3>", unsafe_allow_html=True)
        
        reflector_choice = st.selectbox("REFLECTOR", ["UKW A", "UKW B", "UKW C"], index=1)
        
        c1, c2, c3 = st.columns(3)
        with c1:
            r1_type = st.selectbox("R1 (Left)", ["I", "II", "III", "IV", "V"], index=0)
            r1_pos = st.number_input("Pos 1", 0, 25, 0)
            r1_ring = st.number_input("Ring 1", 0, 25, 0)
        with c2:
            r2_type = st.selectbox("R2 (Mid)", ["I", "II", "III", "IV", "V"], index=1)
            r2_pos = st.number_input("Pos 2", 0, 25, 0)
            r2_ring = st.number_input("Ring 2", 0, 25, 0)
        with c3:
            r3_type = st.selectbox("R3 (Right)", ["I", "II", "III", "IV", "V"], index=2)
            r3_pos = st.number_input("Pos 3", 0, 25, 0)
            r3_ring = st.number_input("Ring 3", 0, 25, 0)
            
        plugboard_input = st.text_input("PLUGBOARD (e.g. AB CD EF)", "BQ CR DI")
        run_btn = st.button("▶ EXECUTE ENIGMA")

    with col_v3:
        st.subheader("VIEW")
        st.markdown("**Ciphertext**")
        cipher_placeholder = st.empty()

    if run_btn:
        machine = EnigmaMachine(
            rotors=[r1_type, r2_type, r3_type],
            reflector=reflector_choice,
            positions=[r1_pos, r2_pos, r3_pos],
            rings=[r1_ring, r2_ring, r3_ring],
            plugboard_str=plugboard_input
        )
        clean_p = clean_text(input_text)
        result = machine.process(clean_p)
        cipher_placeholder.success(result)

#Navigation bar
st.sidebar.title("Navigation")
selection = st.sidebar.radio("Go to", ["Vigenere", "Affine", "Playfair", "Hill", "Enigma"])
if selection == "Vigenere": vigenere_page()
elif selection == "Affine": affine_page()
elif selection == "Playfair": playfair_page()
elif selection == "Hill": hill_page()
elif selection == "Enigma": enigma_page()