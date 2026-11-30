
from sequence import fibonacci
from sequence.analysis import last_term

# fig = plot_sequence(fibonacci, 5, "foward")
# plt.show()

values = fibonacci(5)

lt = last_term(values)
if lt is None:
    print("Empty sequence")
else:
    print(f"Last term subtract one = {lt - 1}")
