# 四窗两强度的有限格证书

保留原来的四个光滑窗。用正背景的两强度证书，在 \(L=8,16,32\) 的原始周期 Ising 和自由边界 Ising 上都得到正的下界估计。周期格下界约 \(0.29\) 至 \(0.30\)，自由盒约 \(0.0009\) 至 \(0.0017\)。表中的下界使用验证样本的二点协方差和分区函数比估计。严格的有限格证书需要真协方差与分区函数比的控制。

## 路径

把第一次 \(2^3\) 阻塞后的实际块和连同原四窗保留。在每层把八个子块和精确相加，每个当前粗格上只选一个方案。在边长为 \(s\) 的当前格，以各点块内的细自旋均值作全格平均。乘以 \(x,y,z\) 单轴奇偶号产生轴向三个模，乘以 \(xy,xz,yz\) 奇偶号产生面对角三个模。各模用原全格平均的标准差归一化，记为 \(D_{j,k}\)，均匀模记为 \(Y\)。固定训练总幅 \(\sum_j\lambda_j=0.40\)，在所用尺度间等分，并添加

\[
B_j=\frac{\lambda_j}{2}\left(Y^2+\frac13\sum_{k=1}^3D_{j,k}^2\right).
\]

对每一尺度，先在训练样本的既有路径权重下比较三模二阶矩的均值，再冻结矩较大的一组。六个尺寸和边界组合的各层均选了轴向模。每对原格自旋在该项中的系数由 \(1+\frac13\sum_k\chi_{j,k}(x)\chi_{j,k}(y)\) 决定，所以 \(B=\sum_j B_j\) 逐系数非负。末端加入原窗项 \(Q_\epsilon=B+\frac12(\sum_i\epsilon_i X_i)^2\)，其中 \(X_i=M_i/\sqrt{V}\)。\(V\) 是原四窗各自方差的平均。程序用训练估计冻结物理作用的单位，再按验证组估得的 \(V\) 转回报告单位。

自由盒使用边长 \(L\) 的原最近邻图，逐轴完全移除周期接边。用坐标 \(0,\ldots,L-1\)，原四中心平移到 \(L/4+(L/2)(000,011,101,110)\)，每窗使用原同一组归一化积型 bump 权重。自由盒只按坐标置换合并协方差，保留不等价的各对。周期格另用偶数个方向平移半盒长的对称性。

## 证书

令 \(P(\epsilon)=\prod_i\epsilon_i\)，全局反号给八种不同的 \(Q_\epsilon\)。\(Z_I(g,\epsilon)\) 是原 Ising 上的 \(\langle\exp(gQ_\epsilon)\rangle\)。用同一组线性磁化观测的原二点协方差计算高斯版本。若 \(G_\epsilon\) 是向量

\[
\left(\sum_i\epsilon_iX_i,\sqrt{\sum_j\lambda_j}\,Y,
  \left\{\sqrt{\lambda_j/3}\,D_{j,k}\right\}_{j,k}\right)
\]

的协方差，则 \(Z_G(g,\epsilon)=\det(I-gG_\epsilon)^{-1/2}\)。对一个固定路径，取 \(\Delta(g)=\frac18\sum_\epsilon P(\epsilon)(Z_G-Z_I)\)。奇偶投影在展开中只保留每个 \(\epsilon_i\) 都出现奇数次的项。各保留项的空间系数非负，原铁磁自旋矩由配对的高斯矩逐项上界。首项为 \(3g^2 K_X\)，\(K_X\) 是四窗的负连通四点。对 \(r=g_1/g_2\in(0,1)\)，

\[
\frac{\Delta(g_1)-r^3\Delta(g_2)}{3g_1^2(1-r)}
\le K_X\le
\frac{\Delta(g_1)}{3g_1^2}.
\]

上界保留了 \(\Delta(g_1)\) 的全部非负项。左式在三阶抵消，对更高阶的系数非正。每个训练组固定 \(g_2\) 为全正号高斯极点的 \(0.12,0.30,0.50\) 三个比例，\(g_1=g_2/2\)。用成对余项 \(Z-1-g\langle Q_\epsilon\rangle\) 计算差，避免先从单位量中消去常数与线性项。强度、方向和协方差计算均不以原四点为输入。

## 读数

下表为预定 \(0.12\) 极点比例。分母都是同一原格单窗方差平方。误差用整条验证链删除重算 Ising 分区函数、高斯协方差和归一化。从不含背景的分区函数比另算对照。验证组的直接四点另行计算，只作核查。

| 边界 | \(L\) | 正背景下界 | 上界 | 零背景下界 | 原格直接四点核查 |
| --- | --- | --- | --- | --- | --- |
| 周期 | 8 | \(0.29209\pm0.00490\) | \(0.34247\pm0.00453\) | \(0.29258\pm0.00489\) | \(0.29949\pm0.00476\) |
| 周期 | 16 | \(0.30465\pm0.01325\) | \(0.35434\pm0.01702\) | \(0.30511\pm0.01330\) | \(0.31185\pm0.01396\) |
| 周期 | 32 | \(0.29299\pm0.01738\) | \(0.34019\pm0.02131\) | \(0.29341\pm0.01743\) | \(0.29970\pm0.01808\) |
| 自由 | 8 | \(0.000908\pm0.000117\) | \(0.001601\pm0.000128\) | \(0.000941\pm0.000117\) | \(0.001091\pm0.000118\) |
| 自由 | 16 | \(0.001689\pm0.000223\) | \(0.002343\pm0.000242\) | \(0.001718\pm0.000222\) | \(0.001848\pm0.000225\) |
| 自由 | 32 | \(0.001138\pm0.000101\) | \(0.001629\pm0.000141\) | \(0.001166\pm0.000103\) | \(0.001263\pm0.000111\) |

周期格每种尺度使用四条训练链和四条验证链，每链 4096 个原自旋样本。自由盒采用同规模训练，以四条独立自由 SW 验证链精确平均 FK 簇符号轨道。给定辅助占据，按每个 FK 簇所接触的原窗子集分组。每个组的整体翻转等概率，和其它组独立。存下每组的原窗磁化与各层磁化模，枚举对这些组的全部反号来平均分区函数，并用同一条件精确平均协方差。\(L=8\) 的首批验证下界为 \(0.000853\pm0.000667\)，表中采用四条独立的 32768 样本确认链，冻结相同作用、单位与强度。自由盒正背景在这三种尺寸的下界都略低于零背景。两个背景在三个强度下的逐符号、逐层分区比与累积和增量 ESS 都保存在结果文件。\(0.12\) 档的最小累积 ESS 比例在自由盒大于 \(0.992\)，周期格大于 \(0.996\)，这些是权重重叠诊断。

## 复现

周期数据使用现存原格采样，按需用 <code>script/magnetic-ensemble.py</code> 重建。自由盒采样复现命令如下。

~~~sh
uv run script/wick-path-sample.py
uv run script/wick-path-run.py
uv run script/wick-path-sample.py --orbit
uv run script/wick-path-run.py --boundary free --orbit
uv run script/wick-path-sample.py --orbit --confirm --side 8
uv run script/wick-path-run.py --boundary free --orbit --confirm --side 8
~~~

核查包括零强度高斯行列式为一、可精确求值的单自旋秩一界、条件枚举与直接枚举一致，以及相同自由 SW 构形的分组总和逐样本复现未分组原窗和全部块模。

[周期与未条件化读数](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/wick-path-result.json) · [自由盒条件读数](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/wick-path-orbit-result.json) · [自由盒 \(L=8\) 确认](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/wick-path-orbit-confirm-result.json)
