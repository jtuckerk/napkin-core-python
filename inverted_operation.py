from operation import Operation
from hypothetical_value import get_hypothetical

class InvertedOperation(Operation):
    def __init__(self, func, original_inputs, original_output, new_output, source_op):
        self.func = func
        self.original_inputs = original_inputs
        self.original_output = original_output
        self.source_op = source_op

        self.inputs = [original_output]
        for i in original_inputs:
            if i !=new_output:
                self.inputs.append(i)
        self.output = get_hypothetical(new_output, exclude_op=source_op)
        self.run()


    def run(self):
        output_value = self.func(self.original_inputs, self.original_output)
        self.output.update(output_value)
