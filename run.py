from value import Value
from multiply import Multiply
from divide import Divide
from power import Power
from hypothetical_value import get_hypothetical

# v0 = Value(3)
# v1 = Value(5)

# op1 = Multiply([v0, v1])

# v2 = op1.output

# v3 = Value(0.5)

# op2 = Multiply([v2, v3])
# v4 = op2.output

# v5 = Value(2)

# op3 = Divide([v2, v5])

# op1.run()
# op2.run()
# op3.run()

# v6=op3.output

# v4h = get_hypothetical(v4)

# print(v4h.input_to[0].output.input_to[1].output.of_value.show_downstream())
# v6h = get_hypothetical(v6)
# print("AAAAAAAAAAAAAAAAAAAAAAA")
# v4h.show_downstream()
# v4h.update(20)
# print("BBBBBBBBBBBBBBBBBBBBB")
# v4h.show_downstream()

# print("OOOOOOOO", v4h.input_to[0].output.input_to[1])

# v4h.input_to[0].output.input_to[1].output.apply_value_to_source()

# print(v4h.input_to[0].output.input_to[1].output.of_value.show_downstream())

# v4h.update(40)

# v4h.input_to[0].output.apply_value_to_source()


# print(v6h.input_to[1].output)
# v6h.update(10)
# print(v6h.input_to[1].output)

# v6h.input_to[1].output.apply_value_to_source()
# v0.show_downstream()

# v0 = Value(3)
# v1 = Value(5)

# op1 = Multiply([v0,v1])
# op1.run()
# v2 = op1.output

# op2= Divide([v0,v1])
# op2.run()
# v3 = op2.output

# v3h = get_hypothetical(v3)

# v3h.update(12)
# v3h.input_to[0].output.apply_value_to_source()

# v3h.show_downstream()

# v0 = Value(4.6)
# v1 = Value(3.2)
# v2 = Value(1300)
# v3 = Value(9)

# v4 = Divide([v0,v1]).output
# v5 = Multiply([v2, v3]).output

# v6= Divide([v5, v4]).output



# h = get_hypothetical(v6)
# print(h.show_downstream())

# h.update(7000)
# print(h.show_downstream())

principle = Value(100000)
rate = Value(1.08)
years = Value(5)

int_op = Power([rate, years])
int_op.run()

mult = Multiply([principle, int_op.output])
mult.run()
result = mult.output

hyp_result = get_hypothetical(result)
hyp_result.show_downstream()
