from src.llm.llm_client import LLMClient


class KnowledgeMappingAgent:
    """
    Generates deep, complete, structured knowledge
    without graphs or visual mapping.
    """

    def __init__(self):
        self.llm = LLMClient()

    def create_knowledge_map(
        self,
        topic: str,
        subtopics=None,
        depth="basic",
        output_format="key points"
    ) -> str:
        """
        Generates full knowledge content for a topic.
        """

        depth_instruction = {
            "basic": "Explain clearly from fundamentals. Do NOT skip basics.",
            "intermediate": "Explain with examples, processes, and real-world usage.",
            "advanced": "Explain deeply with technical details, limitations, and insights."
        }.get(depth.lower(), "Explain clearly.")

        format_instruction = {
            "key points": "Use bullet points with COMPLETE explanations.",
            "paragraph": "Write well-structured paragraphs with full explanations.",
            "short notes": "Write concise but COMPLETE notes. Do not truncate."
        }.get(output_format.lower(), "Use bullet points.")

        prompt = f"""
Topic: {topic}

Instructions:
- {depth_instruction}
- Output format: {format_instruction}
- Cover ALL aspects fully.
- DO NOT summarize briefly.
- DO NOT cut information.
- Ensure logical flow and completeness.

Start now.
"""

        return self.llm.generate(prompt)