from dataclasses import dataclass

from academic.domain.exceptions import GradeOutOfRangeException, InvalidLetterGradeException


@dataclass(frozen=True)
class GradeValue:
    numeric: int

    LETTER_SCALE = {
        'A+': (97, 100),
        'A': (93, 96),
        'A-': (90, 92),
        'B+': (87, 89),
        'B': (83, 86),
        'B-': (80, 82),
        'C+': (77, 79),
        'C': (73, 76),
        'C-': (70, 72),
        'D': (60, 69),
        'F': (0, 59),
    }

    def __post_init__(self):
        if not (0 <= self.numeric <= 100):
            raise GradeOutOfRangeException(f'Nota {self.numeric} fora do intervalo 0-100')

    def to_letter(self) -> str:
        for letter, (min_val, max_val) in self.LETTER_SCALE.items():
            if min_val <= self.numeric <= max_val:
                return letter
        raise GradeOutOfRangeException(f'Nota {self.numeric} fora do intervalo 0-100')

    @classmethod
    def from_letter(cls, letter: str) -> 'GradeValue':
        letter = letter.upper()
        if letter not in cls.LETTER_SCALE:
            raise InvalidLetterGradeException(f'Conceito {letter} inválido')
        _, max_val = cls.LETTER_SCALE[letter]
        return cls(numeric=max_val)
