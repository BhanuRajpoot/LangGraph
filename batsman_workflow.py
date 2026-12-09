from langgraph.graph import StateGraph, START, END
from typing import TypeDict

class BatsmanState(TypeDict):
  #input variables
  runs: int
  balls: int
  fours: int
  sixes: int

  #output variables
  strike_rate: float
  bpb: float
  boundry_percentage: float
  summary: str

def calculate_strike_rate(state: BatsmanState):
  strike_rate = (state['runs'] / state['balls']) * 100
  return {'strike_rate': strike_rate}

def calculate_bpb(state: BatsmanState):
  bpb = state['balls'] / (state['fours'] + state['sixes'])
  return {'bpb': bpb}

def calculate_boundry_percentage(state: BatsmanState):
  boundry_runs = (state['fours'] * 4) + (state['sixes'] * 6)
  boundry_percentage = (boundry_runs / state['runs']) * 100
  return {'boundry_percentage': boundry_percentage}

def calculate_summary(state: BatsmanState):
  summary = f"The batsman has scored {state['runs']} runs in {state['balls']} balls. The strike rate is {state['strike_rate']} and the boundary percentage is {state['boundry_percentage']}."
  return {'summary': summary}

graph = StateGraph(BatsmanState)

graph.add_node('calculate_strike_rate', calculate_strike_rate)
graph.add_node('calculate_bpb', calculate_bpb)
graph.add_node('calculate_boundry_percentage', calculate_boundry_percentage)
graph.add_node('calculate_summary', calculate_summary)

#add edges
graph.add_edge(START, 'calculate_strike_rate')
graph.add_edge(START, 'calculate_bpb')
graph.add_edge(START, 'calculate_boundry_percentage')
graph.add_edge('calculate_boundry_percentage', 'calculate_summary')
graph.add_edge('calculate_bpb', 'calculate_summary')
graph.add_edge('calculate_strike_rate', 'calculate_summary')
graph.add_edge('calculate_summary', END)

#compile
workflow = graph.compile() 

#print the graph
#print(workflow.get_graph().draw_mermaid_png())
#execute
intial_state = {
  'runs': 100,
  'balls': 100,
  'fours': 10,
  'sixes': 10
}

final_state = workflow.invoke(intial_state)

print(final_state['summary'])