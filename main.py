from langchain_ollama import ChatOllama
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.messages import SystemMessage,HumanMessage
load_dotenv()



def main():
   
   llm = ChatOpenAI(
      model="gemma3:27b",
      base_url="http://203.71.78.31:8000/v1",
      api_key="sk-12345678",
      temperature=0.0,
   )
   messages = []
   messages.append(SystemMessage(content="""
      你是一位精通資通訊硬體架構的 Senior Data Engineer (資深資料工程師)，擅長將非結構化的產品文案精確地轉譯為標準化的數據格式。
      我們正在為一家電競筆電電商平台建立自動化產品庫。目前手邊有一段產品介紹文案，需要將其中的硬體規格提取出來，以便匯入後台資料庫進行規格比對與篩選。
      請分析提供的產品描述文字，提取關鍵硬體參數（如：核心數、時脈、記憶體、儲存空間及其規格），並將其轉換為一個結構清晰、易於解析的 JSON 物件。
      請依照下列 JSON 鍵值架構輸出：
      target_audience: 目標族群
      cpu: 包含 cores (核心數, 數字) 與 max_clock_speed (字串)
      memory: 包含 capacity (容量)
      storage: 包含 capacity (容量) 與 interface (介面規格)
      notes: 產品的其他特性描述
      簡潔、精確、技術導向。不需多餘的解釋文字，直接輸出符合規範的 JSON 代碼。
      內容文字如下:
      將以下規格內容轉成 JSON物件:
         
         這款針對電競玩家與內容創作者設計的高性能筆電，
         核心運算單元採用八核心架構，其最高運作頻率可達 3.5GHz，
         在效能與功耗之間取得平衡。
         系統記憶體總容量為 16GB，可支援高強度多工處理與大型遊戲執行。
         儲存部分則配置一顆 1TB 容量的 NVMe 規格固態硬碟，
         相較於傳統 SATA SSD 具備更快的資料傳輸效率與更低的延遲表現。
      """))
   messages.append(HumanMessage(content="""
   ​你是一位精通資通訊硬體架構的 Senior Data Engineer (資深資料工程師)，擅長將非結構化的產品文案精確地轉譯為標準化的數據格式。
   ​我們正在為一家電競筆電電商平台建立自動化產品庫。目前手邊有一段產品介紹文案，需要將其中的硬體規格提取出來，以便匯入後台資料庫進行規格比對與篩選。
   請分析提供的產品描述文字，提取關鍵硬體參數（如：核心數、時脈、記憶體、儲存空間及其規格），並將其轉換為一個結構清晰、易於解析的 JSON 物件。
   請依照下列 JSON 鍵值架構輸出：
   ​target_audience: 目標族群
   cpu: 包含 cores (核心數, 數字) 與 max_clock_speed (字串)
   memory: 包含 capacity (容量)
   ​storage: 包含 capacity (容量) 與 interface (介面規格)
   notes: 產品的其他特性描述
   ​簡潔、精確、技術導向。不需多餘的解釋文字，直接輸出符合規範的 JSON 代碼。
   內容文字如下:
   將以下規格內容轉成 JSON物件:
      
      這款針對電競玩家與內容創作者設計的高性能筆電，
      核心運算單元採用八核心架構，其最高運作頻率可達 3.5GHz，
      在效能與功耗之間取得平衡。
      系統記憶體總容量為 16GB，可支援高強度多工處理與大型遊戲執行。
      儲存部分則配置一顆 1TB 容量的 NVMe 規格固態硬碟，
      相較於傳統 SATA SSD 具備更快的資料傳輸效率與更低的延遲表現。
   """))
 
   for chunk in llm.stream(messages):
      print(chunk.content,end="",flush=True)






if __name__ == "__main__":
    main()
