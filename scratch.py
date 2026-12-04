import sys
sys.path.append("src")

from src.text_to_textnodes import text_to_textnodes
print(text_to_textnodes("![JRR Tolkien sitting](/images/tolkien.png)"))
