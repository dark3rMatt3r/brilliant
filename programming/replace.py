#!/usr/bin/env python3

sentence = ("The most funny dragon loved to breathe fire. With the fire he would cook his breakfast, "
            "and lunch and dinner.")

sentence = sentence.replace("e", "@")
sentence = sentence.replace("a", "sushi")
sentence = sentence.replace("@", "wahwah")

print(sentence)
