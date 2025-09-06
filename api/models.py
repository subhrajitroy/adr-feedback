from pydantic import BaseModel
from typing import List


class PrincipleCompliance(BaseModel):
    compliant: bool
    feedback: str


class PrincipleComplianceSet(BaseModel):
    separation_of_concerns: PrincipleCompliance
    fail_fast_and_gracefully: PrincipleCompliance
    scalability_by_design: PrincipleCompliance
    security_by_default: PrincipleCompliance
    observability_and_monitoring: PrincipleCompliance

    class Config:
        alias_generator = lambda field_name: {
            'separation_of_concerns': 'Separation of Concerns',
            'fail_fast_and_gracefully': 'Fail Fast and Gracefully',
            'scalability_by_design': 'Scalability by Design',
            'security_by_default': 'Security by Default',
            'observability_and_monitoring': 'Observability and Monitoring'
        }.get(field_name, field_name)
        populate_by_name = True


class NFRAnalysis(BaseModel):
    has_clear_nfr: bool
    nfr_feedback: str


class ADRCheckResult(BaseModel):
    compliant: bool
    score: int
    feedback: List[str]
    violations: List[str]
    principle_compliance: PrincipleComplianceSet
    nfr_analysis: NFRAnalysis