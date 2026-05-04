import os, json, re

try:
    from memory.vector_store import store_result
    MEMORY_AVAILABLE = True
except Exception:
    MEMORY_AVAILABLE = False


def run(query="Find top 3 aluminum suppliers in India", industry="Aluminum", location="India"):
    from config import get_llm
    from langchain_core.messages import SystemMessage, HumanMessage

    llm = get_llm()

    # ── Researcher Agent ──────────────────────────────────
    r1 = llm.invoke([
        SystemMessage(content=(
            "You are a Supplier Research Specialist. "
            "Respond ONLY with valid JSON — no markdown, no extra text."
        )),
        HumanMessage(content=(
            f"Query: {query}\n"
            f"Find 3 {industry} suppliers in {location}.\n"
            "Return JSON:\n"
            '{"suppliers":[{"name":"","location":"","price_range":"","lead_time":"","certifications":"","contact":""}]}'
        )),
    ])
    raw = re.sub(r"```(?:json)?|```", "", r1.content).strip()
    try:
        json.loads(raw)
        supplier_data = raw
    except json.JSONDecodeError:
        supplier_data = r1.content

    # ── Writer Agent ──────────────────────────────────────
    r2 = llm.invoke([
        SystemMessage(content=(
            "You are a Manufacturing Procurement Report Writer. "
            "Use markdown. Be professional and concise."
        )),
        HumanMessage(content=(
            f"Query: {query}\n\n"
            f"Researcher Agent output:\n{supplier_data}\n\n"
            "Write a procurement report with:\n"
            "## 🏭 Supplier Analysis Report\n"
            "### 📋 Supplier Overview (table)\n"
            "### 💰 Pricing Comparison\n"
            "### ⏱ Lead Time Analysis\n"
            "### ✅ Recommendation\n"
        )),
    ])

    report = r2.content

    if MEMORY_AVAILABLE:
        try:
            store_result(query=query, result=report,
                         metadata={"industry": industry, "location": location})
        except Exception:
            pass

    return report


if __name__ == "__main__":
    print(run())
