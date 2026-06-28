# decision.py

from schemas import Intent
from schemas import Plan
from schemas import PlanStep


class DecisionLayer:

    def create_plan(
        self,
        intent: Intent,
        completed_skills: list[str] | None = None
    ) -> Plan:

        completed_skills = completed_skills or []

        if intent.goal == "career_transition":

            steps = []

            if "Python" not in completed_skills:
                steps.append(
                    PlanStep(
                        name="learn_python",
                        description="Learn Python fundamentals"
                    )
                )

            if "Pandas" not in completed_skills:
                steps.append(
                    PlanStep(
                        name="learn_pandas",
                        description="Learn Pandas"
                    )
                )

            steps.extend([
                PlanStep(
                    name="learn_numpy",
                    description="Learn NumPy"
                ),
                PlanStep(
                    name="learn_ml",
                    description="Learn Machine Learning"
                ),
                PlanStep(
                    name="learn_llms",
                    description="Learn LLMs and Prompt Engineering"
                ),
                PlanStep(
                    name="learn_rag",
                    description="Learn RAG"
                ),
                PlanStep(
                    name="learn_agents",
                    description="Learn MCP and AI Agents"
                )
            ])

            return Plan(steps=steps)

        if intent.goal == "next_learning_step":

            return Plan(
                steps=[
                    PlanStep(
                        name="suggest_next_skill",
                        description="Suggest next skill"
                    )
                ]
            )

        if intent.goal == "memory_update":

            return Plan(
                steps=[
                    PlanStep(
                        name="save_memory",
                        description="Save user memory"
                    )
                ]
            )

        return Plan(steps=[])