# perception.py

from schemas import UserQuery
from schemas import Intent


class PerceptionLayer:

    def analyze(
        self,
        query: UserQuery,
        observation: str | None = None
    ) -> Intent:

        text = query.text.lower()

        # User wants to save memory
        if "remember" in text:

            skills = []

            if "python" in text:
                skills.append("Python")

            if "pandas" in text:
                skills.append("Pandas")

            return Intent(
                goal="memory_update",
                current_role=None,
                target_role=None,
                is_memory_update=True,
                learned_skills=skills,
                is_finished=False
            )

        # Career transition query
        if "java developer" in text:

            return Intent(
                goal="career_transition",
                current_role="Java Developer",
                target_role="GenAI Engineer",
                is_memory_update=False,
                learned_skills=[],
                is_finished=False
            )

        # Next learning step query
        if "what should i learn next" in text:

            return Intent(
                goal="next_learning_step",
                current_role=None,
                target_role="GenAI Engineer",
                is_memory_update=False,
                learned_skills=[],
                is_finished=False
            )

        # Default
        return Intent(
            goal="unknown",
            current_role=None,
            target_role=None,
            is_memory_update=False,
            learned_skills=[],
            is_finished=False
        )