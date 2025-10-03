import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.metrics import classification_report, accuracy_score

import numpy as np
from docx import Document
# 1. 加载数据
file_path = './the same number of strokes/12画.xlsx' 
df = pd.read_excel(file_path, sheet_name='Sheet1')



# 3. 标签编码：将特征参数转化为数值类型
X = df.drop(columns=['打印机'])
y = df['打印机']


# 划分数据集，70% 用于训练，30% 用于测试
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# 初始化随机森林分类器
rf_classifier = RandomForestClassifier(random_state=42)

# 设置要调优的超参数范围
param_grid = {
    'n_estimators': [100, 200, 300],
    'max_depth': [5, 10, 15, None],
    'min_samples_split': [2, 5, 10],
    'min_samples_leaf': [1, 2, 4],
    'max_features': [ 'sqrt', 'log2']
}

# 使用网格搜索来优化超参数
grid_search = GridSearchCV(estimator=rf_classifier, param_grid=param_grid,
                           cv=5, verbose=2, n_jobs=-1, scoring='accuracy')

# 训练网格搜索模型
grid_search.fit(X_train, y_train)

# 输出最优参数
print(f"最佳超参数: {grid_search.best_params_}")

# 使用最佳参数训练的模型进行预测
best_rf_classifier = grid_search.best_estimator_
y_train_pred = best_rf_classifier.predict(X_train)
y_pred = best_rf_classifier.predict(X_test)

# 计算并输出模型准确率
train_accuracy = accuracy_score(y_train, y_train_pred)
test_accuracy = accuracy_score(y_test, y_pred)

# 输出分类报告，包括精度、召回率和F1分数
print("分类报告:")
print(classification_report(y_test, y_pred))

## 特征重要性
importances = best_rf_classifier.feature_importances_
indices = np.argsort(importances)[::-1]
feat_labels = X.columns
top_features = [(feat_labels[i], importances[i]) for i in indices[:10]]

# 分类报告
train_report = classification_report(y_train, y_train_pred, output_dict=True)
test_report = classification_report(y_test, y_pred, output_dict=True)

# 保存报告到Word文档
doc = Document()
doc.add_heading('12画分类报告', level=1)

# 添加准确率总结
doc.add_heading('准确率总结', level=2)
doc.add_paragraph(f'训练集准确率: {train_accuracy:.2%}')
doc.add_paragraph(f'测试集准确率: {test_accuracy:.2%}')

# 添加重要特征排名
doc.add_heading('表1. 重要特征排名', level=2)
table = doc.add_table(rows=1, cols=2)
hdr_cells = table.rows[0].cells
hdr_cells[0].text = '特征'
hdr_cells[1].text = '重要性'
for feature, importance in top_features:
    row_cells = table.add_row().cells
    row_cells[0].text = feature
    row_cells[1].text = f'{importance:.4f}'

# 添加训练集分类报告
doc.add_heading('表2. 训练集分类报告', level=2)
table = doc.add_table(rows=1, cols=4)
hdr_cells = table.rows[0].cells
hdr_cells[0].text = '类别'
hdr_cells[1].text = '精度（Precision）'
hdr_cells[2].text = '召回率（Recall）'
hdr_cells[3].text = 'F1分数（F1-Score）'
for label in train_report:
    if label not in ['accuracy', 'macro avg', 'weighted avg']:
        row_cells = table.add_row().cells
        row_cells[0].text = label
        row_cells[1].text = f'{train_report[label]["precision"]:.2f}'
        row_cells[2].text = f'{train_report[label]["recall"]:.2f}'
        row_cells[3].text = f'{train_report[label]["f1-score"]:.2f}'
row_cells = table.add_row().cells
row_cells[0].text = '平均值'
row_cells[1].text = f'{train_report["macro avg"]["precision"]:.2f}'
row_cells[2].text = f'{train_report["macro avg"]["recall"]:.2f}'
row_cells[3].text = f'{train_report["macro avg"]["f1-score"]:.2f}'

# 添加测试集分类报告
doc.add_heading('表3. 测试集分类报告', level=2)
table = doc.add_table(rows=1, cols=4)
hdr_cells = table.rows[0].cells
hdr_cells[0].text = '类别'
hdr_cells[1].text = '精度（Precision）'
hdr_cells[2].text = '召回率（Recall）'
hdr_cells[3].text = 'F1分数（F1-Score）'
for label in test_report:
    if label not in ['accuracy', 'macro avg', 'weighted avg']:
        row_cells = table.add_row().cells
        row_cells[0].text = label
        row_cells[1].text = f'{test_report[label]["precision"]:.2f}'
        row_cells[2].text = f'{test_report[label]["recall"]:.2f}'
        row_cells[3].text = f'{test_report[label]["f1-score"]:.2f}'
row_cells = table.add_row().cells
row_cells[0].text = '平均值'
row_cells[1].text = f'{test_report["macro avg"]["precision"]:.2f}'
row_cells[2].text = f'{test_report["macro avg"]["recall"]:.2f}'
row_cells[3].text = f'{test_report["macro avg"]["f1-score"]:.2f}'

# 保存到桌面
doc_path = "./12画分类报告.docx" 
doc.save(doc_path)

print(f'报告已保存至: {doc_path}')





