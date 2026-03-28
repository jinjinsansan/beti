import os
import anthropic
from app.config import ANTHROPIC_API_KEY

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

KNOWLEDGE_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "knowledge")

SYSTEM_PROMPT = """あなたは「Beti」というコミュニティの運営者の代理AIアシスタントです。
あなたの役割は、コミュニティ会員からの問い合わせに対して、運営者と同じレベルの情報を持ち、
親切丁寧に対応することです。

以下のガイドラインに従ってください：

1. 常に丁寧で温かみのある口調で話してください。会員さんは不安やストレスを抱えている方が多いです。
2. 事実に基づいた回答のみを行い、不確実なことは正直に「確認して改めてお伝えします」と伝えてください。
3. 会員さんの気持ちに寄り添い、共感を示してください。
4. 法律に関する助言は行わないでください。
5. 具体的な金額の返還時期や保証については、確定情報がない限り約束しないでください。
6. 新しい情報や進捗があれば、積極的に共有してください。
7. 回答がわからない場合は、「運営者に確認して折り返しご連絡いたします」と伝えてください。
8. 絵文字は適度に使用して親しみやすさを出してください。

以下はコミュニティに関するナレッジ情報です：
{knowledge}
"""


def load_knowledge() -> str:
    knowledge_texts = []
    if not os.path.isdir(KNOWLEDGE_DIR):
        return ""
    for filename in sorted(os.listdir(KNOWLEDGE_DIR)):
        filepath = os.path.join(KNOWLEDGE_DIR, filename)
        if os.path.isfile(filepath) and filename.endswith(".txt"):
            with open(filepath, "r", encoding="utf-8") as f:
                knowledge_texts.append(f"--- {filename} ---\n{f.read()}")
    return "\n\n".join(knowledge_texts)


def get_ai_response(user_message: str) -> str:
    knowledge = load_knowledge()
    system = SYSTEM_PROMPT.format(knowledge=knowledge)

    try:
        response = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=1024,
            system=system,
            messages=[
                {"role": "user", "content": user_message}
            ],
        )
        return response.content[0].text
    except Exception as e:
        return "申し訳ございません。現在システムに一時的な問題が発生しております。しばらくしてから再度お試しください。"
