## Paraphrase Detection

The data are contained in json format within `dataset.json`.
Each sample contains two sentences and one label, `Paraphrase` or `Non Paraphrase`.
A pair is a paraphrase when each sentence entails the other.
For the annotation guidelines, refer to `annotation_guidelines.md`.

### Construction
The starting point is the OYXOY NLI dataset and its reversed version (see `../nli`).
Pairs with entailment in both directions are paraphrases.
For pairs without two-way entailment, the annotators rewrote one of the two sentences, using a set of linguistic
strategies described in the guidelines, so that entailment holds in both directions.
The remaining pairs without two-way entailment form the non-paraphrases.

### Notes
* 1164 pairs: 565 `Paraphrase`, 599 `Non Paraphrase`. No pair appears twice.
* The data are those of `src/nli/paraphrase.json` in the
  [baselines-update](https://github.com/StergiosCha/OYXOY/tree/baselines-update) branch of OYXOY, with an `id` added
  to each sample. In 9 sentences stray backslashes were replaced by the quotation marks of the OYXOY source sentence.

### Python Interface
To load and process the data in python, set your working directory to contain the current folder.

To load the dataset:
```python
from paraphrase.dataset import Dataset
from json import load

with open('./paraphrase/dataset.json', 'r') as f:
    dataset = Dataset.from_json(load(f))
```

To visually inspect individual samples:
```pycon
>>> from pprint import pprint
>>> pprint(dataset.samples[0])
Sample(id='paraphrase-0001',
       sentence_1='Ο κλόουν είχε την ικανότητα να μαγεύει και τους ενήλικους '
                  'και τα παιδιά με την εμφάνισή του.',
       sentence_2='Ο κλόουν είχε την ικανότητα να τους μαγεύει όλους με την '
                  'εμφάνισή του.',
       label=Paraphrase)
```
