from langgraph.graph import StateGraph, START, END
from typing import TypeDict,Annotated
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field
from dotenv import load_dotenv
import operator

load_dotenv()

model = ChatOpenAI(model="gpt-4o-mini", temperature=0)


class EvaluationSchema(BaseModel):
  evaluation: str = Field(description="The evaluation of the essay")
  score: int = Field(description="The score of the essay out of 10", ge=0, le=10)
  feedback: str = Field(description="The feedback on the essay")

model_with_schema = model.with_structured_output(EvaluationSchema)

essay = """India in the Age of AI
As the world enters a transformative era defined by artificial intelligence (AI), India stands at a critical juncture — one where it can either emerge as a global leader in AI innovation or risk falling behind in the technology race. The age of AI brings with it immense promise as well as unprecedented challenges, and how India navigates this landscape will shape its socio-economic and geopolitical future.

India's strengths in the AI domain are rooted in its vast pool of skilled engineers, a thriving IT industry, and a growing startup ecosystem. With over 5 million STEM graduates annually and a burgeoning base of AI researchers, India possesses the intellectual capital required to build cutting-edge AI systems. Institutions like IITs, IIITs, and IISc have begun fostering AI research, while private players such as TCS, Infosys, and Wipro are integrating AI into their global services. In 2020, the government launched the National AI Strategy (AI for All) with a focus on inclusive growth, aiming to leverage AI in healthcare, agriculture, education, and smart mobility.

One of the most promising applications of AI in India lies in agriculture, where predictive analytics can guide farmers on optimal sowing times, weather forecasts, and pest control. In healthcare, AI-powered diagnostics can help address India’s doctor-patient ratio crisis, particularly in rural areas. Educational platforms are increasingly using AI to personalize learning paths, while smart governance tools are helping improve public service delivery and fraud detection.

However, the path to AI-led growth is riddled with challenges. Chief among them is the digital divide. While metropolitan cities may embrace AI-driven solutions, rural India continues to struggle with basic internet access and digital literacy. The risk of job displacement due to automation also looms large, especially for low-skilled workers. Without effective skilling and re-skilling programs, AI could exacerbate existing socio-economic inequalities.

Another pressing concern is data privacy and ethics. As AI systems rely heavily on vast datasets, ensuring that personal data is used transparently and responsibly becomes vital. India is still shaping its data protection laws, and in the absence of a strong regulatory framework, AI systems may risk misuse or bias.

To harness AI responsibly, India must adopt a multi-stakeholder approach involving the government, academia, industry, and civil society. Policies should promote open datasets, encourage responsible innovation, and ensure ethical AI practices. There is also a need for international collaboration, particularly with countries leading in AI research, to gain strategic advantage and ensure interoperability in global systems.

India’s demographic dividend, when paired with responsible AI adoption, can unlock massive economic growth, improve governance, and uplift marginalized communities. But this vision will only materialize if AI is seen not merely as a tool for automation, but as an enabler of human-centered development.

In conclusion, India in the age of AI is a story in the making — one of opportunity, responsibility, and transformation. The decisions we make today will not just determine India’s AI trajectory, but also its future as an inclusive, equitable, and innovation-driven society."""

prompt = f'Evaluate the language quality of the following essay and provide a feedback and assign a score out of 10 \n {essay}'
structured_model.invoke(prompt).feedback
structured_model.invoke(prompt).score

class EssayEvaluationState(TypeDict):
  essay: str
  language_feedback: str
  analysis_feedback: str
  clarity_feedback: str
  overall_feedback: str
  indivisual_scores: Annotated[list[int], operator.add]
  average_score: float
  
#evaluate the language quality
def evaluate_language(state: EssayEvaluationState):
  language_feedback = structured_model.invoke(f'Evaluate the language quality of the following essay and provide a feedback and assign a score out of 10 \n {state['essay']}').feedback
  indivisual_scores = [structured_model.invoke(f'Evaluate the language quality of the following essay and provide a feedback and assign a score out of 10 \n {state['essay']}').score]
  return {'language_feedback': language_feedback, 'indivisual_scores': indivisual_scores}
  average_score = sum(indivisual_scores) / len(indivisual_scores)
  return {'average_score': average_score}

#evaluate the analysis
def evaluate_analysis(state: EssayEvaluationState):
  analysis_feedback = structured_model.invoke(f'Evaluate the analysis of the following essay and provide a feedback and assign a score out of 10 \n {state['essay']}').feedback
  indivisual_scores = [structured_model.invoke(f'Evaluate the analysis of the following essay and provide a feedback and assign a score out of 10 \n {state['essay']}').score]
  return {'analysis_feedback': analysis_feedback, 'indivisual_scores': indivisual_scores}
  average_score = sum(indivisual_scores) / len(indivisual_scores)
  return {'average_score': average_score}

#evaluate the clarity
def evaluate_clarity(state: EssayEvaluationState):
  clarity_feedback = structured_model.invoke(f'Evaluate the clarity of the following essay and provide a feedback and assign a score out of 10 \n {state['essay']}').feedback
  indivisual_scores = [structured_model.invoke(f'Evaluate the clarity of the following essay and provide a feedback and assign a score out of 10 \n {state['essay']}').score]
  return {'clarity_feedback': clarity_feedback, 'indivisual_scores': indivisual_scores}
  average_score = sum(indivisual_scores) / len(indivisual_scores)
  return {'average_score': average_score}

#final evaluation
def final_evaluation(state: EssayEvaluationState):
  overall_feedback = structured_model.invoke(f'Evaluate the overall quality of the following essay and provide a feedback and assign a score out of 10 \n {state['essay']}').feedback
  indivisual_scores = [structured_model.invoke(f'Evaluate the overall quality of the following essay and provide a feedback and assign a score out of 10 \n {state['essay']}').score]
  return {'overall_feedback': overall_feedback, 'indivisual_scores': indivisual_scores}
  average_score = sum(indivisual_scores) / len(indivisual_scores)
  return {'average_score': average_score}

graph = StateGraph(EssayEvaluationState)

graph.add_node('evaluate_language', evaluate_language)
graph.add_node('evaluate_analysis', evaluate_analysis)
graph.add_node('evaluate_clarity', evaluate_clarity)
graph.add_node('final_evaluation', final_evaluation)

graph.add_edge(START, 'evaluate_language')
graph.add_edge(START, 'evaluate_analysis')
graph.add_edge(START, 'evaluate_clarity')
graph.add_edge('evaluate_language', 'final_evaluation')
graph.add_edge('evaluate_analysis', 'final_evaluation')
graph.add_edge('evaluate_clarity', 'final_evaluation')
graph.add_edge('final_evaluation', END)

workflow = graph.compile()

initial_state = {
  'essay': essay
}