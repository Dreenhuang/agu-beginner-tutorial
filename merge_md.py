import os

chapters = [
    "第01章-A股市场概览.md",
    "第02章-核心交易制度.md",
    "第03章-交易成本与费用.md",
    "第04章-账户体系与开户流程.md",
    "第05章-A股专属风险体系.md",
    "第06章-退市与风险警示制度.md",
    "第07章-常见投资误区与风险警示.md",
    "第08章-财务报表解读基础.md",
    "第09章-估值与盈利指标.md",
    "第10章-行业与公司分析.md",
    "第11章-宏观经济与政策影响.md",
    "第12章-K线与成交量基础.md",
    "第13章-常用技术指标.md",
    "第14章-趋势与形态分析.md",
    "第15章-资金管理铁律.md",
    "第16章-止盈止损体系.md",
    "第17章-分散投资与对冲.md",
    "第18章-市场参与者行为分析.md",
    "第19章-信息披露与信息获取.md",
    "第20章-投资心理学基础.md",
    "第21章-模拟交易实践.md",
    "第22章-极低风险入门玩法.md",
    "第23章-投资体系构建.md",
    "附录A-核心术语表.md",
    "附录B-推荐学习资源.md",
    "附录C-计算工具与模板.md",
    "附录D-常见问题FAQ.md",
    "附录E-谨慎型投资者终身戒律.md",
]

base_dir = r"c:\Users\Administrator\Documents\xuexi\Agu-trae-K2.6"
chapters_dir = os.path.join(base_dir, "chapters")
output_path = os.path.join(base_dir, "A股新手入门系统教程-完整版.md")

with open(output_path, 'w', encoding='utf-8') as out:
    out.write("# A股新手入门系统教程（完整版）\n\n")
    out.write("> 面向谨慎型投资者的零基础系统化学习框架 | 风险优先 | 先学再入场\n\n")
    out.write("---\n\n")

    for ch in chapters:
        md_path = os.path.join(chapters_dir, ch)
        if os.path.exists(md_path):
            with open(md_path, 'r', encoding='utf-8') as f:
                content = f.read()
            out.write(content)
            out.write("\n\n---\n\n")
            print(f"已合并: {ch}")
        else:
            print(f"跳过: {ch} (不存在)")

print(f"\n整合版Markdown已生成: {output_path}")
