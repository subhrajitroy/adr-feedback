# ADR Principles

# Mandatory sections in an ADR

## 1. Context and Business Requirements
All ADRs should start with a context and have a section explaining the business
requirements

## 2. Non functional requirements
ADRs will need to address the following non functional requirements. If a specific NFR
is not aplicable, it should be clearly articulated explaining why the NFR is not applicable
### 1. Security
All architecture decision records should consider security as first class citizen 
and application , API , data and infra related security requirements should be clearly mentioned.
### 2. Availibility
What is the desired uptime of the aplication or system.
### 3. Compliance
Are there any implications on GDPR, HIPPA , PCIDSS or any other such compliance requirements
### 4. Cost
What is the cost of running the solution. In particular where different options are
being considered, what is the cost of the change. This includes cloud infra cost,cost of integrating with any external service , license cost of a specific tool or framework required etc. 
### 5. Performance
What is the level of performance required. Consider different aspects like 95th percentile API response time, page response times.

## 3. Recommendation
What is the final recommendation.

## 4. Rationale for the recommendation
ADR should clearly explain why the final recommendation is being made. It should show how different options are faring against the NFRs and what are the trade offs being bade.