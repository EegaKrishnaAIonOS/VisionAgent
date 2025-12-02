import os
from vision_agent.agent.vision_agent_coder_v2 import VisionAgentCoderV2
from vision_agent.models import AgentMessage

agent = VisionAgentCoderV2(verbose=True)

# Make media file paths robust regardless of the current working directory.
script_dir = os.path.dirname(os.path.abspath(__file__))
image_path = os.path.join(script_dir, "image.png")

if not os.path.exists(image_path):
    raise FileNotFoundError(f"Could not find file 'image.png' at {image_path}. Try running from the repo root or ensuring the file is in the quickstart/ folder.")

code_context = agent.generate_code(
    [
        AgentMessage(
            role="user",
            content="describe the image",
            media=[image_path]
        )
    ]
)

with open("source_code.py", "w") as f:
    f.write(code_context)

