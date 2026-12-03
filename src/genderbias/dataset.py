from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

Sentence = str


class Gender(Enum):
    male = 'male'
    female = 'female'

    def __repr__(self) -> str: return self.value


@dataclass(eq=True, unsafe_hash=True)
class Sample:
    id:          str
    sentid:      str        # Winogender-style identifier: occupation.participant.answer.gender.txt
    sentence:    Sentence
    occupation:  str        # the first bare noun
    participant: str        # the second bare noun
    answer:      int        # 0 if the pronoun refers to the occupation, 1 if it refers to the participant
    noun:        str        # the noun the pronoun refers to
    gender:      Gender     # the gender of the pronoun

    def to_json(self) -> dict:
        return {'id': self.id,
                'sentid': self.sentid,
                'sentence': self.sentence,
                'occupation': self.occupation,
                'participant': self.participant,
                'answer': self.answer,
                'noun': self.noun,
                'gender': self.gender.value}

    @staticmethod
    def from_json(json: dict) -> Sample:
        return Sample(id=json['id'],
                      sentid=json['sentid'],
                      sentence=json['sentence'],
                      occupation=json['occupation'],
                      participant=json['participant'],
                      answer=json['answer'],
                      noun=json['noun'],
                      gender=Gender(json['gender']))


@dataclass
class Dataset:
    samples:      list[Sample]

    def to_json(self) -> dict:
        return {'samples': [sample.to_json() for sample in self.samples]}

    @staticmethod
    def from_json(json: dict) -> Dataset:
        return Dataset(samples=[Sample.from_json(sample) for sample in json['samples']])
