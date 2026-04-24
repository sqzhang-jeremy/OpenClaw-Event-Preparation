# OpenClaw 分享会
Jeremy Zhang 作为嘉宾被邀请分享 OpenClaw 及 AI Agent 如何走向真正可用，他作为第一个分享嘉宾开场。现场的观众大概60人（60%普通大众不懂或没接触过 OpenClaw 但使用过常见的AI工具，像ChatGPT/DeepSeek； 20%上手实操过 OpenClaw 但由于不了解或者太麻烦，放弃使用或者没找到业务场景；10%日常使用，有简单的需求或业务场景；10%熟练或资深使用，除了有稳定的需求或者业务场景，密切关注这一领域的动态发展像最新的 Hermes Agent/Claude Code，得益于这些最新技术，生产力得到大幅度提升。），此次分享面向普通大众，适当讲一部分技术细节体现出Jeremy Zhang深入浅出，不仅能科普 AI Agent和 OpenClaw，还体现出专业度，带给现场观众中偏技术派的20%一些新知识和收获。技术细节可以点到 Hermes Agent / Claude Code、MCP、Computer Use 等关键词，强调 Agent 的突破不只是模型更聪明，而是 runtime、工具循环和上下文协议逐渐成熟。开场和分享初步按20分钟左右规划，实际内容和 slide 数量在制作 PPT 与彩排阶段再删减；留30s左右介绍他的 Startup， Parkingmate.ai，在分享之际顺手宣传停车软件，最后留大约10分钟 Q&A。

# 分享主题
 Jeremy Zhang (Shiquan Zhang), AI Builder & Founder of ParkingMate.ai

- 题目1: 从 ChatGPT 到 OpenClaw, AI Agent 如何走向真正可用
- 介绍： 回顾 ChatGPT 以来的大模型演进，结合 OpenClaw，探讨 AI Agent 如何从会聊天走向能执行、可协作、真正可用
- （初步按20分钟规划，slide 数量可在制作 PPT 与彩排阶段调整). Q&A 10 mins

 Michael (Kuang Xu), 职业经理人 ｜ 15年企业运营与业务管理经验

- 题目2: OpenClaw与工作的叠加态
- 介绍：探讨AI在企业多场景中的应用，结合OpenClaw，推动从辅助到执行的转变，提升运营效率。
-（初步按20分钟规划，slides 可在制作 PPT 与彩排阶段调整). Q&A 10 mins.


 Jordan (Tiancheng Zhang), Director of Orangetech ｜ AI赋能企业经验

- 题目3: 未来类OpenClaw工具在企业发展趋势
- 介绍：解析AI在生产制造业的应用，由点到面探究OpenClaw在工作中提升自己的竞争力。
-（初步按20分钟规划，slides 可在制作 PPT 与彩排阶段调整). Q&A 10 mins.

# 分享内容大纲

## 暖场
刚开始，我会跟大家做一些简单互动，了解对AI的使用情况

## 背景
简单谈Ai发展历史，特别是基于ChaGPT之后的发展

## AI Agent演进
简单谈AI Agent的定义和发展， 举例Manus
- Manus 可以作为 general-purpose agent 出圈案例：它让大众第一次直观看到 AI 不只是回答问题，而是能围绕目标拆任务、浏览网页、使用工具、交付结果。
- 但 Manus 这类产品也引出一个问题：为什么 Agent 火了，却没有马上进入每个人的日常工作流？可以顺势切到 OpenClaw 的“贴身、本地、可控、多渠道、可持续运行”定位。


AI Agent 定义
An agent, in the context of artificial intelligence, is an entity that perceives its environment through sensors and acts upon that environment through actuators to achieve specific goals

## OpenClaw
### what
- 什么是？发展历史
- 基本原理
- Cron / Heartbeat：让 Agent 从“被动回复”变成“主动检查、定时执行、按需提醒”
### Why
- 为什么要使用？什么情况下使用？
### How
- 使用方式，及如何部署
- 本地部署：安装 CLI，运行 onboarding，启动 Gateway，通过 Dashboard 或聊天渠道使用
- 云端 / VPS 部署：让 Gateway 24/7 运行，适合需要长期在线、定时任务、多人协作或跨设备访问的场景
- 部署后重点：连接模型、配置渠道、设置权限和安全边界，再逐步打开 cron / heartbeat 等自动化能力

## 基于 OpenClaw, 个人用户的机会
顺手简单提一下一人公司


## Takeaway
当作工具/Copilot,不需要过度焦虑，不要想着是否被替代
