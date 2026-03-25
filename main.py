import os
import sys
from langchain_ollama import ChatOllama
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.messages import SystemMessage, HumanMessage

load_dotenv()

def main():
    workspace_dir = "workspace"
    files = ["SOUL.md", "USER.md"]
    system_prompt = ""

    for file_name in files:
        file_path = os.path.join(workspace_dir, file_name)
        if not os.path.exists(file_path):
            print(f"錯誤：找不到必要的檔案 {file_name}，請確認檔案已放置於 {workspace_dir} 目錄下。")
            sys.exit(1)
            
        with open(file_path, "r", encoding="utf-8") as f:
            file_content = f.read()
            # 加上標題註記
            section_title = file_name.replace(".md", "")
            system_prompt += f"=== {section_title} ===\n{file_content}\n\n"
            
    llm = ChatOpenAI(
        model="gemma3:27b",
        base_url="http://203.71.78.31:8000/v1",
        api_key="sk-12345678",
        temperature=0.0,
    )

    human_content = """
    自我介紹
    """

    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=human_content)
    ]
 
    response = llm.invoke(messages)
    print(response.content)

if __name__ == "__main__":
    main()

