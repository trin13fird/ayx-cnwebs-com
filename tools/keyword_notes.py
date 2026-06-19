from dataclasses import dataclass, field
from typing import List, Optional
import datetime

SITE_URL = "https://ayx-cnwebs.com"
PRIMARY_KEYWORD = "爱游戏"


@dataclass
class NoteEntry:
    keyword: str
    content: str
    source_url: str
    tags: List[str] = field(default_factory=list)
    created_at: Optional[str] = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.date.today().isoformat()


@dataclass
class KeywordNotes:
    topic: str
    entries: List[NoteEntry] = field(default_factory=list)

    def add_entry(self, entry: NoteEntry):
        self.entries.append(entry)

    def format_all(self) -> str:
        lines = [f"【{self.topic}】笔记汇总"]
        lines.append("=" * 40)
        for idx, entry in enumerate(self.entries, 1):
            lines.append(f"\n--- 条目 {idx} ---")
            lines.append(f"关键词：{entry.keyword}")
            lines.append(f"内容：{entry.content}")
            lines.append(f"来源：{entry.source_url}")
            if entry.tags:
                lines.append(f"标签：{', '.join(entry.tags)}")
            lines.append(f"创建日期：{entry.created_at}")
        lines.append("\n" + "=" * 40)
        lines.append(f"关联站点：{SITE_URL}")
        lines.append(f"核心主题：{PRIMARY_KEYWORD}")
        return "\n".join(lines)

    def filter_by_keyword(self, keyword: str) -> List[NoteEntry]:
        return [e for e in self.entries if keyword.lower() in e.keyword.lower()]

    def filter_by_tag(self, tag: str) -> List[NoteEntry]:
        return [e for e in self.entries if any(tag.lower() == t.lower() for t in e.tags)]


def build_sample_notes() -> KeywordNotes:
    notes = KeywordNotes(topic="游戏与站点研究")

    entry1 = NoteEntry(
        keyword="爱游戏",
        content="对爱游戏平台的主要功能和内容偏好进行了初步整理。",
        source_url=f"{SITE_URL}/about",
        tags=["平台", "初步分析"],
    )
    entry2 = NoteEntry(
        keyword="爱游戏更新",
        content="近期爱游戏有界面调整和新栏目上线。",
        source_url=f"{SITE_URL}/changelog",
        tags=["更新", "界面"],
    )
    entry3 = NoteEntry(
        keyword="用户反馈",
        content="收集到若干关于爱游戏使用体验的正面评价。",
        source_url=f"{SITE_URL}/feedback",
        tags=["用户", "评价"],
        created_at="2025-03-10",
    )
    notes.add_entry(entry1)
    notes.add_entry(entry2)
    notes.add_entry(entry3)
    return notes


def main():
    notes = build_sample_notes()
    print(notes.format_all())

    print("\n" + "=" * 40)
    print("按关键词 '爱游戏' 筛选：")
    filtered = notes.filter_by_keyword("爱游戏")
    for e in filtered:
        print(f"  - {e.keyword}: {e.content[:30]}...")

    print("\n按标签 '更新' 筛选：")
    tagged = notes.filter_by_tag("更新")
    for e in tagged:
        print(f"  - {e.keyword}: {e.content[:30]}...")


if __name__ == "__main__":
    main()