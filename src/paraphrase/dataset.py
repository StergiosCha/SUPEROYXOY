from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

Sentence = str


class Label(Enum):
    Paraphrase = 'Paraphrase'
    NonParaphrase = 'Non Paraphrase'

    def __repr__(self) -> str: return self.value


@dataclass(eq=True, unsafe_hash=True)
class Sample:
    id:         str
    sentence_1: Sentence
    sentence_2: Sentence
    label:      Label

    def to_json(self) -> dict:
        return {'id': self.id,
                'sentence_1': self.sentence_1,
                'sentence_2': self.sentence_2,
                'label': self.label.value}

    @staticmethod
    def from_json(json: dict) -> Sample:
        return Sample(id=json['id'],
                      sentence_1=json['sentence_1'],
                      sentence_2=json['sentence_2'],
                      label=Label(json['label']))


@dataclass
class Dataset:
    samples:      list[Sample]

    def to_json(self) -> dict:
        return {'samples': [sample.to_json() for sample in self.samples]}

    @staticmethod
    def from_json(json: dict) -> Dataset:
        return Dataset(samples=[Sample.from_json(sample) for sample in json['samples']])
