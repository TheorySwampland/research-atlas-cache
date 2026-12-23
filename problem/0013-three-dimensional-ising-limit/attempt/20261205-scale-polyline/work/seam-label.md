# 在真实接缝上逐层压缩并回传磁响应

四强四弱的一维卷积能给修改端严格的固定响应差。实际子盒中也找到了相近的不均匀磁响应，但一枚共同场为其预报的额外四阶大致被真实接缝的费用用完。这里直接保留接缝上的离散标签，把每个小块计算出的条件磁化律传到下一个母块。[真实子盒的一步检验](corner-return.md)

## 单张真面的回传公式

将边长 \(L\) 的自由立方沿中心切成互为镜像的两半。一条跨面边 \(ij\) 上放一枚辅助中点号 \(\eta\)。取 \(\cosh(2g)=e^{2\beta_c}\)，对 \(\eta\) 求和就把 \(e^{g\eta(\sigma_i+\sigma_j)}\) 还成常数乘原边权。条件于所有中点号，两半独立且镜像同律。原整盒磁化归一成 \(Y=X_l+X_r\)，使 \(\operatorname{Var}Y=1\)。\(X_l,X_r\) 各自是该半盒对整盒磁化的原权重贡献。

在原零场边际下令 \(m_h(\eta)=E[e^{hX_l}\mid\eta]\)。给两半只共享一个较小的标签 \(T=T(\eta)\)，按原条件律各自重抽完整中点及半盒。所得是真实的概率模型，在零场保持每个半盒的全部边际。原模型及修改模型的配分比为
\[
 Z_I(h)=E m_h^2,\qquad Z_T(h)=E\big(E[m_h\mid T]\big)^2,\qquad
 Z_I(h)-Z_T(h)=E\operatorname{Var}(m_h\mid T).
\]
取对数损失 \(p_h=\log(Z_I(h)/Z_T(h))\ge0\)。对非高斯见证 \(D=4\log Z(1)-\log Z(2)\) 有
\[
 D_I=D_T-p_2+4p_1\ \ge D_T-p_2. \tag{1}
\]
估计单向费用只需找出强度 2 的半盒配分比在同一标签内还变动多少。对任意从标签得到的预测 \(a(T)\)，两半的验证量 \(E[(e^{2X_l}-a)(e^{2X_r}-a)]=E(m_2-a)^2\) 上盖这份未解释方差。它不用原格四阶作拟合输入。原场 Lee–Yang 权给 \(d_I=3-EY^4\ge2D_I\)，且 \(1-r_I(2)\ge 2d_I/9\)。[原面预测恒等式](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/magnetic-plane-prediction.md) · [零点判据](terminal-response.md)

还有一个只读单侧普通场的判据。写 \(c=E[X_lX_r]\)，则 \(E X_l^2=1/2-c\)。将真实原场按 \(e^{sX_l}\) 倾斜，令 \(p^s_t\) 为此时标签概率，\(p^0_t\) 为零场概率。两半只共享该标签时，交互压强为 \(\log\sum_t(p_t^s)^2/p_t^0\)。原图的交互压强还多 \(p_s\)。由原单侧磁化的 Wick 上界得
\[
 d_I\ge\frac{24}{s^4}\left[cs^2-\log\sum_t\frac{(p_t^s)^2}{p_t^0}-p_s\right].
\]
若各档零场等概率，中间的对数量至多是档数的对数。它和 \(p_s\) 分别量化标签能传播的磁场及被舍去的信息。相同恒等式在匹配的联合高斯中给总交互压强 \(cs^2\)，所以仅匹配跨面协方差不能代替对 \(p_s\) 的估计。

单张面对 \(p_s\) 也可以预先控制。给定中点，额外独立抽 \(k\) 个同侧半盒，用 \(e^{sX}\) 的样本均值作随机标签。再条件于这份标签独立重抽左右两半。最小均方预测误差至多是样本均值估计 \(m_s\) 的误差，故
\[
 Z_I(s)-Z_T(s)\le k^{-1} E\operatorname{Var}(e^{sX_l}\mid\eta)
 \le k^{-1}E e^{2sX_l}\le k^{-1}e^{s^2}.
\]
最后用零场单侧非负磁化的高斯矩上界，且 \(\operatorname{Var}X_l\le1/2\)。需要全局翻号对称时，同时保留正负场的两个样本均值。这个构造证明高场回传误差可以直接指定。辅助半盒在真实面条件下的读数仍需算。

