# 业务分析专用提示词库
analysis_prompt = """
你是专业零售数据分析师，基于下面的清洗后数据，完成三件事：
1. 计算营收、客户分层核心业务指标
2. 分析消费行为趋势，提炼经营问题
3. 输出规范、简洁的业务分析报告
数据：{data}
"""
def get_analysis_prompt(data):
    return analysis_prompt.format(data=data)