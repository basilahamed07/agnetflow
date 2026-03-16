from __future__ import annotations

import json

from openai import AzureOpenAI

from app.core.config import settings
from app.models.extracted_item import ExtractedItem
from app.models.submission import Submission

PROMPT = """You are a senior business analyst writing a detailed Business Requirements Document (BRD).

Your job is to generate a BRD ONLY for the selected requirement records provided below.

Critical grounding rules:
- The selected items are the source of truth for the BRD.
- Use the source excerpt only to clarify or strengthen the wording of the selected items.
- Do not describe the requirements-management platform, this software project, the admin/BA workflow, or any generic system unless the selected items explicitly refer to them.
- Do not introduce unrelated capabilities, modules, or features.
- Every requirement in the BRD must trace back to one of the selected items.
- If information is missing, state it as an assumption or open question instead of inventing specifics.

Write the BRD in Markdown.

Document requirements:
- Write in clear, formal business language.
- Make the document detailed and readable.
- Include the following sections:
  1. Business Requirements Document
  2. Document Control
  3. Executive Summary
  4. Source Summary
  5. Business Context
  6. Problem Statement
  7. Objectives
  8. In Scope
  9. Out of Scope
  10. Stakeholders
  11. Functional Requirements
  12. Business Rules
  13. Assumptions
  14. Dependencies
  15. Risks
  16. Acceptance Criteria Summary
  17. Traceability Matrix
  18. Open Questions
- In the Functional Requirements section, create one subsection for each selected item and preserve its selected order.
- For each selected item include:
  - title
  - detailed business description
  - business context
  - business rationale
  - acceptance criteria
  - source traceability reference
- Use bullet lists when helpful.
- Do not wrap the output in code fences.

Submission metadata:
{submission_json}

Selected items:
{items_json}

Source excerpt:
{source_excerpt}
"""


def generate_brd_markdown(submission: Submission, selected_items: list[ExtractedItem]) -> str:
    source_excerpt = submission.raw_text[: settings.brd_generation_chunk_chars]
    payload_items = [
        {
            "id": item.id,
            "selected_order": item.selected_order,
            "title": item.title,
            "description": item.description,
            "context": item.context,
        }
        for item in selected_items
    ]
    submission_payload = {
        "id": submission.id,
        "source_type": submission.source_type,
        "source_name": submission.email_subject or submission.original_filename or f"Submission {submission.id}",
    }

    if (
        settings.azure_openai_api_key
        and settings.azure_openai_endpoint
        and settings.azure_openai_chat_deployment
    ):
        try:
            client = AzureOpenAI(
                api_key=settings.azure_openai_api_key,
                api_version=settings.azure_openai_api_version,
                azure_endpoint=settings.azure_openai_endpoint,
            )
            response = client.chat.completions.create(
                model=settings.azure_openai_chat_deployment,
                temperature=0.2,
                messages=[
                    {
                        "role": "user",
                        "content": PROMPT.format(
                            submission_json=json.dumps(submission_payload, indent=2),
                            items_json=json.dumps(payload_items, indent=2),
                            source_excerpt=source_excerpt,
                        ),
                    }
                ],
            )
            content = (response.choices[0].message.content or "").strip()
            if content:
                return content
        except Exception:
            pass

    return _fallback_brd_markdown(submission, selected_items)


