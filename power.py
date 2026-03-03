from __future__ import annotations
from operation import Operation
from hypothetical_value import HypotheticalValue
from hypothetical_value import get_hypothetical
from inverted_operation import InvertedOperation
import math

class Power(Operation):

    def run(self):
        self.output.update(self.inputs[0].value ** self.inputs[1].value)

    def create_inverted_copies(self, alternate_output: HypotheticalValue) -> list[Operation]:
        """
        Produces all possible 'transposed' versions of this operation.
        Returns the new 'output' (which was an original input).
        """
        possibilities = []

        inv1 = lambda inputs, output: math.log(alternate_output.value, inputs[1].value)
        inv2 = lambda inputs, output: alternate_output.value ** (1 / inputs[0].value)

        iop1 = InvertedOperation(inv1, self.inputs, self.output, new_output=self.inputs[0], source_op=self)
        iop2 = InvertedOperation(inv2, self.inputs, self.output, new_output=self.inputs[1], source_op=self)

        possibilities=[iop1, iop2]
        for p in possibilities:
            alternate_output.input_to.append(p)

        return possibilities

    def __str__(self):
        return f'{self.output} = ({self.inputs[0]} X {self.inputs[1]})'
    def __repr__(self):
        return str(self)
