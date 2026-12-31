import json
from collections import Counter
import os
import pickle
from config import DICT_PATH, TARGET_PATH, PATTERN_MATRIX_PATH

class PatternMatrix:
    def __init__(self):
        with open(DICT_PATH, "r") as f:
            self.dictionary = json.load(f)
        
        with open(TARGET_PATH, "r") as f:
            self.targets = json.load(f)
        
        self.G = len(self.dictionary)
        if self.G < 1:
            print("Not Valid Dictionary!")
            exit()

        self.A = len(self.targets)
        if self.A < 1:
            print("Not Valid Target!")
            exit()
            
        self.M = [[0] * self.A for _ in range(self.G)]

        if os.path.exists(PATTERN_MATRIX_PATH):
            with open(PATTERN_MATRIX_PATH, "rb") as f:
                self.M = pickle.load(f)
        else:
            self.compute_pattern_matrix(self.dictionary, self.targets, self.M)
            with open(PATTERN_MATRIX_PATH, "wb") as f:
                pickle.dump(self.M, f)

    def compute_pattern_matrix(self, dictionary, targets, M):
        for i, guess in enumerate(dictionary):
            for j, target in enumerate(targets):
                M[i][j] = self.pattern_code(guess, target)

    def pattern_code(self, guess, target):
        code_str = ['r'] * 5
        target_letter_count = Counter(target)
        # print(target_letter_count)

        for i in range(5):
            if guess[i] == target[i]:
                code_str[i] = 'g'
                target_letter_count[target[i]] -= 1
        
        for i in range(5):
            if target_letter_count[guess[i]] > 0 and code_str[i] != 'g':
                code_str[i] = 'y'
                target_letter_count[guess[i]] -= 1

        code = self.pattern_str_to_code(code_str)
        return code

    def pattern_str_to_code(self, code_str):
        code = 0
        for i in range(5):
            if code_str[i] == 'g': code += 2 * (3 ** i)
            elif code_str[i] == 'y': code += 1 * (3 ** i)
        return code
    
    def pattern_code_to_str(self, code):
        code_str = ['r'] * 5
        for i in range(4, -1, -1):
            d = code // (3 ** i)
            code -= d * (3 ** i)

            if d == 2: code_str[i] = 'g'
            elif d == 1: code_str[i] = 'y'
        return code_str