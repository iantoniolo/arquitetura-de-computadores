# -*- coding: utf-8 -*-
from math import log10

class ngram_score(object):
    def __init__(self, ngramfile, sep=' '):
        # load a file containing ngrams and counts, calculate log probabilities
        self.ngrams = {}
        with open(ngramfile, 'r', encoding='utf-8', errors='ignore') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(sep)
                if len(parts) < 2:
                    continue
                key, count = parts[0], parts[1]
                try:
                    self.ngrams[key] = int(count)
                except:
                    continue
        # infer n-gram length from any key
        self.L = len(next(iter(self.ngrams)))
        self.N = sum(self.ngrams.values())
        # calculate log probabilities
        for key in list(self.ngrams.keys()):
            self.ngrams[key] = log10(float(self.ngrams[key]) / self.N)
        self.floor = log10(0.01 / self.N)

    def score(self, text):
        # compute the score of text
        score = 0.0
        n = self.L
        g = self.ngrams.get
        for i in range(len(text) - n + 1):
            quad = text[i:i+n]
            score += g(quad, self.floor)
        return score