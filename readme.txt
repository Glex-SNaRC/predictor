WordPredictor by Гlex

random word generator based on dependencies between letters

WordPredictor trains on given array of words (as you can see in example). It builds a dictionary of dependencies, where for each letter it stores statistics of letters appeared after it. A hidden symbol will be added to indicate word`s end ('_' by default, but you can change it if needed). First letters of input words will be collected as possible initial points.

To generate new word, predictor takes random starting letter and then predicts next letter based on data from dictionary. When the hidden symbol is met - word is done!

Using dictionary of dependencies, we also can calculate "rarity" value of the given word as reciprocal for a probability of that word being generated. Each word from input is guaranteed to have a rarity value. Knowing rarity values of these, we can cut extreme cases of generated words.