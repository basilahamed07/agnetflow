from app.services.ai.extraction_service import extract_requirements


def run_extraction_workflow(document_text: str) -> list[dict]:
    return extract_requirements(document_text)
