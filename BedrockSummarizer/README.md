

````markdown

\# Bedrock Security Summarizer



A Python-based AI tool to extract structured security information from documents using \*\*Amazon Bedrock\*\* and \*\*Claude Sonnet 4\*\*. The tool reads PDFs or plain text files, analyzes content for cybersecurity risks, and outputs structured JSON summaries including categories, risk levels, CVEs, recommendations, and references.



---



\## \*\*Table of Contents\*\*



1\. \[Problem \& Solution](#problem--solution)  

2\. \[Technical Implementation](#technical-implementation)  

3\. \[Prerequisites \& AWS Setup](#prerequisites--aws-setup)  

4\. \[Installation](#installation)  

5\. \[Usage](#usage)  

6\. \[Output](#output)  

7\. \[Scaling Strategy](#scaling-strategy)  

8\. \[Visual Documentation](#visual-documentation)  

9\. \[GitHub Repository](#github-repository)  

10\. \[References](#references)  



---



\## \*\*Problem \& Solution\*\*



\### Problem

Cybersecurity analysts and developers often deal with large volumes of reports, advisories, and research documents. Manually analyzing these for threats, vulnerabilities, and risk prioritization is time-consuming and error-prone.



\### Solution

This project uses \*\*Amazon Bedrock\*\* with the \*\*Claude Sonnet 4\*\* model to automatically:  

\- Categorize security content  

\- Identify risk levels (Critical, High, Medium, etc.)  

\- Extract CVEs  

\- Generate actionable recommendations  

\- Suggest additional learning resources  



\*\*Who benefits:\*\*  

\- Security analysts  

\- SOC teams  

\- Developers handling security reviews  

\- Students or researchers in cybersecurity  



---



\## \*\*Technical Implementation\*\*



\### AWS Services Used

| Service | Purpose |

|---------|---------|

| Amazon Bedrock | Provides foundation models like Claude Sonnet 4 for NLP tasks |

| Claude Sonnet 4 Model | Extracts structured security insights from text |

| AWS SDK for Python (`boto3`) | Connects Python scripts to Bedrock API |

| AWS IAM | Manages access and permissions for Bedrock runtime |



\### Architecture Overview

1\. User provides input text (PDF or plain text)  

2\. Python script extracts text and prepares prompt  

3\. Bedrock Runtime forwards prompt to Claude Sonnet 4 model  

4\. Model returns structured JSON output  

5\. Python script saves output in the `output/` folder  



---



\## \*\*Prerequisites \& AWS Setup\*\*



1\. \*\*AWS Account with Bedrock access\*\*  

2\. \*\*IAM User/Role\*\* with permissions:

&nbsp;  - `bedrock:InvokeModel`  

&nbsp;  - `bedrock:ListModels`  



3\. \*\*AWS Credentials Configuration\*\*  

Set up credentials via one of the following methods:

```bash

\# Option 1: Default profile

aws configure



\# Option 2: Environment variables

export AWS\_ACCESS\_KEY\_ID=<your\_access\_key>

export AWS\_SECRET\_ACCESS\_KEY=<your\_secret\_key>

export AWS\_DEFAULT\_REGION=us-east-1

````



4\. \*\*Python 3.8+ installed\*\*



---



\## \*\*Installation\*\*



Clone the repository:



```bash

git clone <your\_repo\_url>

cd BedrockSummarizer

```



Install dependencies:



```bash

pip install -r requirements.txt

```



---



\## \*\*Usage\*\*



```bash

\# Basic usage

python3 scripts/summarize.py data/sample\_report.pdf 0.3



\# Arguments

\# 1. <file\_path> : Path to PDF or text file

\# 2. \[temperature] : Optional, float (default=0.3) controlling randomness

```



---



\## \*\*Output\*\*



\* The script generates a structured JSON file in `output/`:



```

output/summary\_sample\_report.pdf.json

```



\* JSON keys include:



&nbsp; \* `categories`

&nbsp; \* `risk\_levels`

&nbsp; \* `CVEs`

&nbsp; \* `recommendations`

&nbsp; \* `references`



\* Example snippet:



```json

{

&nbsp; "categories": \["Ransomware", "Supply Chain Attacks"],

&nbsp; "risk\_levels": {"Ransomware": "High", "Supply Chain": "Critical"},

&nbsp; "CVEs": \["CVE-2020-8515", "CVE-2020-5902"],

&nbsp; "recommendations": \["Implement Zero Trust", "Update patches regularly"],

&nbsp; "references": \["https://cwe.mitre.org", "https://www.sans.org"]

}

```



---



\## \*\*Scaling Strategy\*\*



Future enhancements and scaling considerations:



\* Integrate with \*\*IDS/IPS\*\* tools to analyze alerts automatically

\* Serverless ingestion pipelines using \*\*S3 + Lambda\*\* for batch processing

\* Store historical summaries in \*\*DynamoDB\*\* for analytics

\* Alerting via \*\*SNS/EventBridge\*\* for high-risk vulnerabilities

\* Extend model to multi-modal inputs: PDFs, logs, emails, web content



---



\## \*\*Visual Documentation\*\*



Include screenshots or diagrams here:



1\. \*\*Bedrock Prompt Example:\*\* !\[Screenshot](path/to/bedrock\_prompt.png)

2\. \*\*Architecture Diagram:\*\*



```

User Input → Python Script → Bedrock Runtime → Claude Sonnet 4 → JSON Summary

```





---





