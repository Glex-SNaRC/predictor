from random import choice

class WordPredictor:
    def __init__(self, fileword, word_end = '_'):
        words = open(fileword).read().split('\n')
        self.WORD_END = word_end
        # adding symbol to indicate word end
        words = [word + self.WORD_END for word in words]
        # now we build graph of dependencies:
        #   for each letter we count frequency of letters after it
        #   so we can build word by predicting next letter
        self.starters = {}
        self.predict = {}
        for word in words:
            if word[0] not in self.starters.keys():
                self.starters[word[0]] = 0
            self.starters[word[0]] += 1
            for i in range(len(word)-1):
                # letter cannot be WORD_END, but next_letter can
                letter, next_letter = word[i], word[i+1]
                if letter != self.WORD_END and letter not in self.predict.keys():
                    self.predict[letter] = {}
                if next_letter not in self.predict[letter].keys():
                    self.predict[letter][next_letter] = 0
                self.predict[letter][next_letter] += 1
        self.l_bound, self.u_bound = None, None
        for word in words:
            rarity = self.rarity(word[:-1])
            if self.l_bound == None or self.l_bound > rarity:
                self.l_bound = rarity
            if self.u_bound == None or self.u_bound < rarity:
                self.u_bound = rarity
    
    # show dictionary of dependencies
    def show(self):
        for key in sorted(self.predict.keys()):
            print(key, sorted(self.predict[key].items()))
    
    # choose random key from dictionary (values are weights)
    def choose_from(self, options):
        pool = ''
        for item in options.items():
            pool += item[0]*item[1]
        return choice(pool)
    
    # generate random word
    def word(self):
        word = ''
        current = self.choose_from(self.starters)
        while current != self.WORD_END:
            word += current
            current = self.choose_from(self.predict[current])
        return word
    
    # caclucate probability of the given word
    def chance(self, word):
        word_ = word + self.WORD_END
        chance = 1.0 * self.starters[word_[0]] / sum(self.starters.values())
        for i in range(len(word)):
            chance *= self.predict[word_[i]][word_[i+1]] / sum(self.predict[word_[i]].values())
        return chance
    
    # caclucate rarity of the given word
    def rarity(self, word):
        return round(1/self.chance(word))
    
    # generate random word with rarity in given borders
    def word_in_bounds(self, rarity_min, rarity_max):
        word = self.word()
        while self.rarity(word) not in range(rarity_min, rarity_max):
            word = self.word()
        return word

    # main method for external usage
    # use bounds to set extreme rarities of input words as borders
    # use med to generate 3 words, sort them by rarity and return medium one 
    def new_word(self, bounds=True, med=True):
        if bounds:
            if med:
                words = sorted([self.word_in_bounds(self.l_bound, self.u_bound) for i in range(3)], key=lambda x: len(x) )
                return words[1]
            else:
                return self.word_in_bounds(self.l_bound, self.u_bound)
        else:
            if med:
                words = sorted([self.word() for i in range(3)], key=lambda x: len(x) )
                return words[1]
            else:
                return self.word()