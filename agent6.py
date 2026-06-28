import os
from dotenv import load_dotenv

load_dotenv()

from schemas import UserQuery
from memory import MemoryStore
from perception import PerceptionLayer
from decision import DecisionLayer
from action import ActionLayer


def run_agent(query_text: str):
    print(f"\n--- Running for query: {query_text} ---")

    query = UserQuery(text=query_text)

    memory = MemoryStore()
    perception = PerceptionLayer()
    decision = DecisionLayer()
    action = ActionLayer()

    MAX_ITERATIONS = 6
    iterations = 0
    observation = None

    while iterations < MAX_ITERATIONS:

        iterations += 1
        print(f"Iteration {iterations}...")

        intent = perception.analyze(query, observation)

        # Task already complete
        if intent.is_finished:
            print("Agent has finished its task.")
            break

        # Memory update flow
        if intent.is_memory_update:

            print(
                f"Memory update detected. Saving skills: {intent.learned_skills}"
            )

            completed_skills = (
                memory.recall("completed_skills")
                or []
            )

            if intent.learned_skills:
                completed_skills.extend(
                    intent.learned_skills
                )

            memory.remember(
                "completed_skills",
                list(set(completed_skills))
            )

            break

        # Save role if available
        if intent.current_role:
            memory.remember(
                "current_role",
                intent.current_role
            )

        completed_skills = (
            memory.recall("completed_skills")
            or []
        )

        plan = decision.create_plan(
            intent,
            completed_skills
        )

        if not plan.steps:
            print("No plan generated.")
            break

        all_success = True

        for step in plan.steps:

            result = action.execute(step)

            print(f"\nSTEP: {step.name}")
            print(
                f"OBSERVATION:\n{result.observation}"
            )

            observation = result.observation

            if not result.success:
                all_success = False

        # IMPORTANT FIX
        # Stop looping once all actions succeeded

        if all_success:
            print("\nGoal achieved.")
            break

    else:
        print(
            "Max iterations reached. Convergence limit hit."
        )


if __name__ == "__main__":

    run_agent(
        "Remember that I already know Python and Pandas"
    )

    run_agent(
        "What should I learn next? I am a Java developer and want GenAI."
    )