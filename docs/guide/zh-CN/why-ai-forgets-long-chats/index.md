Source: https://no-sleep-pika.online/guide/zh-CN/why-ai-forgets-long-chats/
Language: zh-CN

AI GUIDE · 2026-12-02

# “我刚才说过了”：AI 为什么漏掉前面的要求？

聊天记录还在，不代表每个旧要求都会用于下一次回答。整理当前目标和决定，换聊天时带上一份简短交接说明。

## 记录还在，条件怎么丢了？

你要的是一页提案，AI却写了五页。先重申当前要求：“保持约定的读者，不增加新章节，缩成一页。”再检查结果，不必立即重贴全部对话。

原因不一定是对话太长，也可能是指令冲突、目标不清、缺少文件或模型出错。不存在聊到固定次数就必须重开的通用规则。

让当前决定更容易找到。这是概念插图，不是应用功能。

## 分清三种“记忆”

聊天记录是你能打开的历史；当前上下文是生成这次回答时提供给模型的信息；产品保存的记忆或项目笔记则是另一种机制。读取方式因工具而异。文件存在，不等于AI已经读过。

## 为什么加更多文字未必有用

Anthropic把上下文视为有限资源，介绍了摘要、结构化笔记和按需获取信息等方法。摘要可能漏掉细节，过长的输入也可能让重要信息难以利用。这不代表所有长对话都会失败，或所有产品都以相同方式处理历史。

[Anthropic · Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)

## 继续聊，还是新开聊天？

目标没变、简短纠正就能恢复方向时，可以继续。目标明显变化，或新旧决定反复混杂时，可以考虑新聊天。但重开本身不是解决办法：要带上最新决定、实际文件或可访问链接，并删去已放弃的方案。

## 可复制的交接模板

以下是本文建议的模板，不是产品命令。填写当前状态，明确未知项，删去秘密信息。“完成”要附成果或检查依据，避免把计划当成已经执行。

```
目标：
最新决定：
不能更改的条件：
已完成的工作及证据：
剩余工作／下一步：
相关文件或可访问链接：
未知内容／尚未检查的事项：
开始前请复述目标和限制，并指出无法访问的材料。
```

## 用一个小结果检查交接

先让接手的AI复述目标、限制和下一步，指出无法访问的材料。流畅的复述不能证明文件已被读取。让它检查相关资料，再用一个小结果确认是否满足一页篇幅等条件。

资料与范围

本文由no-sleep-pika制作方撰写。Anthropic资料用于解释上下文管理，示例和交接模板是本文建议。产品行为各不相同；这不是AI厂商的推荐，也不表示pika可以修复模型记忆。

- [Anthropic · Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)

[AI 说“完成了”，为什么还是运行不了？ →](https://no-sleep-pika.online/guide/zh-CN/ai-says-done-but-not-working/)

no-sleep-pika制作方撰写的独立AI使用指南。

[两个AI同时改文件？先分开工作文件夹 →](https://no-sleep-pika.online/guide/zh-CN/parallel-ai-agents-git-worktree/)[Markdown](https://no-sleep-pika.online/guide/zh-CN/why-ai-forgets-long-chats/index.md)
