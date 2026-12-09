from langgraph.graph import StateGraph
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

def calculate_strike_rate(state: BatsmanState):
  

graph = StateGraph(BatsmanState)

graph.add_node('calculate_strike_rate', calculate_strike_rate)
graph.add_node('calculate_bpb', calculate_bpb)
graph.add_node('calculate_boundry_percentage', calculate_boundry_percentage)
graph.add_node('calculate_summary', calculate_summary)
