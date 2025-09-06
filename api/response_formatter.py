from pydantic import BaseModel,Field

class ResponseFormatter(BaseModel):
    functional_requirements_provided : bool = Field(description = "If all functional requirements have been provided")
    nfr_security: bool = Field(description = "Security related requirements")
    nfr_availibity: bool = Field(description = "Uptime related requirements")
    nfr_compliance: bool = Field(description = "Compliance related requirements")
    nfr_cost: bool = Field(description = "Cost of the solution")
    nfr_performance: bool = Field(description = "Performance related requirements")
    recommendation_given:bool = Field(description = "A final recommendation has been provided with reasons")
