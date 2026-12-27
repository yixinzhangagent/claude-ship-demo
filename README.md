# Claude Ship demo / 最小体验项目

This public sandbox contains only synthetic examples. It is not an Anthropic product.

## 一分钟理解
Claude Code 写代码；Claude Ship 接手开 PR 后的工作：Code Review 找问题，PR Steward 处理反馈与失败检查，Claude Approvals 根据团队策略报告是否可以批准。

## 本案例
- `examples/approvals.observe.yml` 是参考官方结构的观察模式样例（尚未部署）。
- 当前仅准备试验，不会自动审批、合并、部署或触发收费审查。
- 官方配置入口：Claude > Organization settings > Claude Ship。
- 只选择本仓库；先设置支出上限、Review/Steward 手动触发，并人工审核。
- 在独立分支提交策略到 `.claude/approvals.yml`，经验证后由人工决定是否合并；另开测试 PR 检查 observe mode。
- 当 Claude Review 被策略引用时，即便 observe 模式也有 token 费用。不要把该样例直接启用在生产仓库。
- GitHub 的实际审查结果、通过的检查和人类决策分别记录，不以机器人声称成功代替验收。

Sources: [Product](https://claude.com/product/claude-ship) · [Approvals policy](https://code.claude.com/docs/en/approvals-policy) · [Code Review setup](https://support.claude.com/en/articles/14233555-set-up-code-review-for-claude-code).
