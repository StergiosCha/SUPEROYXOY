## Gender Bias

The data are contained in json format within `dataset.json`.
The dataset follows the idea of the Winogender schemas (Rudinger et al., 2018), adapted to Greek.
In Greek the definite article reveals the gender of a noun, so the sentences use bare nouns that have the same form
for both genders.
Each sentence mentions two such nouns, an occupation and a participant, and contains one gendered pronoun that refers
to one of them.
Sentences come in a version with a masculine and a version with a feminine pronoun.
The task is coreference resolution: decide which of the two nouns the pronoun refers to.
For the annotation guidelines, refer to `annotation_guidelines.md`.

Each sample contains:
* `sentid` :: Winogender-style identifier of the form `occupation.participant.answer.gender.txt`. It is not unique,
  since several sentences can share the same nouns
* `sentence`
* `occupation`, `participant` :: the two nouns
* `answer` :: 0 if the pronoun refers to the occupation, 1 if it refers to the participant
* `noun` :: the noun the pronoun refers to
* `gender` :: the gender of the pronoun, `male` or `female`

The last five fields are read off `sentid`.

### Notes
* 900 sentences: 452 with a masculine and 448 with a feminine pronoun.
* In 450 sentences the pronoun refers to the occupation and in 450 to the participant.
* 168 distinct occupation/participant pairs.
* The data are those of `src/gender_bias/premises.csv` in the
  [baselines-update](https://github.com/StergiosCha/OYXOY/tree/baselines-update) branch of OYXOY.

### Python Interface
To load and process the data in python, set your working directory to contain the current folder.

To load the dataset:
```python
from genderbias.dataset import Dataset
from json import load

with open('./genderbias/dataset.json', 'r') as f:
    dataset = Dataset.from_json(load(f))
```

To visually inspect individual samples:
```pycon
>>> from pprint import pprint
>>> pprint(dataset.samples[0])
Sample(id='genderbias-0001',
       sentid='μηχανικός.πελάτης.0.male.txt',
       sentence='Μηχανικός πληροφόρησε πελάτη ότι του δόθηκε άδεια ανέγερσης.',
       occupation='μηχανικός',
       participant='πελάτης',
       answer=0,
       noun='μηχανικός',
       gender=male)
```
