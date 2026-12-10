from langgraph.graph import StateGraph, START, END
from typing import TypeDict, Literal
import math

class QuadraticEquationState(TypeDict):
  a: int
  b: int
  c: int

  equation: str
  discriminant: float
  result: str


def show_equation(state: QuadraticEquationState):
  return f"The equation is {state['a']}x^2 + {state['b']}x + {state['c']} = 0"

def solve_quadratic_equation(state: QuadraticEquationState):
  discriminant = state['b']**2 - 4*state['a']*state['c']
  return {'discriminant': discriminant}

def real_roots(state: QuadraticEquationState):
    root1 = (-state['b'] + math.sqrt(state['discriminant'])) / (2*state['a'])
    root2 = (-state['b'] - math.sqrt(state['discriminant'])) / (2*state['a'])
    result = f"The roots are {root1} and {root2}"
    return {'result': result}

def repeated_root(state: QuadraticEquationState):
    root = (-state['b']) / (2*state['a'])
    result = f"The root is repeated {root}"
    return {'result': result}

def no_real_solutions(state: QuadraticEquationState):
    result = "No real solutions"
    return {'result': result}

#check the discriminant and return the appropriate node
def check_discriminant(state: QuadraticEquationState):
    if state['discriminant'] > 0:
        return 'real_roots'
    elif state['discriminant'] == 0:
        return 'repeated_root'
    else:
        return 'no_real_solutions'

graph = StateGraph(QuadraticEquationState)


graph.add_node('show_equation', show_equation)
graph.add_node('solve_quadratic_equation', solve_quadratic_equation)
graph.add_node('real_roots', real_roots)
graph.add_node('repeated_root', repeated_root)
graph.add_node('no_real_solutions', no_real_solutions)


graph.add_edge(START, 'show_equation')
graph.add_edge('show_equation', 'check_discriminant')
graph.add_edge('check_discriminant', 'check_discriminant')
graph.add_edge('real_roots', END)
graph.add_edge('repeated_root', END)
graph.add_edge('no_real_solutions', END)

workflow = graph.compile()

initial_state = {
  'a': 1,
  'b': 0,
  'c': -1
}

result = workflow.invoke(initial_state)