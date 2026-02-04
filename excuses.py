import random
from faker import Faker

fake = Faker("ja_JP")

SCENARIOS = {
    "遅刻": [
        "時間という概念が今朝だけ曖昧でした。",
        "公共交通機関が人生について考え始めていました。",
        "家を出た瞬間、世界の読み込みが遅れました。"
    ],
    "返信遅れ": [
        "一度文章を書き終えたのですが、哲学的に納得できず…",
        "慎重に言葉を選びすぎて時空が歪みました。",
        "通知は見ました。見ましたが、熟成させていました。"
    ],
    "進捗なし": [
        "見えないところで構想が発酵しています。",
        "準備段階が思ったより壮大でした。",
        "完成形が美しすぎて近づけませんでした。"
    ]
}

STYLES = {
    "誠実風": lambda s: f"申し訳ありません。{s}",
    "ファンタジー風": lambda s: f"予言によれば…{s}",
    "哲学者風": lambda s: f"人はなぜ行動するのか。その答えとして、{s}",
}

def generate_excuse(scenario, style):
    base = random.choice(SCENARIOS[scenario])
    detail = fake.sentence(nb_words=10)
    excuse = f"{base} {detail}"
    return STYLES[style](excuse)
