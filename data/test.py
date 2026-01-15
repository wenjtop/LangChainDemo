from langchain_community.document_loaders import DirectoryLoader

# 加载 ./code/ 下所有 .py 文件
loader = DirectoryLoader(
    "./code/",
    glob="**/*.py",
    show_progress=True
)
docs = loader.load()
print(f"📂 加载 {len(docs)} 个 Python 文件")
print("📄 首个文件前50字:", docs[0].page_content[:50])