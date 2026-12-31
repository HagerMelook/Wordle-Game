from collections import defaultdict
import os
from PatternMatrixComp import PatternMatrix
import math
from config import DICT_PATH, TARGET_PATH

def wordle_solver(pattern_matrix):
    target_idx = {word: i for i, word in enumerate(pattern_matrix.targets)}
    dictionary_idx = {word: i for i, word in enumerate(pattern_matrix.dictionary)}
    C = pattern_matrix.targets

    num_trials = 6
    while(num_trials > 0):
        c_cardinality = len(C)
        # print(c_cardinality)

        entropy_w = math.log2(c_cardinality)
        entropy_y = -1.0
        best_guess = None

        if c_cardinality == 1:
            best_guess = C[0]
            entropy_y = 0.0
        else:
            for i, guess in enumerate(pattern_matrix.dictionary):
                code_counts = defaultdict(int)

                for target in C:
                    target_index = target_idx[target]
                    code = pattern_matrix.M[i][target_index]
                    code_counts[code] += 1
            
                code_probs = {code: code_count / c_cardinality for code, code_count in code_counts.items()}
                temp_y_entropy = 0.0
                for _, prob_val in code_probs.items():
                    if(prob_val > 0):
                        temp_y_entropy -= prob_val * math.log2(prob_val)

                if (temp_y_entropy > entropy_y + 1e-12):
                    best_guess = guess
                    entropy_y = temp_y_entropy

        print(f"prior entropy H(W) = {entropy_w}")
        print(f"best-guess expected feedback entropy H(Y) = {entropy_y}")
        print(f"expected posterior entropy H(W|Y) = {entropy_w - entropy_y}")
        print(f"information gain I(W;Y) = {entropy_y}")
        print(f"BEST={best_guess}")

        if(c_cardinality == 1): break
        if(num_trials > 1):
            user_guess = ""
            user_feedback = ""
            while(True):
                user_guess = input("Enter guess of 5 letters: ").strip().lower()
                if len(user_guess) == 5 and user_guess.isalpha() and user_guess in pattern_matrix.dictionary:
                    break
                else:
                    print("Not a Valid Guess!")

            while (True):
                user_feedback = input("Enter feedback of 5 letters of g or y or r: ").strip().lower()
                if len(user_feedback) == 5 and all(c in {'g', 'r', 'y'} for c in user_feedback):
                    break
                print("Not Valid! The feedback must be of length 5 and consist of g, y, r letters only\ng --> Green\ny --> Yellow\nr--> Gray")

            code_str = list(user_feedback)
            user_feedback_code = pattern_matrix.pattern_str_to_code(code_str)

            user_guess_index = dictionary_idx[user_guess]
            C = [target for target in C if pattern_matrix.M[user_guess_index][target_idx[target]] == user_feedback_code]
            if len(C) == 0:
                print("Error: Feedback inconsistent with remaining targets!")
                break
        num_trials -= 1

def main():
    if os.path.exists(DICT_PATH) and os.path.exists(TARGET_PATH):
        pattern_matrix = PatternMatrix()
        wordle_solver(pattern_matrix)
    else:
        print("The dictionary or target files not exist")
main()
