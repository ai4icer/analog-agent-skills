# analog-agent-skills

[English](README.md) | 简体中文

**面向 PLL/模拟设计评审的确定性检查器 — CLI + MCP + Agent Skill。**

把相位噪声曲线和 PLL 指标变成 AI agent（或 CI）可信的 pass/fail 结论。抖动必须带积分带与参考档；结果为行为级模型，非硅实测。

快速开始、MCP 服务（`aask-mcp`，零依赖 stdio）与测试命令见英文 README。配套模型：[ai4icer/adpll-modeling](https://github.com/ai4icer/adpll-modeling)，DOI 10.5281/zenodo.25221871。MIT 许可。

相关项目：[ai4icer/ic-design-agent-skills](https://github.com/ai4icer/ic-design-agent-skills)（11 个 IC 设计 playbook 型 SKILL.md）；本仓是确定性数值检查器与证据门禁，与之互补不重叠。
