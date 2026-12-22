# 指定宽度的四阶与带距离权的泡图

在无限零场最近邻三维临界自由态写 \(g(x)=\langle\sigma_0\sigma_x\rangle\)、\(Q_R=[-R,R]^3\cap\mathbb Z^3\)、\(\chi_R=\sum_{Q_R}g\)、\(B_R=\sum_{Q_R}g^2\)。固定非零非负紧支撑光滑窗 \(f\)，令 \(F_R=\sum_x f(x/R)\sigma_x\)，\(d_R=-\kappa_4(F_R)/\operatorname{Var}(F_R)^2\)。下文对 \(0<\epsilon<1\) 记
\[
 L_\epsilon(R)=1+\sum_{x\in Q_R}\left(\frac{1+|x|_\infty}{R}\right)^\epsilon g(x)^2 .
\]
每个充分大的整数宽度 \(R\) 上均有
\[
 d_R\ge c_{\epsilon,f}L_\epsilon(R)^{-C_\epsilon},\qquad
 L_\epsilon(R)\ge c_\epsilon (\log\log R)^{(1-\epsilon)/1400}.              \tag{1}
\]
例如 \(C_\epsilon=60000/(1-\epsilon)\) 足够。使用的原格二点谱比较及逐删域四点估计见[单侧选尺证明](past-bubble.md)。这里说明怎样从它的见证尺度返回**指定的窗和宽度**，以及如何从 (1) 限制整段尺度中四阶的小值。

## 大小两窗间的输送

