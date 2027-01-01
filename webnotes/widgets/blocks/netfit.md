::: {.widget name="netfit" title="A neural network fits a function"}
A network with few hidden neurons $H$ cannot follow the curve. With more neurons it can.

The network has one hidden layer. It is trained for 4000 steps of Adam, a form of gradient descent, with the mean of the squared error in place of the sum of [(10.1)](#eq-10-1), to reproduce $\sin(3\pi x)$. With one to three neurons the network cannot follow the six extrema of the target, and from four neurons on it follows all of them. With more neurons the loss goes down on the whole, but not at every step of $H$. This is the statement that the architecture fixes which functions the network can represent.
:::
