from __future__ import annotations


id_counter=0

class Value:

    def __init__(self, value, output_of=None):
        global id_counter
        self.value=value
        self.id=id_counter
        id_counter+=1

        self.input_to=[]
        self.output_of=output_of

    def update(self, value):
        self.value=value
        # run operations this is an input to
        for i in self.input_to:
            i.run()


    def __str__(self):
        return str(self.value)
    def __repr__(self):
        return str(self)

    def show_downstream(self,level=0):
        print("\t"*level + str(self))
        level+=1
        for i in self.input_to:
            i.show_downstream(level=level)
