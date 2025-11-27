#!/usr/bin/env python3
import sys
import json
import os
import boto3

# Optional: PDF reading
try:
    import PyPDF2
except ImportError:
    PyPDF2 = None
    print("PyPDF2 not installed. Only plain text files will work.")

# Initialize Bedrock client
bedrock = boto3.Session().client("bedrock-runtime")


def extract_text_from_pdf(pdf_path):
    """
    Extracts text from a PDF file using PyPDF2.
    """
    if not PyPDF2:
        raise RuntimeError("PyPDF2 not installed.")
    text = ""
    with open(pdf_path, "rb") as f:
        reader = PyPDF2.PdfReader(f)
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text.strip()


def clean_model_output(output_text):
    """
    Strips markdown code fences from model output so it can be parsed as JSON.
    """
    cleaned = output_text.strip()
    if cleaned.startswith("```json"):
        cleaned = cleaned[len("```json"):].strip()
    if cleaned.startswith("```"):
        cleaned = cleaned[3:].strip()
    if cleaned.endswith("```"):
        cleaned = cleaned[:-3].strip()
    return cleaned


def analyze_security_content(text, temperature=0.3):
    """
    Sends text to Claude Sonnet 4 model to extract structured security info.
    """
    # System prompt and instructions
    full_prompt = (
        "You are a cybersecurity expert AI. "
        "Read the text and provide structured output in JSON with the following keys: "
        "categories, risk_levels, CVEs, recommendations, references. "
        "If possible, suggest related articles or resources to learn more. "
        "Do not add unrelated info, be concise, factual, and specific.\n\n"
        f"Text:\n{text}"
    )

    messages = [
        {"role": "user", "content": [{"text": full_prompt}]}
    ]

    response = bedrock.converse(
        modelId="us.anthropic.claude-sonnet-4-20250514-v1:0",
        messages=messages,
        inferenceConfig={
            "maxTokens": 2000,
            "temperature": temperature,
            "topP": 0.9,
            "stopSequences": []
        },
    )

    output_text = response['output']['message']['content'][0]['text']

    # Clean code fences before parsing
    cleaned_text = clean_model_output(output_text)

    try:
        return json.loads(cleaned_text)
    except json.JSONDecodeError:
        # fallback: raw text if JSON parsing fails
        return {"raw_output": cleaned_text}


def main(file_path, temperature=0.3):
    """
    Main function to handle file input, call model, and save structured output.
    """
    if not os.path.isfile(file_path):
        print(f"File does not exist: {file_path}")
        return

    # Extract text based on file type
    if file_path.lower().endswith(".pdf"):
        if not PyPDF2:
            print("PDF processing not available. Install PyPDF2.")
            return
        text = extract_text_from_pdf(file_path)
    else:
        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()

    # Analyze and get structured output
    structured_output = analyze_security_content(text, temperature=float(temperature))

    # Save results to output directory
    output_file = os.path.join("output", f"summary_{os.path.basename(file_path)}.json")
    os.makedirs("output", exist_ok=True)
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(structured_output, f, indent=4)

    print(f"Structured security summary saved to: {output_file}")
    print(json.dumps(structured_output, indent=4))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 summarize.py <file_path> [temperature]")
        sys.exit(1)

    file_arg = sys.argv[1]
    temp_arg = sys.argv[2] if len(sys.argv) > 2 else 0.3

    main(file_arg, temp_arg)
