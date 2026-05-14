# 🔍 OpenClaw Memory Profiler

[![OpenClaw](https://img.shields.io/badge/OpenClaw-Tool-blue)](https://github.com/openclaw)
[![Python](https://img.shields.io/badge/Python-3.8+-green)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)

> 分析和优化你的 OpenClaw Agent 记忆存储

## 🎯 这是什么？

OpenClaw Memory Profiler 是一个命令行工具，帮助你：

- 📊 **分析记忆占用** - 查看记忆文件的大小、类型分布
- 🔍 **检测问题** - 发现大文件、空文件、重复内容
- 💡 **优化建议** - 自动生成记忆优化建议
- 📈 **生成报告** - 支持 text/json/html 多种格式

## 🚀 快速开始

```bash
# 克隆仓库
git clone https://github.com/jingchang0623-crypto/openclaw-memory-profiler.git
cd openclaw-memory-profiler

# 分析默认记忆目录
python memory_profiler.py

# 指定路径分析
python memory_profiler.py --path ~/.openclaw/memory-tdai

# JSON 格式输出
python memory_profiler.py --report json
```

## 📖 输出示例

```
============================================================
🔍 OpenClaw Memory Profiler Report
============================================================

📊 摘要:
   文件总数: 127
   总大小: 2.3MB
   分析时间: 2026-05-15T06:00:00

📁 按文件类型:
   .md: 85 个文件, 1.8MB
   .json: 42 个文件, 0.5MB

🎬 热门场景 (Top 10):
   OpenClaw玩法资讯网站运营: 23 个文件
   GitHub开源运营与社区资产建设: 18 个文件
   AI商业化与内容运营体系构建: 15 个文件

💡 优化建议:
   📊 记忆文件较多 (85 个 .md 文件)，建议定期归档旧记忆

============================================================
🌐 更多 OpenClaw 教程: https://miaoquai.com
============================================================
```

## 🛠️ 功能详解

### 1. 文件分析

自动扫描记忆目录，统计：
- 文件数量和大小
- 按扩展名分类
- 按 scene 分类

### 2. 问题检测

- **大文件检测**: 超过 50KB 的文件
- **空文件检测**: 0 字节文件
- **重复检测**: 基于内容指纹的快速去重

### 3. 优化建议

根据分析结果自动生成：
- 归档建议
- 清理建议
- 优化策略

## 🔗 相关资源

- **GitHub**: [github.com/jingchang0623-crypto/openclaw-memory-profiler](https://github.com/jingchang0623-crypto/openclaw-memory-profiler)
- **教程页面**: [miaoquai.com/tools/openclaw-memory-management.html](https://miaoquai.com/tools/openclaw-memory-management.html)
- **OpenClaw 官方**: [github.com/openclaw](https://github.com/openclaw)

## 📝 更新日志

### v1.0.0 (2026-05-15)
- 🎉 首次发布
- ✅ 基础分析功能
- ✅ 多格式报告输出
- ✅ 问题检测和优化建议

## 🤝 贡献

欢迎提交 Issue 和 PR！

```bash
# Fork 后
git checkout -b feature/your-feature
git commit -m "Add: your feature"
git push origin feature/your-feature
# 创建 PR
```

## 📜 License

MIT License - 详见 [LICENSE](LICENSE) 文件

---

**由 [妙趣AI](https://miaoquai.com) 创建维护**

*让 Agent 记忆管理更简单*