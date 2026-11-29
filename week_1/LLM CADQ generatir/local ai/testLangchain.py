from langchain_ollama import ChatOllama
import textwrap

# Initialize the model
description: str = input("Enter a description of the 3D CAD part to generate: ")
llm = ChatOllama(
    model="gemma4:12b",
    #system_prompt=
    temperature=0.1,
)

# Simple invocation
response = llm.invoke(f"""You are a Python CadQuery script generator. Output ONLY valid, directly executable Python code. Do NOT include markdown code fences, backticks, comments outside code, or explanatory text before or after the code.

Task: Generate a CadQuery script that builds the 3D CAD part described below and exports it as a STEP file named "model.step".

Requirements:
- Import cadquery as cq.
- Build the geometry using clean, valid CadQuery operations.
- Assign the final solid or assembly to a variable named `result`.
- Export `result` to "model.step" using `cq.exporters.export(result, "model.step")`.
- Use millimeters as the default unit and realistic dimensions when exact sizes are omitted.
- Avoid non-existent methods or external files.

CAD Description:
{description}
""")
code = textwrap.dedent(response.content)
with open("CQcodegenerated.py", "w", encoding="utf-8") as file:
    file.write(code)
