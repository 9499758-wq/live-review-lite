"""直播复盘核心模块示例（开源部分）：句子切分 + 问题检测骨架。"""

def split_sentences(transcript: list[dict]) -> list[dict]:
    """ASR 结果按停顿切句，保留时间戳。"""
    out, cur = [], None
    for seg in transcript:
        if cur is None or seg["start"] - cur["end"] > 1.2:
            if cur: out.append(cur)
            cur = {"start": seg["start"], "end": seg["end"], "text": seg["text"]}
        else:
            cur["end"] = seg["end"]; cur["text"] += seg["text"]
    if cur: out.append(cur)
    return out

def detect_issues(sentences: list[dict]) -> list[dict]:
    """示例规则：重复句、超长句。完整规则库为内部系统。"""
    issues, seen = [], {}
    for s in sentences:
        if s["text"] in seen:
            issues.append({"type": "repeat", "at": s["start"], "text": s["text"]})
        seen[s["text"]] = s["start"]
        if len(s["text"]) > 80:
            issues.append({"type": "too_long", "at": s["start"], "text": s["text"][:40]})
    return issues
