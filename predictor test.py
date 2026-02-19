from predictor import WordPredictor
from math import log

word_pool = 'input example.txt'
originals = open(word_pool).read().split('\n')

predictor = WordPredictor(word_pool)

maxlength = max([len(word) for word in originals])

rarity = {}

for word in originals:
    rarity[word] = predictor.rarity(word)

for word in sorted(originals, key=lambda x:rarity[x]):
    print(word + ' ' * (maxlength - len(word)), rarity[word], sep='\t')

# generation without bounds
print('\nWithout bounds and med:')
for i in range(10):
    n = predictor.new_word(bounds=False, med=False)
    print(n, ' (', predictor.rarity(n), ')', sep='')

print('\nWith only med:')
for i in range(10):
    n = predictor.new_word(bounds=False, med=True)
    print(n, ' (', predictor.rarity(n), ')', sep='')

# generation with bounds (given words will work as lower and upper bounds of rarity value)
print('\nWith only bounds:')
l_bound, u_bound = min(rarity.values()), max(rarity.values())
for i in range(10):
    n = predictor.new_word(bounds=True, med=False)
    print(n, ' (', predictor.rarity(n), ')', sep='')

print('\nWith both bounds and med:')
l_bound, u_bound = min(rarity.values()), max(rarity.values())
for i in range(10):
    n = predictor.new_word(bounds=True, med=True)
    print(n, ' (', predictor.rarity(n), ')', sep='')
