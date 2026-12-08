
from pathlib import Path
import re

# ==========================================
# 1. LOCATE THE POLICY DOCUMENTS
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent
POLICY_FOLDER = PROJECT_ROOT / "policies"


# ==========================================
# 2. LOAD POLICY DOCUMENTS
# ==========================================

def load_policies():
    """Load all Markdown policy documents."""

    documents = []

    for file_path in POLICY_FOLDER.glob("*.md"):
        text = file_path.read_text(encoding="utf-8")

        documents.append({
            "filename": file_path.name,
            "content": text
        })

    return documents


# ==========================================
# 3. SPLIT DOCUMENTS INTO SECTIONS
# ==========================================

def split_into_chunks(document):
    """Split a policy document into smaller sections."""

    sections = re.split(
        r"(?=^#{1,3}\s)",
        document["content"],
        flags=re.MULTILINE
    )

    chunks = []

    for section in sections:
        section = section.strip()

        if not section:
            continue

        heading_match = re.match(
            r"^#{1,3}\s+(.+)",
            section
        )

        heading = (
            heading_match.group(1).strip()
            if heading_match
            else "General policy information"
        )

        chunks.append({
            "filename": document["filename"],
            "section": heading,
            "content": section
        })

    return chunks


# ==========================================
# 4. SEARCH AND RANK POLICY SECTIONS
# ==========================================

def search_policies(question, documents, top_k=3):
    """Find and rank relevant policy sections."""

    stop_words = {
        "the", "is", "a", "an", "and", "or", "to",
        "of", "in", "for", "do", "i", "my", "me",
        "what", "how", "can", "does", "are", "am",
        "should", "would", "could", "please", "you",
        "your", "it", "if", "be", "on", "at", "with",
        "happens", "person", "want", "who"
    }

    question_lower = question.lower()

    # Extract meaningful words from the question
    question_words = {
        word for word in re.findall(
            r"\b\w+\b",
            question_lower
        )
        if word not in stop_words and len(word) > 1
    }

    # Expand the question with related HR terminology
    expanded_words = set(question_words)

    # Reporting and complaints
    if "report" in question_lower or "complaint" in question_lower:
        expanded_words.update({
            "concern", "raising", "raise",
            "contact", "hr", "escalation",
            "manager", "directly", "trust"
        })

    # Remote work
    if "remote" in question_lower or "work from home" in question_lower:
        expanded_words.update({
            "remote", "working", "location",
            "approval", "request"
        })

    # Leave and holidays
    if "leave" in question_lower or "holiday" in question_lower:
        expanded_words.update({
            "annual", "days", "entitlement"
        })

    # Overtime
    if "overtime" in question_lower:
        expanded_words.update({
            "overtime", "hours", "extra",
            "additional", "manager", "approval",
            "arrangements", "exceptions", "rates",
            "pay", "compensation"
        })

    if not expanded_words:
        return []

    # Split all loaded documents into sections
    all_chunks = []

    for document in documents:
        all_chunks.extend(split_into_chunks(document))

    results = []

    # Compare each section against the question
    for chunk in all_chunks:

        content_words = set(
            re.findall(
                r"\b\w+\b",
                chunk["content"].lower()
            )
        )

        heading_words = set(
            re.findall(
                r"\b\w+\b",
                chunk["section"].lower()
            )
        )

        content_matches = expanded_words.intersection(
            content_words
        )

        heading_matches = expanded_words.intersection(
            heading_words
        )

        # Section headings receive extra weight
        score = len(content_matches) + (
            3 * len(heading_matches)
        )

        # Prioritise the escalation policy for reporting questions
        if (
            "report" in question_lower
            or "complaint" in question_lower
        ) and chunk["filename"] == "05_code_of_conduct_and_escalation.md":
            score += 5

        # Prioritise working-hours policy for overtime questions
        if (
            "overtime" in question_lower
            and chunk["filename"] == "02_working_hours_and_attendance.md"
        ):
            score += 5

        # Keep sections with sufficient relevance
        if score >= 2:
            results.append({
                "filename": chunk["filename"],
                "section": chunk["section"],
                "content": chunk["content"],
                "score": score
            })

    # Rank results from highest to lowest score
    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:top_k]