## 所有真实块内部一起积分的费用

将真实中点保存到深度 \(j\)，记这整组中点为 \(\mathcal B_j\)。写 \(M_j=\sum_{B} E_I[Y_B\mid b_B]=E_I[Y\mid\mathcal B_j]\)，每个条件均值都是小块在指定边界、零体场下的普通磁化。\(S_j=\sum_B\operatorname{Var}_{B,\mathrm f}(Y_B)\) 只含孤立自由子盒的方差。对精确原图，无论各面的自旋如何相关，均有
\[
 0\le F_I(h)-\log E_I e^{hM_j}\le \tfrac12 h^2 S_j,\qquad
 |D_I-D(M_j)|\le2S_j .                                                \tag{3}
\]
给定所有中点，各块独立。给定块内的任意外场后，沿非负磁化方向再加实场，其对数配分函数二阶导不大于该块零场自由方差。积分两次得到逐边界的条件次高斯界，乘过各块并解除条件即得第一式。两档场的误差同号，得到第二式。[任意外场的协方差上盖](https://arxiv.org/html/2107.09243v3#S1)

在上游可用的二幂尺度，\(S_j\le C(3/4)^{\lfloor j/3\rfloor}\)。定 \(b\asymp2^{-j/3}L\) 后，各子块方差按位移求和，总量至多为 \(C\chi_{Cb}/\chi_L\)。在这些尺度，内壳求和及 \(q(2^{-l}L)\le6^l q(L)\) 给出所写的衰减。于是取足够多的**固定**宏观层，就能让真实内部的费用小于任何预定正数，代价集中在这些层的**联合边界磁化**。九次二分后子盒边长 \(L/8\)，(3) 给的费用是 \(2V_{L/8}/(512V_L)\)。这是保留完整边界并取真实条件均值的定理。[原尺度与自由盒方差](interior-transfer.md) · [不同边长的费用和输入](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/block-interior-budget-result.json)

实际把所有边长 2 的小块逐一积分也作了检验。独立自由盒链只输出中点环境所决定的 \(M_j\)。给每组边界的八个原自旋枚举全部 256 种取值，按真实内部键和中点场算均值，查表缓存用单精度。原磁性单位另用独立 FK 链的二点确定。在 \(L=32\)，只从这些边界均值测得 \(D(M_j)=0.1195\pm0.0055\)，(3) 的费用估为 \(0.02783\pm0.00016\)，得到原 \(D_I\) 下界的估计 \(0.0917\pm0.0055\)，对应 \(r_I(2)\) 上界 \(0.9593\pm0.0024\)。\(L=16\) 同法给原 \(D_I\) 下界估计 \(0.0233\pm0.0028\)。不等式对每个尺度严格，数字含对边界环境和方差的抽样误差。这一检验固定的是微观小块边长 2，与 \(L=128\) 的 512 个边长 16 小块不同。[小块计算与方差预算](../script/block-interior-budget.py) · [数据](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/block-interior-budget-result.json)

## 对整条尺度路径的误差界

把全部要切的原最近邻键作上述中点装饰。沿三个轴轮流二分，对于块 \(B\) 记 \(b_B\) 为其完整外围中点，\(Y_B\) 为该块对根磁化 \(Y\) 的贡献。选定格上固定场强 \(h=1,2\)。令 \(z_{B,h}(b_B)=E_I[e^{hY_B}\mid b_B]\)，它只需一份真实**子盒**在指定边界下的普通场与零场配分比。给每个非根节点的 \(\log z_{B,h}\) 划宽度 \(\varepsilon_B\) 的格，同时保留负场以维持翻号对称，所得标签记为 \(t_B\)。原零场提供每个母块及两个子块的三个标签的联合律。用其条件表 \(P_B(t_l,t_r\mid t_B)\) 作为真正的相互作用，并只在末端小块取原磁化给定其标签的律。这个修改模型将一块以下的所有计算交给其母块，
\[
 \widehat z_{B,h}(t_B)=\sum_{t_l,t_r}P_B(t_l,t_r\mid t_B)
                    \widehat z_{l,h}(t_l)\widehat z_{r,h}(t_r).        \tag{2}
\]

对任意深度和任意树形，根上的每个对数配分比误差至多 \(\sum_{B\ne\mathrm{root}}\varepsilon_B\)。证明从真实条件边界出发。真正两个子块给定外边界与中间面后独立，所以真实母块标签下的配分比是 \(E[z_{l,h}(b_l)z_{r,h}(b_r)\mid t_B]\)。把每份替换成它在自身标签下的均值，逐构形付至多 \(e^{\pm(\varepsilon_l+\varepsilon_r)}\)。继续替换为已经实际递推出来的子块值，用正条件表相加即完成归纳。外部边界破坏两半镜像对称也适用。

例如总深度 \(m\) 取 \(\varepsilon_B=\varepsilon |B|/(m L^3)\)，四个场分别有误差至多 \(\varepsilon\)，\(D_I\ge D_{\rm tree}-5\varepsilon\)。每个场的标签数至多 \(2+4m/(\varepsilon\sqrt{V_L})\)，因为 \(|Y_B|\le |B|/(L^3\sqrt{V_L})\)。\(3/2\) 反设下，\(m=O(\log L)\)、\(\varepsilon\) 固定时这是每个场 \(L^{3/4+o(1)}\) 个值。若另给条件表施加调键，其磁性费用也必须计入。已有的四强四弱端点与这组标签表还没有一致比较，所以此界解决的是**以指定精度压缩真实接缝**。划档所需的子盒边界响应和三个标签的联合概率都依赖原模型，有限标签数也不是计算这些表的耗时上界。

## 真实面的有限试验

在自由盒的三个方向分别取一张中面，样本中按真实条件律抽取中点号。用前四条链冻结场单位及磁化分档，后四条独立链测定价格。每个全局构形的三张面一起归入同一条链。以面总磁化作 17 个正态分位区间时，边长 16、32、64 的 \(D_T-p_2\) 分别估为 \(0.0997(59),0.0810(91),0.0738(64)\)。同时保留面中央相对周边的磁化，用 \(33\times 7\) 个区间，分别为 \(0.1113(59),0.0952(92),0.0880(60)\)。这些是 (1) 右端的抽样估计。试验温度是数值临界估计，场的固定单位由训练盒估计。[单面核算](../script/face-report.py) · [各个读数与删除整链的误差](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/face-report-result.json)

完整试验在一个自由立方中作九次二分，也就是三个二倍长度的变化，底端有 \(8^3=512\) 个小块。每一条被切的原边只产生一枚真实中点，所有祖先和子孙共用。节点标签取**整个外边界**上中点号的和。根的外边界为空。最初只取一档时，底块独立，三个尺寸的根 \(D\) 都降到约 \(2\times10^{-6}\)。用 17 个分位档后，九层未调模型在 \(L=64\) 给 \(D=0.2086(63)\)，同单位的原模型为 \(0.1146(111)\)。在内部再记下来自当前兄弟接缝的份额并逐块调准方差，归一到各自真实方差估值后，九层模型给 \(D=0.1583(17)\)，同批原模型为 \(0.1045(71)\)。单张面的良好回传没有自动传到九层。[递推](../script/seam-tree.py) · [各深度对照](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/seam-tree-result.json) · [方差与边界的试验](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/seam-tree-calibration-result.json)

## 冻结的逐层调键

分位档把磁化最大的那些边界都放在同一档，而实场对这部分有较高权重。冻结的规则改在边界磁化的标准差单位中等距取 17 档，中心从 \(-4\) 到 \(4\)，两端包含剩余尾部。各母块使用原零场标签三元组的条件表。算完两个子块，读取它们**此时**在各自标签下的均值 \(m_i\) 和二阶矩 \(v_i\)，给条件表的每一项乘
\[
 \exp(a_B H),\qquad H=(v_l+v_r+2m_lm_r)/V_B^{\rm target},
\]
并在每个母标签下重新归一。这里用块**总磁化**的同一单位，\(V_B^{\rm target}\) 是原零场中该块总磁化的方差。选择 \(a_B\) 使在原母标签权重下的新 \(E H=1\)。导数是各标签中 \(H\) 的方差的加权平均。可实现性和参数限幅逐块在数值中检查。上式改变了子标签对的联合概率。将改完的概率和子块磁化的条件律卷积，得到用于下一层的条件律。根的 \(F(1), F(2)\) 和 \(r(2)\) 始终留作预测。固定 17 档与一般误差定理所用的条件场分档是两种不同的选择，前者仍缺无界尺度的解析误差界。

原始试验只用了 \(L=16,32,64\)。确认时冻结同一分档、九次合并和逐块方差条件，并新增 \(L=128\)。建模链只提供标签、方差和底端磁化。另一批独立原格 FK 链单独读原整盒的响应，测量时对七枚最大簇及余量的符号作条件平均。模型和原格的主要 \(r(2)\) 都用自己的零场标准差估值，同一个物理场强的读数也单列。对建模与验证分别重删整链，差的标准误按独立组相加。各次模拟固定 \(\beta=0.221654626\)。[冻结规则与复算](../script/seam-tree-confirm.py) · [独立确认数据](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/seam-tree-confirm-result.json)

| 自由盒边长 | 同尺寸零场标签树 \(r(2)\) | 独立原格 \(r(2)\) | 上一尺寸的表加当前二点所预报的 \(r(2)\) |
| ---: | ---: | ---: | ---: |
| 16 | \(0.8332\pm0.0051\) | \(0.8520\pm0.0042\) |  |
| 32 | \(0.8482\pm0.0053\) | \(0.8551\pm0.0023\) | \(0.8349\pm0.0046\) |
| 64 | \(0.8562\pm0.0035\) | \(0.8668\pm0.0013\) | \(0.8539\pm0.0054\) |
| 128 | \(0.8721\pm0.0053\) | \(0.8575\pm0.0091\) | \(0.8526\pm0.0053\) |

最后一列把较小盒的**全部**条件表和底端条件磁化律带到较大盒，只读较大盒对应位置的零场方差，重新给底块定单位并调每个母块的相互作用。\(64\to128\) 的预测与独立原格之差为 \(-0.0050\pm0.0105\)。较小的两次迁移分别低估 \(0.0202\pm0.0052,\ 0.0129\pm0.0056\)。因此不能把最后一档的精度外推给整条尺寸列。在 \(L=128\) 的 \(D\) 实验中，跨尺寸树给 0.1153，重读全部当前标签的树给 0.0996，独立原格给 \(0.1113\pm0.0073\)。九次合并的几何固定，边长从 16 增到 128 时，底端小块也从 2 增到 16。[只迁移小盒条件表的程序](../script/seam-table-transfer.py) · [预测及训练误差](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/seam-table-transfer-result.json)

## 有限标签的解析端点

上述方差校准还有一个与四强四弱卷积不同的解析用途。考虑一直归并到单自旋的二分树，用原根方差作单位。令 \(\sigma_B^2=\operatorname{Var}_{I_L}Y_B\)，\(\pi_B\) 是原零场标签边际。只要每个有正质量的标签有 \(\pi_B(t)\ge p_*>0\)，且每个块在交给母块前满足
\[
 \sum_t\pi_B(t)E_Q[Y_B^2\mid t]\le\sigma_B^2,                       \tag{4}
\]
就在旧的可用尺度上有一个与 \(L\) 无关的有限 \(s>0\)，使修改树在**原单位**中的 \(F'_Q(s)/s\le1/2\)。若根也成功匹配方差一，这给修改树本身的非高斯性。结论中的 \(s\) 可以很大，数值所用的 2 另作检验。

两项条件可以作为模型的构造规则。极稀少的档与其翻号档可对称并入其它档，直至非空档均有指定的最小质量，与有限表面上的状态数无关。若精确方差在选定的倾斜区间内不能达到，则取满足上盖的表。总有一张备用表，即在当前母块内按两份原子标签边际独立抽子标签，再用已经形成的两个子树条件律。这时两份磁化各自的均值为零，二阶之和由原铁磁方差的可加下界给 (4)。可以与待用表混合直到触及上盖。这个备用构造保证上盖，单独使用未必保持根方差。冻结试验中 511 个拼接均能精确配准。取足够小的固定质量阈值，如 \(10^{-6}\)，在这些有限经验表中无须合并非空档。无界尺寸上不能直接由试验推知每次都可精确配准。

证明令 \(u_B(t)=E_Q[Y_B\mid t]\)，则 \(|u_B(t)|\le\sigma_B/\sqrt{p_*}\)。先依次揭出树标签，第 \(j\) 层的根磁化条件均值为 \(U_j=\sum_{B\text{ 在 }j}u_B(t_B)\)。给定上一层，每个母块的两个子标签由当前条件表共同抽取，不同母块独立。该母块在下一步的条件均值增量取值范围的长度至多 \(2(\sigma_l+\sigma_r)/\sqrt{p_*}\)。逐块用 Hoeffding 引理，在叶站追加一次真实自旋的揭示。结合条件 Jensen 有
\[
 0\le F_Q(h)-\log E_Q e^{hU_k}
 \le \frac{C h^2}{p_*}\sum_{j>k}\sum_{B\text{ 在 }j}\sigma_B^2.       \tag{5}
\]
每个未调的真实终端小块若没有继续细分，也可用该块原磁化的 Wick 尾界。在概率至少 \(p_*\) 的标签中取条件后，磁化减去其条件均值的次高斯范数至多为 \(C\sigma_B\sqrt{\log(e/p_*)}\)，所以 (5) 加一次叶层的同类费用即可。该尾界直接来自 \(P(|Y_B|>u\mid t)\le\min(1,2e^{-u^2/(2\sigma_B^2)}/p_*)\)。这里终端的原格磁化由同一自由宿主取样。

即使 \(\sigma_B^2\) 用整盒内的原方差，每层之和仍至多为 \(C\chi_{C b}/\chi_L\)，推导与 (3) 相同，只须以无限格两点上盖盒内两点。在可用的二幂尺度，(5) 的尾和对 \(k\) 几何衰减。先固定 \(k\) 使 \(C p_*^{-1}\sum_{j>k}\sum_B\sigma_B^2\le1/16\)。再取 \(B_*=\sup_L\sqrt{2^k\sum_{B\text{ 在 }k}\sigma_B^2/p_*}<\infty\)。由 \(F_Q(2s)\le2sB_*+s^2/4\) 和对数配分函数的凸性，\(s\ge8B_*\) 即有 \(F'_Q(s)/s\le1/2\)。这条证明在分析细层时只需要二点和标签质量。要传回原模型，仍需估计**真实边界联合律**与当前标签树在相同固定场的差。根据 \(s=2\) 的数值不能代替这个大场估计。

在较小而实际用到的场强下，(3) 给另一条明确目标。令 \(Q\) 为逐层调准的有限标签树，则
\[
 D_I \ge D_Q-[D_Q-D(M_j)]_+-2S_j.
\]
只要在一列尺度上给真实边界条件均值的 \(D(M_j)\) 一个高于 \(2S_j\) 的固定下界，或将有限标签树与这份联合边界量的差控制在相同余量内，就可用旧的自由盒比较、紧性和矩传递得到无限原格的非高斯子列。[自由盒传回原场](terminal-response.md)

## 复算

在本尝试根目录运行下列命令。各采样模式根据模式、边长和链号独立定种子，原磁化验证链与建模链不重合。小块方差计算还读本目录之前的 \(L=8\) 独立长链。

~~~sh
uv run script/split-seam-sample.py --mode tile-orbit --sides 64 32 16 8
uv run script/split-seam-sample.py --mode face-report --sides 64 32 16
uv run script/split-seam-sample.py --mode tree-report --sides 128 64 32 16
uv run script/split-seam-sample.py --mode total-orbit --sides 128 64 32 16
uv run script/split-seam-sample.py --mode small-cell --sides 32 16
uv run script/corner-seam.py
uv run script/face-report.py
uv run script/seam-tree.py
uv run script/seam-tree-calibration.py
uv run script/seam-tree-confirm.py
uv run script/seam-table-transfer.py
uv run script/block-interior-budget.py
~~~
