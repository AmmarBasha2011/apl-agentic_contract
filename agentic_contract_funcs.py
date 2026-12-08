"""مولّد تلقائياً — مكتبة agentic_contract لـ APL.

مكتبة agentic_contract للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية agentic_contract، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AGENTIC_CONTRACT_FUNCS = {
    "اجينتيك_كونتراكت_كونتراكت_ينجين": "agentic_contract.ContractEngine",
    "اجينتيك_كونتراكت_كونتراكت_ينجين_إحصاءات": "agentic_contract.ContractEngine.stats",
    "اجينتيك_كونتراكت_كونتراكت_ينجين_بوليسي_أضف": "agentic_contract.ContractEngine.policy_add",
    "اجينتيك_كونتراكت_كونتراكت_ينجين_بوليسي_تشيك": "agentic_contract.ContractEngine.policy_check",
    "اجينتيك_كونتراكت_كونتراكت_ينجين_ريسك_حد_ضبط": "agentic_contract.ContractEngine.risk_limit_set",
    "اجينتيك_كونتراكت_كونتراكت_ينجين_فيولاتيون_ريبورت": "agentic_contract.ContractEngine.violation_report",
}

AGENTIC_CONTRACT_CONSTS = {
}

IMPORT_MODULES = ['agentic_contract']
IMPORT_CHECK = r"(?<![\w.])(?:agentic_contract)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AGENTIC_CONTRACT_HELP = [
    "# agentic_contract - مكتبة agentic_contract للغة APL",
]

_AGENTIC_CONTRACT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _agentic_contract_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AGENTIC_CONTRACT_CONSTS:
        return AGENTIC_CONTRACT_CONSTS[word]
    if word in AGENTIC_CONTRACT_FUNCS:
        return AGENTIC_CONTRACT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AGENTIC_CONTRACT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AGENTIC_CONTRACT_TOKEN.sub(_agentic_contract_replace, text)
