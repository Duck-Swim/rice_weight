import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['SimHei']  # 设置黑体（Windows自带）
plt.rcParams['axes.unicode_minus'] = False    # 解决负号显示为方块的问题

filenames=[]
weights=[]

with open("mark.txt") as f:
    for con in f.readlines():
        line = con.split(" ")
        filenames.append(line[0])
        weights.append(float(line[1]))

fig,ax=plt.subplots()

ax.scatter(range(len(filenames)),weights)

ax.set_xlabel('names')
ax.set_ylabel('weights')
ax.set_title('重量分布')

fig.savefig('rice_heavy.jpg',dpi=300,bbox_inches='tight')

plt.show()