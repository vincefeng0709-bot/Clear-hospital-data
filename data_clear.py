import pandas as pd

# Hadlock9 公式（输入参数单位：cm）
def hadlock9(HC_cm, AC_cm, BPD_cm, FL_cm):
    v = (1.3596
         + 0.0064 * HC_cm
         + 0.0424 * AC_cm
         + 0.174 * FL_cm
         + 0.00061 * BPD_cm * AC_cm
         - 0.00386 * AC_cm * FL_cm)
    return 10 ** v  # 克

# ⚠️ 修改成你自己的文件路径
file_path = "E:/hospital_project/clear.xlsx"

# 读取 Excel
df = pd.read_excel(file_path, engine='openpyxl')


# 将 mm 转换为 cm
df["HC_cm"] = df["头围HC"] / 10
df["AC_cm"] = df["腹围AC"] / 10
df["BPD_cm"] = df["双顶径BPD"] / 10
df["FL_cm"] = df["股骨长FL"] / 10

# 计算 EFW (g)
df["EFW(g)"] = df.apply(lambda row: round(hadlock9(row["HC_cm"], row["AC_cm"], row["BPD_cm"], row["FL_cm"]), 2), axis=1)

# 巨大儿判断（≥4000 g）
df["巨大儿判断"] = df["EFW(g)"].apply(lambda x: "是" if x >= 4000 else "否")

# 写回原文件（覆盖）
df.to_excel(file_path, index=False)

print(f"✅ 已完成：结果已写入 {file_path}，EFW 单位为克 (g)")
