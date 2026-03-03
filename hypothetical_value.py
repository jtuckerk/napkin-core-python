from __future__ import annotations
from value import Value

class HypotheticalValue(Value):
    # Used to hold modified values to potentially override values from the
    # Value they are a hypothetical of
    def __init__(self, value, editable_hypothetical=False):
        self.of_value = value
        self.editable_hypothetical=editable_hypothetical
        super().__init__(value.value)

    def set_up_as_upstream_of_all_connections(self, exclude_op=None):
        """
        Connects this node to the graph in both directions:
        1. Downstream: Operations this value feeds INTO.
        2. Upstream: Inverse operations derived from where this value came FROM.

        does not create a copy of exclude_op
        """
        # forward copies
        # if these are downstream of a root hypothetical then they are singular with updates,
        # but these could also be downstream of an inverted op and have value dependent on the hypthetical chosen
        [op.create_copy(alternate_input=self) for op in self.of_value.input_to if op != exclude_op]



        # --- 2. Upstream (The new inversion logic) ---
        if self.of_value.output_of is not None:
            # This creates inverted Ops, which ALSO auto-append to self.input_to
            self.of_value.output_of.create_inverted_copies(self)

    def apply_value_to_source(self) -> 'HypotheticalValue' | None:
        if self.input_to and any(op.output.editable_hypothetical for op in self.input_to):
            raise Exception('cannot update value with unresolved hypothetical upstream values')
        self.of_value.update(self.value)

    def __str__(self):
        if self.editable_hypothetical:
            return f'H{self.value} of v{self.of_value.id}'
        return str(self.of_value)
    def __repr__(self):
        if self.editable_hypothetical:
            return f'H{self.value} of v{self.of_value.id}'
        return str(self.of_value)

def get_hypothetical(value,exclude_op=None) -> 'HypotheticalValue':
    # Get a hypothetical copy of the current value
    # this hypothetical can be updated in order to
    # modify all of its connections, upstream and downstream.
    # exclude_op is the source operation this hypothetical is being generated from
    # it should be excluded so that when all values are being turned to downstreas
    # it is not added - since it is the new upstream
    h = HypotheticalValue(value, editable_hypothetical=True)
    h.set_up_as_upstream_of_all_connections(exclude_op=exclude_op)
    return h