先在有限自由图中记 \(\mathcal D(u,v,w,z)=-\kappa_4(X_u,X_v,X_w,X_z)\)。给定两枚非负形状 \(w,z\)，\(\mathcal D(\cdot,\cdot,w,z)\) 在带号方向上半正定。事实上，任意实外场 \(th\) 中的两自旋截断协方差由零场值上盖；乘正的 \(w,z\) 并求和，所得光滑函数在 \(t=0\) 取最大，二阶导数是 \(-\mathcal D(h,h,w,z)\)。由 Lebowitz 不等式，四个非负方向的 \(\mathcal D\) 也逐项非负。固定有限组窗而耗尽宿主，两个性质均保留。[Ding–Song–Sun，推论 1.3](https://arxiv.org/abs/2107.09243) · [四线性 Hölder 的原推导](https://github.com/TheorySwampland/ising-model/blob/18cfbfb38e5737cf6ed73278376a59634ab1a7a2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/defect-norm-spatial-converse.md)

对非负 \(u,v\)，三次固定对 Cauchy–Schwarz 给
\[
 \mathcal D(u,u,v,v)\le [\mathcal D(u^4)\mathcal D(v^4)]^{1/2}.
\]
先用固定对 \((u,v)\) 将左边的平方上盖于 \(\mathcal D(u,u,u,v)\mathcal D(u,v,v,v)\)，再各以 \((u,u),(v,v)\) 为固定对，消去公因子。若公因子为零，原不等式直接成立。对一般四个方向，先在最后两槽用一次 Cauchy–Schwarz，再在前两槽用一次，归约到上式。这给 \(\mathcal D(u,v,w,z)\le\prod_{h=u,v,w,z}\mathcal D(h^4)^{1/4}\)。

令 \(S_R=\sum_{x\in Q_R}\sigma_x\)，\(R\ge r\ge1\)，\(t=R/r\)。可以在 \(Q_R\) 中放下至少 \(ct^3\) 个互不相交的小立方 \(Q_r\)，也可以用至多 \(Ct^3\) 个小立方的平移覆盖它。保留不交小立方各自的四阶项得下界，给覆盖的全部混合四阶用上段 Hölder 及平移不变性得上界：
\[
 c t^3\mathcal D(S_r^4)\le\mathcal D(S_R^4)\le C t^{12}\mathcal D(S_r^4).
\]
一枚固定形状 \(f\) 可被大立方作逐点上盖，且 \(f\) 在一个小立方上有严格正下界。大、小立方之比固定，上式故给 \(\mathcal D(F_R^4)\asymp_f\mathcal D(S_R^4)\)。方差为 \(\operatorname{Var}(F_R)\asymp_f R^3\chi_R\)。得到保留磁化率的比较
\[
 c_f t^{-3}(\chi_r/\chi_R)^2 d_r\le d_R\le
 C_f t^{6}(\chi_r/\chi_R)^2 d_r.                                      \tag{2}
\]
由滑动红外界 \(\chi_R/\chi_r\le Ct^2\) 及磁化率单调，跨到相差因子 \(t\) 的任一方向至少保留 \(c_f t^{-7}\) 倍的归一缺口。[方差比较与滑动红外界出处](window-bubble-bound.md)

## 在单个指定的窗宽上使用截止以前的二点

对 \(R=2^j\)，令 \(A_i=2^{3i/2}g(2^i e_1)\) 并记
\[
 E_j=1+\sum_{i=0}^j 2^{-\epsilon(j-i)}A_i^2,\qquad K=2+\sqrt{E_j}.
\]
MMS 给二点平方壳和的上界 \(C A_i^2\)（常数个指标平移可吸收），也可在 \(2^{i-3}\le |x|_\infty<2^{i-2}\) 用 \(g(x)\ge g(2^ie_1)\) 给 \(A_i^2\) 收费。由此 \(E_j\asymp_\epsilon L_\epsilon(2^j)\)。普通整数 \(2^j\le R<2^{j+1}\) 时，上面的按壳估计及 \(A_{j+1}\le 2^{3/2}A_j\) 也给 \(L_\epsilon(R)\asymp_\epsilon E_j\)。

在 \(K<R^{(1-\epsilon)/20000}\) 时，[单侧选尺](past-bubble.md)给一个 \(k'\)，使 \(|k'-j|\le [20/(1-\epsilon)]\log_2(C_\epsilon K)\)。令 \(V=(C_\epsilon K)^{1+20/(1-\epsilon)}\)。同格跨球与真实删域的比较给 \(d_{2^{k'}}\ge c V^{-128}\)。由 (2) 移回 \(R\) 只需再付 \((C_\epsilon K)^{-140/(1-\epsilon)}\)。分支 \(K\ge R^{(1-\epsilon)/20000}\) 中可以直接用 \(d_R\ge c_f R^{-3}\)：在正平台上将第三、四端取为同一站 \(x\)，保留准确的 \(\mathcal D(a,b,x,x)=2g(a-x)g(b-x)\)，对所有这类 \(x\) 及平台内的第一、二端求和，除以 \(\operatorname{Var}(F_R)^2\) 即得。两支均蕴含 (1) 的第一式。第二式在单侧选尺证明中用见证宽度与其**同宽**上界比较，故可保留较好的 \((1-\epsilon)/1400\)。若在指定的原宽上保留 \(H_R=\chi_R/R^{3/2}\)，(1) 的第一式与该宽度的上界还给
\[
 H_R^2 L_\epsilon(R)^{C_\epsilon}\ge c_{\epsilon,f}(1+\log B_R).
\]
因此同一宽度磁化率越小，对早先平方二点的带权和所需的下界越高。

## 一段宽度内的小四阶占多少

取 \(\alpha=1/C_\epsilon\)。窗宽从一个固定的 \(2^{j_f}\) 起算，使窗的正平台始终含有格点。以下求和和计数限于 \(j\ge j_f\)，有限个初项并入窗常数。对整数 \(0\le a\le a+h\le b\)，几何级数给
\[
 \sum_{j=a+h}^b d_{2^j}^{-\alpha}\le C_{\epsilon,f}\left[
 (b-a-h+1)+2^{-\epsilon h}E_{a-1}+\sum_{i=a}^b A_i^2\right],           \tag{3}
\]
其中 \(E_{-1}=1\)。因此对于任何截止 \(R\) 以及 \(0<\tau\le1\)，
\[
 \sum_{2^j\le R}d_{2^j}^{-\alpha}\le C_{\epsilon,f}(1+B_R),\qquad
 \#\{j:2^j\le R,\ d_{2^j}\le\tau\}\le C_{\epsilon,f}\tau^\alpha(1+B_R).   \tag{4}
\]
第一式用 \(B_R\gtrsim\log R\) 吸收宽度数。局部式 (3) 可直接对选定带宽使用，\(\sum_{i=a}^b A_i^2\) 只向该带和内端固定倍率的缓冲区收费。区间以前的平方质量按 \(2^{-\epsilon h}\) 衰减。由 (2)，还可将二幂计数换成 \(ds/s\) 的积分，常数随 \(f,\epsilon\) 改变。

例如，若截止序列上 \(B_R=(\log R)^{1+o(1)}\)，则对于任意固定 \(0<\theta<1\)、\(\eta>0\)，\([R^\theta,R]\) 中除 \(o(\log R)\) 枚以外的全部二幂宽度都满足 \(d_s>(\log s)^{-\eta}\)。事实上令 \(J=\lfloor\log_2R\rfloor\)，这一段的例外数由 (4) 至多为 \(C_{\epsilon,f,\theta,\eta}J^{1-\alpha\eta+o(1)}\)。若一开始只掌握本环带的质量，则 (3) 保留真实的内边界费用。每处四阶均取同一枚预定窗；所有结论仍容许缺口随宽度消失。


同样可以只知道指定环带的增量。记 \(m_R=1+(B_R-B_{R^\theta})/\log R\)，设 \(m_R=(\log R)^{o(1)}\)。取 \(a=\lceil\log_2(R^\theta)\rceil+5\)，使向内平移的 MMS 收费壳都在环带内。若起始记忆 \(\log(2+E_{a-1})=o(\log R)\)，在 (3) 略去最前面 \(h=\lceil\epsilon^{-1}\log_2(2+E_{a-1})\rceil=o(\log R)\) 枚宽度。于是环带内其余的例外数仍至多为 \((\log R)^{1-\alpha\eta+o(1)}\)。在 \(p_*=\liminf[-\log g(se_1)]/\log s=3/2\) 分支，由轴指数定义有 \(A_i\le 2^{o(i)}\)，故对每个固定 \(0<\theta<1\) 都有这项记忆控制。这里并未假设截止以前的泡图也有准对数上盖。

对任意分支，三维红外上界给 \(E_{a-1}\le C2^a\)。故对任意 \(0<\theta<1/2\) 和固定 \(2\theta<\theta'<1\)，可选足够接近一的固定 \(\epsilon\)，使 \(\epsilon(\theta'-\theta)>\theta\)。仅凭上述环带增量，在子环带 \([R^{\theta'},R]\) 内，\(d_s\le(\log s)^{-\eta}\) 的二幂宽度个数至多为 \((\log R)^{1-\alpha\eta+o(1)}\)。相较[前次许多宽度的结论](bubble-density.md)，(3) 在这段里把所有例外一起计数，并可保留每一宽度在本段内的位置。

## 从小四阶追到较早一枚原窗

原格另有逐宽的[反泡图下界](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)，即 \(d_s\ge c_f\chi_s^2/(s^3B_s)\)。MMS 给 \(A_i^2\le C\chi_{2^i}^2/2^{3i}\)。于是这次测得的近期二点质量可再用真实四阶的历史上盖：
\[
 d_{2^j}^{-\alpha}\le C_{\epsilon,f}\left[1+
 \sum_{j_f\le i\le j}2^{-\epsilon(j-i)}B_{2^i}d_{2^i}\right].          \tag{5}
\]
这里的源在每一步均是同一形状的原格磁窗。有限个初始宽度只贡献常数。令 \(J_0=\lceil(2/\epsilon)\log_2(2+B_{2^j})\rceil\)。由于 \(0\le d_s\le2\)，\(i<j-J_0\) 的部分至多为常数，故当当前缺口足够小时，
\[
 \max_{\max(j_f,j-J_0)\le i\le j}d_{2^i}\ge
             \frac{c_{\epsilon,f}}{B_{2^j}d_{2^j}^{\alpha}}.           \tag{6}
\]
无论当前缺口大小，这段至多 \(O_\epsilon(1+\log B_{2^j})\) 枚相邻宽度中必有一个满足
\[
 d_{2^i}\ge c_{\epsilon,f}(1+B_{2^j})^{-1/(1+\alpha)}.                \tag{7}
\]
事实上若当前值已过右侧门槛则可取 \(i=j\)，否则应用 (6)，常数依次调小。(5)–(7) 在历史泡图很大时依然可有趋零右端。
