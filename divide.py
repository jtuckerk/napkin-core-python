from __future__ import annotations
from operation import Operation
from hypothetical_value import get_hypothetical
from inverted_operation import InvertedOperation


class Divide(Operation):
    def run(self):
        # Prevent DivideisionByZero if necessary
        denominator = self.inputs[1].value
        if denominator == 0:
            self.output.update(float('inf'))
        else:
            self.output.update(self.inputs[0].value / denominator)

    def create_inverted_copies(self, alternate_output: 'HypotheticalValue') -> list[Operation]:
        possibilities = []

        inv1 = lambda inputs, output: alternate_output.value * inputs[1].value
        inv2 = lambda inputs, output: inputs[0].value / alternate_output.value

        iop1 = InvertedOperation(inv1, self.inputs, self.output, new_output=self.inputs[0], source_op=self)
        iop2 = InvertedOperation(inv2, self.inputs, self.output, new_output=self.inputs[1], source_op=self)

        possibilities.extend([iop1, iop2])
        for p in possibilities:
            alternate_output.input_to.append(p)

        return possibilities

    def __str__(self):
        return f'{self.output} = ({self.inputs[0]} / {self.inputs[1]})  '
    def __repr__(self):
        return str(self)
