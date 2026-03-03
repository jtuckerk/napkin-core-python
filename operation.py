from __future__ import annotations
from value import Value
from hypothetical_value import HypotheticalValue

class Operation:
    def __init__(self, inputs, output=None, auto_add_inputs=True):
        self.inputs = inputs
        self.output = output if output is not None else Value(None, output_of=self)

        if not auto_add_inputs:
            return
        for inp in self.inputs:
            inp.input_to.append(self)

        self.run()

    def run(self):
        raise NotImplementedError

    def create_copy(self, alternate_input: 'HypotheticalValue') -> 'HypotheticalValue':
        # Gets a copy of the operation replacing the Value alternate_input.of_value
        # in the inputs list. and creating a new output which is a HypotheticalValue of the original output
        new_inputs = [
            alternate_input if inp == alternate_input.of_value else inp
            for inp in self.inputs
        ]

        hyp_output = HypotheticalValue(self.output, editable_hypothetical=False)

        return type(self)(new_inputs, output=hyp_output)

    def create_inverted_copies(self, alternate_output: 'HypotheticalValue') -> list['Operation']:
        raise NotImplementedError

    def show_downstream(self, level):
        print("\t"*level + str(self))
        if self.output:
            self.output.show_downstream(level)

    def __str__(self):
        return f'{self.output} = op({", ".join([str(i) for i in self.inputs])})'
    def __repr__(self):
        return str(self)
