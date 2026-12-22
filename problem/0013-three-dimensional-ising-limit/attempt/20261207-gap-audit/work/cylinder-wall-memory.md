# 单端自由侧柱的磁记忆与原格四阶

在三维单位最近邻 Ising 的精确体临界点，侧壁完全自由。把一张横截面固定为正，在柱内隔开一段轴向距离，读一枚磁窗的符号。以下下界把这个读数传回零场、无限体积自由态的固定体窗。还可以只在一枚有限柱里检测一个事件：从两端固定正壁出发的 FK 簇均未碰到指定的小立方。柱里允许其它位置有任意多条横穿路。

## 两个可在有限盒直接测的量

取宽 \(W\in4\mathbb N\)。在 \(H=[1,W]^2\times[-W,3W]\) 的各面取自由边界。\(A,B\) 为形状和非负权完全相同的两个平移体窗，居中于 \(z=-W/4,W\)，支撑分别严格在 \(z<0\)、\(0<z<3W\)。例如可取边长 \(2\lfloor W/8\rfloor+1\) 的均匀立方。定义
\[
 V_J=\operatorname{Var}_{H,0} J,\quad
 d_H(J)=-\kappa_{4,H,0}(J)/V_J^2,\qquad
 \rho_W=\frac{\langle AB\rangle_{H,0}}{\sqrt{V_A V_B}}.
\]
另在同截面的有限柱 \([0,3W]\) 仅将两端钉正，取常规 Edwards–Sokal 边图。记 \(p_W\) 为 \(\operatorname{supp}B\) 内**所有站均无实开路触及任一端面**的概率。端面认同只用于抽样。所计的边界簇是在实体图中触及两端之一的所有分量的并。

对每一个这样的有限图都有
\[
 \boxed{\qquad d_H(A)^{3/4}d_H(B)^{1/4}
              \ \ge\ \frac{3\,\rho_W^3}{4\log(1/p_W)}.\qquad}       \tag{1}
\]
在全格令 \(V_\infty=\operatorname{Var}_{\infty,0} A=\operatorname{Var}_{\infty,0} B\)，
\(d_\infty=-\kappa_{4,\infty,0}(A)/V_\infty^2\)。还有
\[
 d_\infty\ \ge\
 \left(\frac{V_A}{V_\infty}\right)^{3/2}
 \left(\frac{V_B}{V_\infty}\right)^{1/2}
 \frac{3\,\rho_W^3}{4\log(1/p_W)}.                                  \tag{2}
\]
两个方差比在这些固定几何中都有与 \(W\) 无关的正下界。具体地，在每窗内部嵌入尺度 \(\epsilon W\) 的一枚小正窗和其外面的固定大倍径自由立方，六面镜像比较保留小窗全格方差的一半。滑动红外界 \(\chi_{\epsilon W}\gtrsim\epsilon^2\chi_W\) 给大窗所需的固定份额。均匀立方的负四阶还可逐点上送给覆盖它的固定光滑正窗，两种窗的全格方差均与 \(W^3\chi_W\) 同阶。由场的紧性及矩传递，只需在无界宽度上使 (1) 右侧有统一正下界，就得到真正的非高斯体场子列。[内窗的方差比较](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/interior-cylinder-scale.md) · [原场的矩和紧性](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md)

**证明。** 记 \(G=\langle AB\rangle_{H,0}\)、\(U=-\kappa_{H,0}(B,A,A,A)\)。对左侧加正场 \(tA\)。混合 Lee–Yang 响应不等式给所有 \(t\ge0\)
\[
 \langle B\rangle_{tA}\ge \frac{Gt}{1+t^2U/(6G)}.
\]
在 \(t^2=6G/U\) 取值。条件于第零层和 \(3W\) 层的全部号，中间的条件律与左侧场无关。由边界单调性，将这两层全部钉正后的均值 \(m=\langle B\rangle_{++}\) 满足 \(m^2U\ge3G^3/2\)。[混合正场响应 MR2–MR4 及其 Lee–Yang 证明](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/mixed-source-response.md)

