from langgraph.graph import StateGraph, START, END
from typing import TypeDict

#defined state
class BMIState(TypedDict):
  weight_kg: float
  height_m: float
  bmi: float

def calculate_bmi(state: BMIState) -> BMIState:
  weight = state['weight_kg']
  height = state['height_m']
  bmi = weight / (height**2)
  state['bmi'] = round(bmi,2)

#define you graph
graph = StateGraph(BMIState)

#add node to your graph
graph.add_node('calculate_bmi', calculate_bmi)

#add edges to your graph
graph.add_edge(START, 'calculate_bmi')
graph.add_edge('calculate_bmi', END)

#compile the graph
bmi_compiled = graph.compile()

#execute the graph
initial_state = {'weight_kg': 64, 'height_m': 1.52}
final_state = bmi_compiled.invoke(initial_state)
print(final_state)
