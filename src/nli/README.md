## Reversed NLI

The data are contained in json format within `reversed.json`.
Each sample is an OYXOY NLI pair (from `gold.json` of [OYXOY](https://github.com/StergiosCha/OYXOY)) with premise and
hypothesis swapped.
As in OYXOY, each sample contains a premise, a hypothesis, a non-empty set of relevant linguistic tags and a non-empty
set of possible inference labels.
Two extra fields are present: `id`, and `gold_index`, the 0-based position of the source pair in OYXOY `gold.json`.
The file uses the OYXOY format and loads with the same interface (`Dataset.from_json`).
For an explanation of the tags used, refer to `tags.py`.
The annotation guidelines are those of OYXOY (`annotation_guidelines.md` in the OYXOY repository).

### Notes
* 936 of the 1049 OYXOY pairs are covered. The remaining 113 have no reversed annotation yet.
* The sentences are taken verbatim from OYXOY. The labels and the tags are those of the reversed annotation.
* The tags were written by hand and are normalised here to the OYXOY tag names. One sample (`gold_index` 229) came 
  without a usable tag and carries the tags of its source pair.
* One pair (`gold_index` 902) was annotated twice, with the same label both times.
* Three pairs are labelled only `Entailment` in one direction and only `Contradiction` in the other (`gold_index` 187,
  468 and 927) and are worth a second look.

### Python Interface
To load and process the data in python, set your working directory to contain the current folder.

To load the dataset:
```python
from nli.dataset import Dataset
from json import load

with open('./nli/reversed.json', 'r') as f:
    dataset = Dataset.from_json(load(f))
```

To visually inspect individual samples:
```pycon
>>> from pprint import pprint
>>> pprint(dataset.samples[685])
Sample(premise='Το μάγκο δε αρέσει της Ελένης.',
       hypothesis='Στην Ελένη αρέσουν όλα τα εξωτικά φρούτα.',
       tags={Lexical Entailment:Lexical Semantics:Hyponymy,
             Logic:Quantification:Universal,
             Predicate-Argument Structure:Alternations,
             Logic:Single Negation},
       labels={Contradiction},
       id='reversed-0686',
       gold_index=769)
```

To put a reversed pair next to its source pair, load OYXOY `gold.json` with the same interface and index it with
`gold_index`.