在 \(++\) 柱把 \(B\) 对无色边图作条件期望，所得 \(N_B\) 正好是触壁簇在窗内的非负磁权，且 \(EN_B=m\)。对任意实 \(s\)，Ding–Song–Sun 的任意外场协方差界把 \(\log E_{++}e^{sB}\) 的二阶导数上盖于同一活动域的零场自由方差，再由 GKS 增域上盖于 \(V_B\)。条件 Jensen 因而给 \(E e^{s(N_B-m)}\le e^{s^2V_B/2}\)。在 \(s=-m/V_B\) 取值可得
\[
              p_W=\Pr(N_B=0)\le e^{-m^2/(2V_B)}.
\]
合并得到 \(U\ge 3G^3/[4V_B\log(1/p_W)]\)。[Ding–Song–Sun，推论 1.3](https://arxiv.org/html/2107.09243v3#S1) · [既有全接线盒中的条件着色与集中](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/wired-patch-pressure.md)

为上盖同一混合四阶，写 \(Q(X,Y,S,T)=-\kappa_{4,H,0}(X,Y,S,T)\)。固定非负权 \(X,Y\)，零场是 \(\operatorname{Cov}(X,Y)\) 对任意有号外场的最大点，故 \(Q(X,Y,\cdot,\cdot)\) 半正定。对 \(AA,AB,BB\) 分别用 Cauchy–Schwarz，即有 \(Q(AAAB)\le Q(AAAA)^{3/4}Q(BBBB)^{1/4}\)，简写表示四个槽。代回得 (1)。各纯四阶再用零场负四阶的增键单调性上盖于全格同一平移窗的负四阶，便得 (2)。[原四线性 Hölder 界](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/linearized-fourpoint-spectrum.md) · [增键单调性与勘误](https://arxiv.org/abs/2611.09151)

## 从单端出发，容许任意多倍柱宽

令 \(\chi_r=\sum_{|x|_\infty\le r}\langle\sigma_0\sigma_x\rangle_{\infty,0}\)。固定 \(\eta>0\)，考虑 \(\chi_{2r}\ge(1+\eta)\chi_r\) 的整数 \(r\)。取横宽 \(W=Mr+O(1)\)，其中 \(M=M_\eta\) 是充分大的固定常数。可选一个固定形状、时间反射对称、非负的光滑窗，其直径至多 \(r/8\)。将其两份镜像摆在第零层之前和第 \(n\) 层之后，靠近各自的截面。记后窗为 \(B\)，左窗为 \(A\)，用这一固定形状在全格的 \(d_\infty(r)\) 归一。只在第零层钉正，在自由侧半无限柱记
\[
 q_+(W,n)=\Pr_+(B\le0).
\]
存在只依赖所选几何及 \(\eta\) 的 \(c,C>0\)，使 \(n\ge r\) 时
\[
 \boxed{\qquad q_+(W,n)
   \le \exp\!\left[-\frac{c\, e^{-Cn/W}}{d_\infty(r)}\right].\qquad} \tag{3}
\]
故对任何先固定的纵横比，若 \(q_+\) 在这样的无界增长尺度有统一正下界，就得到同一个平滑原窗的非高斯子列。对某个充分小的固定 \(\eta>0\)，这样的增长步在二幂尺度上确有正下密度，由临界有限集判据 \(\chi_r\ge c r\)、固定倍径上界和对数望远镜即得。[增长尺度及六面比较](film-wall-response.md)

这里需要把磁腿沿**同一根**侧壁自由的长管传递。先在双向无限的零场柱中用其真实转移。写 \(h_r=\chi_r/r^3\)、\(q(r)=G_\infty(0,re_1)\)。壳增长及 MMS 给 \(q(r)\ge c_\eta h_r\)。在两块间的空隙取 \(k_0=\lfloor r/2\rfloor\)，保证所有跨块点对的 \(\ell^1\) 距离不超过 \(r\)。全格每腿至少为 \(q(r)\)。在柱内嵌入包含两窗的大自由立方，六面镜像损失每对至多 \(Cq(\lfloor cW\rfloor)\le C h_r/M\)。每窗取权重和一，则 \(V_\infty\le C h_r\)，所以双向柱的跨窗协方差 \(C(k_0)\ge c V_\infty\)。此步也可对离侧壁至少 \(W/4\) 的固定平移做，常数一致。

在轴向做反射后，间隙 \(k\) 的未钉柱协方差是 \(C(k)=\langle v,P^k v\rangle_\pi=\int_{[0,1]}\lambda^k\,d\nu(\lambda)\)。\(P\) 是用 Perron 向量归一的真实平衡转移，\(v\) 是给定边层后的半窗条件均值，\(\|v\|_\pi^2\le V_\infty\)。最近邻转移在两份横向对角因子之间是正定的单站垂直核之张量积。Jensen 给 \(C(k)\ge C(0)[C(k_0)/C(0)]^{k/k_0}\) 于 \(k\ge k_0\)；端层的一个格距偏移只改变常数。于是 \(C(n)/V_\infty\ge c e^{-Cn/W}\)，包含随 \(W\) 漂移的长宽比。该正谱论证在旧库已用于 SQ 尖层。在这里体窗的短距供应只用此次壳增长。[自由横截面正谱延长的先例](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/interior-cylinder-scale.md)

把左侧加场及第零层钉正的论证用于这根柱，得 \(m_+^2/V_\infty\ge 3[C(n)/V_\infty]^3/(2d_\infty(r))\)。其中 \(m_+=E_+B\)，左侧源与未来在给定第零层后条件独立。可先在有限自由零场管施有限源，再耗尽两端；固定宽的正转移给唯一极限，条件于第零层全正也有相同的右半管极限。任意外场协方差比较使 \(B-m_+\) 的次高斯方差参数至多 \(V_\infty\)，取零阈值得 (3)。

这也测到轴向平衡的失忆时间。若 \(\pi\) 是双向零场柱的一层平衡律，\(\mu_n=P^n(+,\cdot)\)，用 \(m_+/2\) 为阈值，在两律下观察同一个未来窗。两侧误判率均至多 \(e^{-m_+^2/(8V_\infty)}\)。给定第 \(n\) 层以后它们使用相同的转移，故
\[
       1-\|\mu_n-\pi\|_{\rm TV}
       \le 2\exp[-c e^{-Cn/W}/d_\infty(r)] .                        \tag{4}
\]
若 \(d_\infty(r)\to0\)，则在任意固定倍数柱宽后，总变差都趋于一；甚至在 \(n/W\le (2C)^{-1}\log(1/d_\infty(r))\) 时仍如此。这里的步数是平衡 Ising 模型的空间层数。

## 有限柱如何检测单端条件

在 \(n=W\) 的半柱于 \(z=3W\) 条件化，再把这一层钉正，按 FKG 得 \(\Pr_+(B\le0)\ge\Pr_{++}(B\le0)\)。在边界簇避开体窗时，给其余 FK 簇公平着色，\(B\) 的条件律关于零对称。因此 \(\Pr_+(B\le0)\ge p_W/2\)。这一比较对装在被测立方内的任意更小的非负光滑窗都成立。在壳增长尺度 \(W=Mr+O(1)\) 上，只须 \(p_W\) 本身有不消失的子列；此时 (3) 已给真实原磁腿，免于另证有限盒的 \(\rho_W\)。反之，使用 (1)–(2) 的有限盒双观测时，任何给出常数的宽度子列均可使用。

也可在中央带中观察位置随机的空洞。若以固定正概率出现一枚边长 \(\epsilon W\) 的未触壁立方，且该立方位于距侧壁至少 \(W/4\)、轴向深度介于 \(W\) 和 \(2W\) 的区域，一个只依赖 \(\epsilon\) 的有限固定网格可在其中放入一整枚测试窗。至少一枚预定窗在进一步子列上的避让概率有正下界。窗径取小于 \(r/8\) 与 \(\epsilon W/10\) 的固定比例，(3) 的证明逐窗适用。同一簇的全接线盒覆盖与稠密性在旧库已有更精细的尺度估计。此处的差别是保持侧壁自由、由一端沿轴向传播，远离端面的有线簇仍须实际访问窗内。[全接线盒的已有覆盖结论 (7)–(9)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/cold-magnetic-phase-space.md)

## 尚缺的三维估计

需在无界的一列增长尺度证明两端边界簇对一个宏观子块的避让概率有固定下界，或直接控制 (2) 中两项有限盒读数的组合。旧平膜判据控制指定截面之间**完全没有贯通**的概率；这里即使柱内其它部分有许多贯通，目标方块仍能避开两个端面。已知的柱谱估计可在 \(n/W\) 随宽度增长时抹去硬端记忆；(3) 的 \(e^{-Cn/W}\) 同时变小，因而这个估计无法独立给出常数四阶。高斯反设下以两枚普通正边界单臂的乘积上盖真实热积分，已知连上盖表达式本身都会发散。实测与尺度限制见[有限柱试算](cylinder-measurement.md)。[原硬端估计 (10)–(11)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/hard-face-pressure.md)