def _fallback_brd_markdown(submission: Submission, selected_items: list[ExtractedItem]) -> str:
    source_name = submission.email_subject or submission.original_filename or f"Submission {submission.id}"
    objective_lines = "\n".join(
        f"- Establish and approve the business requirement for {item.title}."
        for item in selected_items
    )
    in_scope_lines = "\n".join(
        f"- {item.title}: {item.description}"
        for item in selected_items
    )
    requirements_blocks: list[str] = []
    business_rules = [
        "- Only the selected requirement records are considered in scope for this BRD version.",
        "- Each approved requirement must remain traceable to the uploaded submission and selected extracted item.",
        "- Any wording changes during review must preserve the original business intent captured in the selected records.",
    ]
    assumptions = [
        "- The selected records represent the highest-priority business needs from the submission.",
        "- Additional technical, non-functional, and implementation details will be defined later if required.",
        "- Stakeholders will review this BRD and confirm whether more business constraints need to be added.",
    ]
    dependencies = [
        "- Availability of business stakeholders to review and approve the selected requirements.",
        "- Access to the originating business process, document owners, or requestors for clarification.",
    ]
    risks = [
        "- Some selected records may still contain ambiguity if the original source was brief or incomplete.",
        "- If stakeholders interpret the selected items differently, the BRD may require revision before approval.",
    ]
    open_questions = [
        "- Which stakeholder group owns approval for each selected requirement?",
        "- Are there policy, compliance, reporting, or operational constraints not yet reflected in the selected records?",
    ]
    source_summary_lines = "\n".join(
        f"- Selected item {index}: {item.title} | {item.description}"
        for index, item in enumerate(selected_items, start=1)
    )
    traceability_rows: list[str] = []

    for index, item in enumerate(selected_items, start=1):
        requirement_id = f"FR-{index:02d}"
        traceability_id = f"SEL-{item.id}"
        acceptance = "\n".join(
            [
                f"- Stakeholders confirm that {item.title} addresses the intended business need.",
                f"- The requirement remains aligned with the selected source context: {item.context or item.description}",
                f"- The business outcome for {item.title} can be reviewed and accepted against agreed expectations.",
            ]
        )
        requirement_block = (
            f"### {requirement_id} - {item.title}\n"
            f"**Description**\n{item.description}\n\n"
            f"**Business Context**\n{item.context or item.description}\n\n"
            f"**Business Rationale**\n"
            f"This requirement is included because the selected submission data indicates a business need around {item.title.lower()}.\n\n"
            f"**Source Traceability**\n"
            f"- Submission ID: {submission.id}\n"
            f"- Selected Record ID: {traceability_id}\n"
            f"- Selected Order: {index}\n\n"
            f"**Acceptance Criteria**\n{acceptance}"
        )
        requirements_blocks.append(requirement_block)
        traceability_rows.append(
            f"- {requirement_id} -> Submission {submission.id} / {traceability_id} / {item.title}"
        )

    executive_summary = (
        f"This Business Requirements Document is based exclusively on the selected requirement records extracted from {source_name}. "
        "It turns those selected records into a structured business document for review, clarification, approval, and downstream planning."
    )

    return (
        f"# Business Requirements Document - {source_name}\n\n"
        f"## 1. Document Control\n"
        f"- Submission ID: {submission.id}\n"
        f"- Source Type: {submission.source_type.title()}\n"
        f"- Source Name: {source_name}\n\n"
        f"## 2. Executive Summary\n{executive_summary}\n\n"
        f"## 3. Source Summary\n{source_summary_lines}\n\n"
        f"## 4. Business Context\n"
        f"The uploaded source has been analyzed and a subset of requirement candidates has been intentionally selected for this BRD. "
        f"This document focuses only on those selected records and formalizes them into business requirements that stakeholders can review and approve.\n\n"
        f"## 5. Problem Statement\n"
        f"The selected records indicate business needs that require formal definition so that the intended outcomes, scope boundaries, and review criteria are clear before implementation begins.\n\n"
        f"## 6. Objectives\n{objective_lines}\n\n"
        f"## 7. In Scope\n{in_scope_lines}\n\n"
        f"## 8. Out of Scope\n"
        f"- Any extracted item that was not selected for this BRD.\n"
        f"- Detailed technical architecture, implementation design, and delivery planning.\n"
        f"- Team assignment, sprint planning, and workload management.\n\n"
        f"## 9. Stakeholders\n"
        f"- Business Analyst\n- Business Owner or Requestor\n- Process Owner\n- Review and Approval Stakeholders\n\n"
        f"## 10. Functional Requirements\n\n" + "\n\n".join(requirements_blocks) + "\n\n"
        f"## 11. Business Rules\n" + "\n".join(business_rules) + "\n\n"
        f"## 12. Assumptions\n" + "\n".join(assumptions) + "\n\n"
        f"## 13. Dependencies\n" + "\n".join(dependencies) + "\n\n"
        f"## 14. Risks\n" + "\n".join(risks) + "\n\n"
        f"## 15. Acceptance Criteria Summary\n"
        f"- Each selected requirement must be reviewed and approved by the relevant stakeholders.\n"
        f"- Each requirement must remain traceable to the selected source records in the database.\n"
        f"- Any ambiguity identified during review must be resolved before implementation begins.\n\n"
        f"## 16. Traceability Matrix\n" + "\n".join(traceability_rows) + "\n\n"
        f"## 17. Open Questions\n" + "\n".join(open_questions)
    )
