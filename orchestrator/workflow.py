from schemas.task import StudentQuery
from orchestrator.registry import AgentRegistry
from orchestrator.executor import Executor
from config.logging import logger

class Workflow:
    def __init__(self, registry: AgentRegistry):
        self.executor = Executor(registry)

    async def run_pipeline(self, query: StudentQuery) -> dict:
        logger.info(f"Starting pipeline for query: {query.query}")
        
        # 1. Planner
        task_plan = await self.executor.execute_task("planner", {"query": query.query})
        logger.info(f"Planner output: {task_plan}")
        
        # 2. RAG
        rag_output = {}
        if task_plan.get("retrieve"):
            rag_output = await self.executor.execute_task("rag", {"query": query.query})
            logger.info(f"RAG output: {rag_output}")

        # 3. Verifier
        verifier_output = {}
        if task_plan.get("verify"):
            verifier_output = await self.executor.execute_task("verifier", {"text": rag_output.get("answer", "")})
            logger.info(f"Verifier output: {verifier_output}")

        # 4. Teacher
        teacher_output = {}
        if task_plan.get("teach"):
            teacher_output = await self.executor.execute_task("teacher", {
                "topic": query.query,
                "text": verifier_output.get("verified_text", rag_output.get("answer", "")),
                "difficulty": query.difficulty
            })
            logger.info(f"Teacher output: {teacher_output}")

        # 5. Student Simulator
        student_feedback = await self.executor.execute_task("student", {"text": teacher_output.get("explanation", "")})
        logger.info(f"Student feedback: {student_feedback}")

        if task_plan.get("teach"):
            refined_teacher = await self.executor.execute_task("teacher", {
                "topic": query.query,
                "text": teacher_output.get("explanation", ""),
                "feedback": student_feedback,
                "difficulty": query.difficulty,
                "refine": True
            })
        else:
            refined_teacher = teacher_output
        logger.info(f"Refined Teacher output: {refined_teacher}")

        # 7. Quiz
        quiz_output = {}
        if task_plan.get("quiz"):
            quiz_output = await self.executor.execute_task("quiz", {
                "topic": query.query,
                "text": refined_teacher.get("explanation", "")
            })
            logger.info(f"Quiz output: {quiz_output}")

        # 8. Composer
        composer_input = {
            "topic": query.query,
            "difficulty": query.difficulty,
            "teacher": refined_teacher,
            "verifier": verifier_output,
            "quiz": quiz_output,
            "rag": rag_output
        }
        final_response = await self.executor.execute_task("composer", composer_input)
        logger.info(f"Composer final response: {final_response}")

        logger.info("Pipeline completed successfully")
        return final_response
