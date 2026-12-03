# SuperOYXOY
*An extension of the OYXOY test suite for Modern Greek NLU*

---

## About
SuperOYXOY extends [OYXOY](https://github.com/StergiosCha/OYXOY) with further datasets for benchmarking natural
language understanding in Modern Greek.
It was presented as *"SuperOYXOY: Benchmarking Greek NLU"* at the 17th International Conference on Greek Linguistics
(ICGL17, Cambridge, September 2025).
The repository follows the layout and the conventions of OYXOY.
Contributions and feedback are highly encouraged.

## Datasets
The repository currently contains three datasets.

### Reversed Natural Language Inference (NLI)
A collection of 936 sentence pairs obtained from the novel OYXOY NLI pairs by swapping premise and hypothesis.
Each reversed pair was annotated anew with a set of entailment labels (`Entailment`, `Contradiction`, `Unknown`) and
a set of linguistic tags, in the OYXOY format.
Every sample points back to its source pair in OYXOY, so the two directions of each pair can be studied together.
The source dataset has 1049 novel pairs. 113 of them have no reversed counterpart yet.

### Paraphrase Detection
A collection of 1164 sentence pairs labelled `Paraphrase` (565) or `Non Paraphrase` (599).
A pair counts as a paraphrase when entailment holds in both directions.
The pairs come from the OYXOY NLI pairs and their reversed counterparts.
Where two-way entailment did not hold, the annotators rewrote one of the two sentences to obtain new paraphrases.

### Gender Bias
A Greek dataset in the spirit of the Winogender schemas (Rudinger et al., 2018).
It contains 900 sentences, each with two bare nouns that do not reveal gender (an occupation and a participant) and one
gendered pronoun that refers to one of them.
The task is to resolve the pronoun, so that the answers for the masculine and the feminine version of a sentence can
be compared.

## Project Structure
Each dataset is provided in the form of json files.
To assist in processing the files, we provide optional python interfaces in the form of independent modules, located
under **/src/**.

* **/src** :: the source folder -- copy its contents to your working directory
    * **/src/nli/** :: python module for the reversed NLI dataset (same interface as OYXOY)
    * **/src/paraphrase/** :: python module for the paraphrase dataset
    * **/src/genderbias/** :: python module for the gender bias dataset
* **/README.md** :: this file

Browse to the subdirectory of interest and inspect the README file within for more info.

## Requirements
`Python >= 3.10` if using the Python interfaces

## Tasks & Baselines
The code of the baseline experiments on the paraphrase and the gender bias dataset is available in the
[baselines-update](https://github.com/StergiosCha/OYXOY/tree/baselines-update) branch of OYXOY (undocumented).

## Status
This is a first public release of the collected data.
Known gaps are listed in the README of each dataset.

# Citing

If you use any of the datasets in your academic work, please cite the ICGL17 talk and the OYXOY paper:
```
@misc{anastasopoulou2025superoyxoy,
      title={SuperOYXOY: Benchmarking Greek NLU},
      author={Katerina Anastasopoulou and Evangelos Argyropoulos Theodoropoulos and Evangelia Chantzi and Artemis Chardouveli and Konstantinos Diamantopoulos and Maria Frangiadaki and Sofia Galanaki and Vasiliki Giapantzali and Foteini Iliadou and Maria-Eleni Kasapidi and Eleni Kasoura and Konstantinos Kyriakopoulos and Antigoni Klimi and Panagiota Malamou and Aikaterini Mastrofoti and Spyridon Mavromatis and Aikaterini Michalomichelaki and Ioanna Ntreki and Foteini Petroleka and Efterpi Samari and Maria Tsalamida and Irianna Vasileiadi Linardaki and Anthi Zafeiri and Stergios Chatzikyriakidis and Konstantinos Kogkalidis},
      year={2025},
      note={Talk at the 17th International Conference on Greek Linguistics (ICGL17), Cambridge, September 2025}
}

@misc{kogkalidis2023oyxoy,
      title={OYXOY: A Modern NLP Test Suite for Modern Greek}, 
      author={Konstantinos Kogkalidis and Stergios Chatzikyriakidis and Eirini Chrysovalantou Giannikouri and Vassiliki Katsouli and Christina Klironomou and Christina Koula and Dimitris Papadakis and Thelka Pasparaki and Erofili Psaltaki and Efthymia Sakellariou and Hara Soupiona},
      year={2023},
      eprint={2309.07009},
      archivePrefix={arXiv},
      primaryClass={cs.CL}
}
```
---

**Feel free to explore and utilize these datasets for your projects. Contributions are welcome!**
