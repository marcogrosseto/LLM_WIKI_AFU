from enum import Enum

class QueryType(str, Enum):
    LOOKUP = "lookup"
    EVOLUTION = "evolution"
    COMPARISON = "comparison"
    SUMMARY = "summary"
    TRACEABILITY = "traceability"