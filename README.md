# AI 数据工程师 24 周学习代码库

用于配合 Notion 中的「AI数据工程师_24周每日学习打卡」计划，集中保存每日练习、学习笔记和阶段项目。

## 目录结构

```text
src/       可复用代码
notes/     学习笔记
projects/  阶段项目
tests/     自动化测试
data/      本地练习数据（默认不提交大文件）
```

每周开始时，可按 `week01/day01` 的形式创建目录：

```powershell
New-Item -ItemType Directory -Path week01/day01
```

## 每日提交流程

```powershell
git status
git add .
git commit -m "week 01 day 01: complete Python basics"
```

关联远程仓库后推送：

```powershell
git remote add origin <你的远程仓库地址>
git branch -M main
git push -u origin main
```

## 提交信息建议

- `learn:` 学习示例和练习
- `feat:` 新增项目功能
- `fix:` 修复代码问题
- `docs:` 更新笔记或说明
- `refactor:` 重构代码
- `test:` 新增或修改测试

