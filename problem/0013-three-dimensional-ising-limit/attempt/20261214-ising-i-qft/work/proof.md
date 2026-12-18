Owner，Lacia 这次沿原稿、历史尝试和证明依赖重新推导后，**修正上一轮对任意极限版的判断。四条命题在一般正确定性归一化下都有可以闭合的数学证明路线，均可接 OS II reconstruction。** 最重要的新判断是，全尺度平方泡界已有相当完整的候选证明，而且可以把其中的整盒命中估计接入 Ising I v3 已有的帐篷校正，省去原候选稿最后的连续逆谱论证。

这里的“闭合”是 Lacia 对书面数学证明的判断。下文给出实际推导，尤其展开尚未形式化的部分。目前不能把四条都标成 Lean 已核。

# 一、结论总表

固定题定三维最近邻临界自由态 \(\nu\)，记
\[
M_a(f)=a^3\sum_{x\in\mathbb Z^3}\sigma_x f(ax),
\qquad X_a=z(a)M_a,\qquad z(a)>0.
\]

| 命题 | 一般归一化下的结论 | 本次数学判断 | 主要依据 |
|---|---|---|---|
| A₁ | 存在 \(\nu,z,(a_j),\mu,R\)，得到非零 QFT | **可闭合** | v3 已有选列构造，加 Schwartz 聚类及重建桥接 |
| A₂ | 任给 \(\nu,z,(a_j)\)，若 \(X_{a_j}\Rightarrow\mu\ne\delta_0\)，在原列得到非零 QFT | **可闭合** | 全尺度二点比较、全矩传递、任意场极限的旋转证明 |
| B₁ | 存在同一组见证，得到严格非高斯 QFT | **可闭合** | v3 记录泡界加固定四端换源，或分离解析性加强 |
| B₂ | 每个给定非零弱极限在原列得到严格非高斯 QFT | **有完整的纸面补证，建议优先独立复核** | 全尺度平方泡证明加固定四端换源 |

四条均保留同一个极限律、全部混合矩及题面指定的
\[
\mathrm{OS}\ 2\ \mathrm{E2.InteriorPositiveTime}\ \mathrm{E4.Schwartz},
\qquad \mathrm{OriginalGrowth}.
\]
重建同时保留正反射配对、同一 Schwinger 族的 Wick 伙伴、Wightman 增长与唯一性、\(W_1=0,\ W_2\ne0\)。B₁、B₂ 还保留任意四个非零非负 Schwartz 测试的严格负号和 \(W_4^{\mathrm T}\ne0\)。

**A₂ 不需要等待全尺度平方泡界。B₁ 也不需要。** 全尺度的新论证主要决定 B₂。

---

# 二、核查材料和依赖关系

以下用短名标记本地原文，行号按本次只读读取的文件计算。

| 短名 | 原文 |
|---|---|
| P | [Ising I v3，paper.tex](research-release/manuscript/three-dimensional-ising/non-gaussian-qft/v3/en/paper.tex) |
| D | [20261211-critical-magnetic-path](research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-critical-magnetic-path/) |
| T | [20261211-tangent-uniqueness](research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/) |
| F | [20261214-fixed-point-subtraction/work/bubble.md](research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261214-fixed-point-subtraction/work/bubble.md) |
| J | [20261213-bridge-entropy/work/jlshape.md](research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261213-bridge-entropy/work/jlshape.md) |
| R | [旧 Ising 主仓 3.3.4 工作目录](Topic/ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/) |
| L | [三维 Ising Lean 研究仓](Lean/three-dimensional-ising--lean/research/) |
| O | [上游 OS reconstruction 独立接口](LeanRef/osterwalder-schrader-reconstruction--lean--xiyin137/os-reconstruction/verification/comparator/) |

已核对 J 对应 `76e698e1`、F 对应 `94f8d401`、T 的 `higher/bootstrap.md` 和 `core/hit.md` 对应 `176765b9`、P 对应 `989d7b7b`，上述文件与指定历史版本内容一致。也检查了 F 之后至 `978ae5a7` 的相关尝试及研究任务池里的主要订正记录。

最有价值的发现是 T 还有一份按证明顺序组织好的英文稿：

- [T/paper/statement.tex，第 15–66 行](research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/paper/statement.tex#L15) 已明确声明全尺度平方泡、严格下增长和任意四窗结论。
- [T/script/build.py，第 11–46 行](research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/script/build.py#L11) 说明该稿怎样引入 D 的旧章节及替换容量末项。
- [T/higher/bootstrap.md，第 5–94 行](research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/higher/bootstrap.md#L5) 给出中文核心推导。

J 第 19 行列出的热通道、四色识别、磁热首项和热秩一等依赖，对于本任务可以全部绕开。F 第 10–87 行已经指明了更短的方向。

下文先给 B₂ 最关键的证明，再处理四条共用的连续场和重建部分。

# 三、全尺度平方泡界

## 3.1 基础估计

写
\[
q(r)=G(re_1),\qquad
\chi_r=\sum_{x\in Q_r}G(x),\qquad
B_r=\sum_{x\in Q_r}G(x)^2.
\]

为方便后面的精确尺度选择，本报告采用
\[
J_r=\frac{\chi_r^2}{r^3},\qquad w_r=\frac{B_r}{J_r}.
\]
T 的一部分文件用 \(r^3q(r)^2\) 表示 \(J_r\)。两者由下述比较统一可比。

P 第 514–541、590–654、698–795 行给出
\[
\begin{aligned}
G(x)&\asymp q(\|x\|_\infty),\\
\chi_r&\asymp r^3q(r),\\
c(r/R)^2&\le \frac{q(R)}{q(r)}
                  \le C r/R,\qquad 1\le r\le R,\\
cR/r&\le\frac{\chi_R}{\chi_r}\le C(R/r)^2.
\end{aligned}\tag{1}
\]

特别地
\[
B_{2r}-B_r\asymp J_r,\qquad
J_{2r}\asymp J_r,\qquad B_r\ge cJ_r.
\tag{2}
\]

这些是**全尺度粗比较**。其中磁化率上侧的滑动估计亦见 [Aizenman–Duminil-Copin 第 5.6 定理](https://arxiv.org/pdf/1912.07973v4#page=28)。

核查中尤其注意了 P 第 755–795 行反向比较的逻辑。其先用删点变分及规定势能量上界得到
\[
R^6q(R)\lesssim R^2\chi_R^2\,t/\chi_t.
\]
令 \(a(n)=\chi_n/n\)。若 \(a(t)\) 比 \(a(R)\) 大足够多，上式将迫使所有后续倍增步满足 \(a(2R)\le3a(R)/4\)，与临界下界 \(\chi_n\ge n/6\) 矛盾。因此 (1) 的成立无需预先使用严格的 \(3/2\) 幂。

需要补证的目标就是
\[
\boxed{\sup_{R\ge1} w_R<\infty.}\tag{3}
\]

一旦有 (3)，由 (2) 得某个 \(\eta>0\) 使
\[
\frac{B_r}{B_R}+\frac{J_r}{J_R}
 \lesssim (r/R)^\eta.
\]
于是
\[
\frac{\chi_r}{\chi_R}\lesssim(r/R)^{(3+\eta)/2},
\qquad
\frac{q(r)}{q(R)}\lesssim(R/r)^{(3-\eta)/2}.
\tag{4}
\]
在 \(g_r=\sqrt{q(r)}\) 的记号下，这正是所需的严格滑动幂
\[
g_R/g_r\gtrsim(r/R)^\gamma,\qquad \gamma<3/4.
\]

P 第 112–117 行的原结论仅给某个 \(\delta>0\) 使 \(\chi_r^2/r^{3+\delta}\) 无界。不能直接从它得到 (4)。

## 3.2 有限图正场反泡估计

来源为 [T/field/positive-field.md，第 20–77 行](research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/field/positive-field.md#L20) 和 [T/paper/magnetization.tex，第 19–99 行](research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/paper/magnetization.tex#L19)。

这是接线臂上游最值得留意的一步。

在有限零场铁磁图上取 \(f\ge0\)，令 \(Y=\sum f_i\sigma_i\)，在场 \(hf\) 下记
\[
M(h)=\langle Y\rangle_{hf},\qquad
\Gamma_h(i,j)=\operatorname{Cov}_{hf}(\sigma_i,\sigma_j).
\]
则对任意 \(a_i\ge0\)，有
\[
[M-hM']\sum_{i,j}a_i a_jG(i,j)\Gamma_h(i,j)
\ge \frac{h^3}{27}
 \left(\sum_i a_i((\Gamma_h f)_i)^2\right)^2.
\tag{5}
\]

**四标计数的核查。**

加一枚自由鬼站，两份独立无源电流，鬼边强度 \(hf_i\)。剥去鬼边，每个单位保留物理端的一枚带色标记。每个物理并分量内，每种颜色的标记数都是偶数。

令 \(N_{2k}\) 数恰有 \(2k\) 个标记的分量，\(D\) 为揭去全部有标记分量后得到的零场余图。换源和配分分解给出
\[
\begin{aligned}
\mathbb E G_D(i,j)&=\Gamma_h(i,j),\\
\mathbb E\sum_{k\ge1}kN_{2k}&=hM(h),\\
\mathbb E N_2&=h^2M'(h),\\
\mathbb E N_4&=\frac{h^4}{6}
                    \mathbb E[-\kappa_{4,D}(Y_D)].
\end{aligned}\tag{6}
\]

最后一式中，先揭出**除被计分量外**的所有有标分量。给待插入的四个标记编号，除以 \(4!\)。两色均为偶数的分配共八种，在全连事件上各自的权均为 \(-\kappa_{4,D}/2\)，因此系数为 \(8/(2\cdot4!)=1/6\)。重复端点同样成立。

这避免了对非零外场的四阶累积量作符号假设。

由 (6) 得
\[
M-hM'\ge \frac{h^3}{3}\mathbb E[-\kappa_{4,D}(Y_D)].
\]
再对每一张实际余图用有限图反泡不等式
\[
\left(\sum_i a_i((G_Df)_i)^2\right)^2
 \le9(-\kappa_{4,D}(Y_D))
            \sum_{i,j}a_i a_jG_D(i,j)^2.
\]

该加权形式见 [D/paper/fourth.tex，第 5–60 行](research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-critical-magnetic-path/paper/fourth.tex#L5)。也可在 P 第 497 行将访问权改为 \(a_x/F_x^2\) 直接得到。由于 \(0\le G_D\le G\)，Jensen 和 Cauchy–Schwarz 给出 (5)。

Lacia 另作了纯内存整数枚举，核对四个小图上 (6) 的协方差和二、四标计数，包括断开、孤点、非均匀场等情形，结果一致。该检查只辅助验证计数。

**传到临界等温线。**

取有限支撑 \(0\le f\le1\)、\(S=\sum f_i\)、\(m_f=M/S\)、\(\chi_f=m_f'\)。在 (5) 取 \(a=f\)，分解距离 \(\le L\) 与 \(>L\) 得
\[
m_f-h\chi_f\gtrsim
 \frac{h^3\chi_f^4}{B_L+q(L)\chi_f}.
\]
由 (1)
\[
B_L\le B_R+CJ_R L/R,\qquad L\ge R.
\]
取 \(L=R\max(1,\sqrt{\chi_f/\chi_R})\)，再令
\[
b_R=(R^3\chi_R)^{-1/2},\quad
v_R=\chi_R/R^3,\quad u(t)=m_f(tb_R)/\sqrt{v_R}.
\]
得到
\[
u(t)\gtrsim t^3\frac{u'(t)^4}{w_R+\sqrt{u'(t)}}.
\]
按分母两项分别放缩，积分得
\[
m(tb_R)\lesssim \sqrt{q(R)}
       \big(w_R^{1/3}t^{1/3}+t^{1/5}\big).
\tag{7}
\]
常数与 \(f\) 支撑无关，因此可取不断扩大的盒指标逼近齐次磁场。

此处始终保留 \(w_R\) 的损失，**没有使用 (3)**。

## 3.3 分隔集的非负补偿场

来源为 [T/core/barrier.md，第 3–63 行](research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/core/barrier.md#L3)。

有限图上写 \(P_J(h)=\log Z_J(h)-\log Z_J(0)\)。非负源 \(u,v\) 由不交于两支撑的顶点集 \(F\) 分隔，记 \(H=u+v\)。则
\[
0\le P_J(H)-P_J(u)-P_J(v)
\le P_J(H)-\min_{\substack{b\ge0\\\mathrm{supp}\,b\subset F}}
                                    P_J(H-b).
\tag{8}
\]

这一步的有号场输入可以直接取 [Ding–Song–Sun 定理 1.1 和推论 1.3](https://arxiv.org/pdf/2107.09243v3#page=2)。它给出任意实背景下的协方差上盖，以及
\[
m_i(H-b)+m_i(H+b)\le2m_i(H).
\]

验证 (8) 的办法是允许每条键 \(K_e\in[0,J_e]\) 变化，令
\[
V(K)=\min_{b\ge0,\ \mathrm{supp}\,b\subset F}P_K(H-b).
\]
极小点唯一，满足 \(m_i(H-b)\le0\) 于 \(F\)，且活跃处等于零。极值差商给
\[
\partial_{K_{ij}}V
=\langle \sigma_i\sigma_j\rangle_{K,H-b}
 -\langle \sigma_i\sigma_j\rangle_{K,0}
\le m_i m_j.
\]

最大化 \(V(K)-\epsilon\sum K_e\)。每条仍为正的键都有 \(m_i m_j\ge\epsilon\)，故每个非平凡连通分量上的磁化严格同号。碰到 \(F\) 的分量只能全负，但其压力增量由凸性和互补条件满足
\[
0\le P_{K,\mathrm{comp}}(H-b)
 \le\sum_{\mathrm{comp}}(H_i-b_i)m_i\le0.
\]
其他分量至多含一种源。再用 GKS 并令 \(\epsilon\downarrow0\)，即得 (8)。

若 \(F\) 分成 \(N\) 个内部二点均不低于 \(q_0\) 的块，而 \(M=\sup_F m_i(H)\) 满足 \(2M<\sqrt{q_0}\log(3/2)\)，则
\[
P_J(H)-P_J(u)-P_J(v)\le C N M^2/q_0.
\tag{9}
\]
因为活跃点上 \(m_i(b)\le2M\)，每块总补偿 \(s\) 满足
\(2Ms\ge\log(1+q_0s^2/2)\)，先在 \(s=1/\sqrt{q_0}\) 使用凸性排除大支，再得 \(s\lesssim M/q_0\)。

在小场极限还得到两条后面实际使用的不等式。写 \(Q\) 为图上零场协方差，
\[
2uQv\le
\sup_{b\ge0,\ \mathrm{supp}\,b\subset F}
      \{2bQ(u+v)-bQb\},
\tag{10}
\]
以及对被 \(F\) 分开的两点 \(a,b\)，
\[
Q(a,b)\le
\frac{2\max_F Q(a,i)\max_F Q(i,b)}
      {\min_{i,j\in F}Q(i,j)}.
\tag{11}
\]

没有发现该优化方向或符号上的错误。

## 3.4 接线单臂只需在起始记录上成立

来源为 [T/core/wired.md，第 3–41 行](research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/core/wired.md#L3) 和 [T/paper/wired.tex，第 2–22 行](research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/paper/wired.tex#L2)。

记 \(a_r^+\) 为全正盒边界的中心磁化，\(p(n)\) 为全正平面外深度 \(n\) 的磁化。由场的单调性、GHS 次可加性及临界磁化连续性，
\[
p(n)\downarrow0,\qquad a_n^+\le6p(n).
\]
这里可使用 [Aizenman–Duminil-Copin–Sidoravicius 推论 1.5](https://arxiv.org/pdf/1311.1937v3#page=9)。与 DSS 的边界影响比较合用，也允许下面的周期盒局部极限。

置 \(d(A)=\min\{n\ge1:p(n)\le A\}\)，
\[
A=\sqrt{q(r)},\quad A'=\sqrt{q(r/2)},\quad
h=c b_r/w_r.
\]
由 (7) 可选绝对小常数 \(c\)，使 \(m(h)\le A/4\)。

令 \(n=d(A')\)，\(k=d(A)-n\)。在 \(2N\times N\times N\) 环面上施两张相同的正壁，在距壁 \(n+1,\ldots,n+k-1\) 的层施体场 \(h\)。用距两壁 \(n\) 的四张面分隔。先固定 \(r,n,k\) 取热力学极限，再送壁场到无穷。

分隔面磁化至多 \(CA\)。按边长 \(\theta r\) 的方片应用 (9)，用 (1) 选小 \(\theta\)，总交叉磁压至多 \(CN^2/r^2\)。反向由体源与壁磁化的配对下界并扣掉体源独立磁压，得到
\[
(k-1)hA\lesssim r^{-2}.
\]
由于 \(1/(r^2 h A)\asymp r w_r\)，逐二幂相加可得
\[
a^+_{\lceil C T_R\rceil}\lesssim\sqrt{q(R)},
\qquad T_R=\sum_{\substack{s\le R\\s\ \mathrm{dyadic}}}s w_s.
\tag{12}
\]

现在固定 \(0<\delta<1/4\)。称 \(r=2^m\) 为记录，若 \(2^{-\delta m}B_{2^m}\) 不低于此前全部值。由 (2)，
\[
B_r\lesssim\delta^{-1}J_r,\qquad
B_u\le(u/r)^\delta B_r\quad(u\le r,\ u\text{ 为二幂}).
\]
又由 (1)，\(u/J_u\lesssim r/J_r\)。故
\[
T_{2^{-\ell}r}
\lesssim \delta^{-2}2^{-\delta\ell}r.
\]
对固定 \(\delta\) 选足够大的 \(\ell\)，结合 (12) 得
\[
\boxed{a_r^+\le K_\delta\sqrt{q(r)}
       \quad\text{对每个该类记录 }r.}
\tag{13}
\]

**这里不需要任意半径的接线单臂估计。** 后续常数 \(K_\delta\) 可以很大，并且在选定 \(\delta\) 后才需要固定。

## 3.5 多壳磁化预算和删图 Harnack

这两个上游共同决定 `core/hit.md` 第 5 式能否保留同一张随机余图。

### 多壳磁化预算

见 [T/scale/shell.md，第 17–73 行](research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/scale/shell.md#L17)。

假定 \(a_r^+\le K\sqrt{q(r)}\)，钉正 \(W=Q_r(o)\)，记所得磁化 \(m_W\)。则
\[
\sum_{s=2^j r,\ j\ge4}
  \frac{\max_{\partial Q_s(o)}m_W^2}{q(s)}
\le C_K.
\tag{14}
\]

实际证明中取有限批壳源
\[
f=\sum_s\frac{t_s}{s^3\sqrt{q(s)}}\mathbf1_{Q_s\setminus Q_{s/2}},
\qquad 0\le t_s\le1.
\]
用 \(\partial Q_{3r}\) 分开 \(W\) 与壳源，由 (13) 和 \(\sum_s\sqrt{q(s)}\lesssim\sqrt{q(r)}\)，分隔面磁化受 \(C_K\sqrt{q(r)}\) 控制，故 (9) 给交叉磁压统一上界 \(C_K\)。

令 \(D_s\) 为壳平均磁化除以 \(\sqrt{q(s)}\)。同壳用行和，异壳用
\(\sqrt{q(s)/q(u)}\lesssim\sqrt{u/s}\)，得
\[
\sum_s t_s D_s\le C_K+C\sum_s t_s^2.
\]
先单壳、再取 \(t_s=c_KD_s\)，得到 \(\sum_sD_s^2\le C'_K\)。

最后通过坐标镜和面对角镜，把壳上的任意一个点反射到同一壳内的 \(c s^3\) 个互异点。各步磁化不减，得到最大值到壳平均的比较。这就证明 (14)。

所以对任意绝对小的 \(\epsilon>0\)，存在
\[
16r\le s\le C_{K,\epsilon}r,\qquad
\max_{\partial Q_s(o)}m_W\le \epsilon\sqrt{q(s)}.
\tag{15}
\]

### 任意外部删孔下的 Harnack 比较

见 [T/harnack/local.md，第 18–79 行](research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/harnack/local.md#L18) 和 [T/paper/local.tex，第 9–145 行](research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/paper/local.tex#L9)。

若普通原格子图 \(T\) 在 \(Q_{Lr}(o)\) 内完整，\(y\) 在外，记 \(Q=G_T\)，则
\[
\max_{z\in Q_r(o)}Q(y,z)
 \le C\min_{z\in Q_r(o)}Q(y,z).
\tag{16}
\]

关键核查如下。

首先，完整大盒内的二点满足
\[
Q(z,w)\ge c q(1\vee|z-w|_\infty),
\qquad z,w\in Q_{6r}(o).
\]
对于每一张外邻面，折叠换源与三种外配分比较给出完整源根触面的未归一质量至多 \(2G(z,\theta w)\)。六面相加损失至多 \(12q((L-6)r)\)。利用 (1) 选固定大 \(L\)，即可保留原二点的一半。这里六个对称耗尽的相容性由普通删簇恒等式处理。

其次，普通源根的两次访问估计给
\[
\left(\sum_i b_iQ(a,i)Q(i,c)\right)^2
\le 2Q(a,c)\sum_{i,j}b_i b_jQ(a,i)Q(i,j)Q(j,c).
\tag{17}
\]

设 \(f(z)=Q(y,z)\)，在 \(Q_{2r}\) 中最大化
\[
d(z)^2 f(z),\qquad d(z)=2r+1-|z-o|_\infty.
\]
用 \(M=f(z)\)、\(s=\max(1,\lfloor d(z)/4\rfloor)\)。则
\[
M\gtrsim(r/s)^2\max_{Q_r}f.
\]
在 \(\partial Q_s(z)\) 上用 (10) 的极大权 \(b\)，取源
\(\delta_y,\epsilon M\delta_z/q(s)\)。令
\(P_b=\sum b_i f(i)\)、\(E_b=bQb\)。小 \(\epsilon\) 给
\[
P_b\gtrsim M^2/q(s),\qquad E_b\le4P_b.
\]
把**同一组权**放入 (17)，对 \(u\) 属于 \(5r\) 到 \(6r\) 的整层，得到
\[
f(u)\gtrsim M q(r)/q(s)\gtrsim\max_{Q_r} f.
\]
再在该整层使用一次 (17)，并用行和上界，便得 (16)。

这里没有假定删孔后的图具有全格平移不变性，也没有对已经加了远键的图误用 Harnack。后一点对下面的接线比较很重要。

## 3.6 最薄弱环节之一：带外壳避让的整盒命中

来源为 [T/core/hit.md，第 11–82 行](research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/core/hit.md#L11)。

Lacia 逐项检查后认为该关键估计成立。

取对称自由图中的折叠无源电流，\(A\) 为附着到镜面的正侧顶点集。令 \(o'=\theta o\)、\(d=\operatorname{dist}(o,\Pi)\)，\(W=Q_r(o)\)，\(W'=Q_r(o')\)，并假定 (13)。

**第一步，单盒接线。**

在普通余图 \(T\) 中把 \(W\) 接成一个自由点 \(a\)。取 (15) 的好壳 \(F\)，完整缓冲足够大时，\(F\) 内二点下界为 \(cq(s)\)。DSS 或 GHS 给
\[
Q(i,y)\le G_T(i,y)+m_W^T(i)m_W^T(y).
\]
在接线图使用 (11)，吸收 \(2\epsilon^2/c\) 项，得到
\[
m_W^T(y)\le
\frac{C_K}{\sqrt{q(r)}}\max_{i\in F}G_T(i,y).
\tag{18}
\]

**第二步，两盒分别接线。**

写 \(g=Q(a,b)\)，\(m_1,m_2\) 为单独钉正两盒的磁化。按两盒公共符号条件化，利用 DSS 的两场比较可得
\[
Q(a,i)\le m_1(i)+g m_2(i),\qquad
Q(b,i)\le m_2(i)+g m_1(i).
\]
令 \(a_0=\max_Fm_1\)、\(b_0=\max_Fm_2\)。用 (18) 于第二盒，扩大缓冲常数后可使两者均小于 \(\epsilon\sqrt{q(s)}\)。于是
\[
g\le2(a_0+b_0)(b_0+ga_0)/(cq(s)).
\]
吸收 \(g\) 项，再对普通余图 \(G_T\) 使用 (16) 两次，得到
\[
\boxed{g\le C_K G_T(o,\theta o)/q(r).}
\tag{19}
\]

若两个缓冲之间根本不连通，两边均为零，仍成立。

**第三步，接线控制命中概率。**

在 \(W,W'\) 中分别沿生成树镜像增键。对于附面记录避开 \(W\) 的事件，已揭内部权与出边零约束均不涉及这些键，剩余配分比由 GKS 非增。因此命中率随增键不减。

树强度趋于无穷时，给定奇偶的空边概率至多 \(1/\cosh J\)。故整盒命中等同于中心命中，后者由折叠换源等于接线二点 \(g\)。

即使缓冲有洞，也可先接线剩余顶点、再恢复缺失站点和键，得到粗上界 \(C_Kq(d)/q(r)\)。普通双真空簇碰盒的相应上界是 \(m_W(w)^2\)。

**第四步，保留原外壳事件。**

对固定外部标点集 \(P_0\)，在 \(A\cap P_0=\varnothing\) 的记录中揭出碰 \(P_0\) 的全部折叠分量 \(U\)。余图为
\[
T=\Gamma\setminus(U\cup\theta U).
\]

若 \(U\) 避开完整缓冲，就在这一张 \(T\) 上用 (19)。平均时丢掉缓冲完好的限制，所得 \(G_T(o,\theta o)\) 的权重积分恰等于
\(\Pr(o\in A,A\cap P_0=\varnothing)\)。

若缓冲受损，P 第 857–871 行的外配分比较
\[
v_U\le h_U\le\sqrt{v_Uw_U}
\]
蕴含 \(h_U\le w_U\)。所以坏记录质量由普通双真空从标点碰缓冲盒的概率上盖。把缓冲盒覆盖为 \(O_K(1)\) 个半径 \(r\) 的盒，逐个使用 (18) 的全格版。再乘后续附面命中的粗上盖，得到
\[
\begin{aligned}
&\Pr(A\cap W\ne\varnothing,\ A\cap P_0=\varnothing)\\
&\quad\le \frac{C_K}{q(r)}
   \Pr(o\in A,\ A\cap P_0=\varnothing)\\
&\qquad+C_K\frac{q(d)}{q(r)}
          \sum_{w\in P_0}\frac{q(|w-o|_\infty)^2}{q(r)} .
\end{aligned}\tag{20}
\]

这就是 `core/hit.md` 式 (6)。关键在于坏记录已经支付了一次普通双真空碰盒费用，后续附面命中仍可逐记录使用粗上盖。没有把两个相关事件直接相乘。

## 3.7 接入 v3 的截断前缀尾界

P 第 876–888 行原来在否定式 (2) 的假设下处理耗尽。Owner 转来的短接是正确的。

反设 (3) 失败。由 \(q(s)\lesssim1/s\)，
\[
B_R\lesssim R.
\]
于是沿 \(w_R\to\infty\) 的一列，有
\[
(Rq(R))^2\asymp J_R/R\lesssim 1/w_R\to0.
\]
固定有限 \(P_0\)。双真空并簇从 \(P_0\) 离开半径 \(R\) 的盒，必须穿过下一层。其概率至多
\[
C_{P_0}R^2q(\lfloor R/2\rfloor)^2=o(1)
\]
沿上述半径列成立。事件随盒扩大递减，故足以给出完整的耗尽紧性，包括任意固定有限组标点及其余图二点乘积。

因此 P 第 890–1052 行的移动远端和截断前缀证明可以保留。该段后续使用的只有 (1)、上述耗尽、反射正性、两访界和配分比较。

具体令
\[
D=d_0^{16},\quad r_j=sD^{-j},\quad
P_k(o,A)=\sum_{j=1}^k\min(1,L_{o,r_j}(A)),
\]
其中 \(L\) 取 P 第 923–934 行的平移帐篷计数。\(d_0\) 可以取充分大的二幂。P 第 970–1049 行给出单站估计
\[
\Pr(o\in A,\ P_k(o,A)<\alpha k)
 \le C q(s)e^{-ck},
\qquad 4o_i\ge s.
\tag{21}
\]

其证明中需要避免对很小的存活概率作无控制除法。保留一半壳、每层有一半概率不标记，便有 \(p_j\ge2^{-j}p_0\)。第 1016–1021 行的误差
\[
2^j(D^{-(n+j+1)/2}+D^{-n-1})
+\sum_{a=1}^j(2/D)^{j+1-a}
\]
对 \(j<n\) 一致可小。短腿损失则用同一余图的逐步删簇，第 1024–1036 行，不需要两条腿独立。

接着在 (20) 取前 \(m=\lfloor k/2\rfloor\) 层的随机标点。每层以一半概率不标，另一半按 Poisson 标记。给定 \(A\) 时，一层的避让概率为
\[
f(L)=\frac{1+e^{-L}}2,\qquad
e^{-\min(1,L)}\le f(L)
\le e^{-c_0\min(1,L)}.
\]
首项由 (21) 得 \(C_K q(s)e^{-c_1 m}/q(r)\)。第二项中标点和的期望至多
\[
C\sum_{j\le m}q(r_j)/q(r)
 \lesssim r/r_m\le D^{m-k}
\]
，只需 \(r_k\ge L_Kr\)。在目标事件上避让因子至少 \(e^{-\alpha k}\)。减小绝对 \(\alpha\) 即得
\[
\boxed{
\Pr(A\cap Q_r(o)\ne\varnothing,\ P_k(o,A)<\alpha k)
 \le C_K\frac{q(s)}{q(r)}e^{-ck}.}
\tag{22}
\]

**这里的 \(c,\alpha,D\) 可以同 \(K\) 无关。** \(K\) 只进入前面的乘性常数及最小缓冲比 \(L_K\)。这是反证中能够让 \(\delta\) 后选的原因。

---

# 四、整盒命中接入 v3 帐篷校正

这是本次报告中主要的新拼接。它同时避开了原稿最内半径必须有界的要求和 T 后半段的连续逆谱极限。

## 4.1 选择长区间

继续反设 \(B_R/J_R\) 无界。

对每个固定小 \(\delta>0\)，前述记录之后必有任意长的无记录区间。否则每个半径与前一个记录相差至多有界个二幂，由固定倍径比较立刻推出 \(B_R/J_R\) 一致有界。

取无记录区间 \((m_0,m_0+M]\)，\(r=2^{m_0}\)。在区间连同左端中最小化
\[
2^{-2\delta(j-m_0)}J_{2^j}.
\]
由于右端值至多 \(C2^{-\delta M}B_r\)，而每个固定长度初段有依赖该长度与 \(\delta\) 的正下界，最小点 \(R=2^j\) 可使 \(R/r\) 任意大。并且
\[
\frac{J_R}{J_u}\le(R/u)^{2\delta},\qquad
\frac{\chi_R}{\chi_u}\le(R/u)^{3/2+\delta}
\tag{23}
\]
对区间内所有二幂 \(r\le u\le R\) 成立。

这与 [T/paper/record.tex，第 3–35 行](research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/paper/record.tex#L3) 一致。使用 \(J_u=\chi_u^2/u^3\) 可令第二式没有额外换算常数。

取 P 第 1284–1345 行的远帐篷刚性所需的大整数 \(m\)，可取充分大的二幂。设
\[
s=R/m^4,\qquad r_j=sD^{-j},\qquad
W=D^{3/2+\delta},\quad L=D^\delta.
\]
那么
\[
\chi(sm^4)\le m^{6+4\delta}\chi(s)\le 4m^7\chi(s),
\tag{24}
\]
而
\[
\chi(s)\le C_0 W^j\chi(r_j),
\quad C_0=(2m^4)^2.
\tag{25}
\]

令 \(N\) 是满足 \(r_N\ge L_\delta r\) 的最大整数，其中 \(L_\delta\) 足以应用 (22)。

与 P 第 1086 行原链的区别是，最内半径 \(t=r_N\) 现在可能很大。但 P 第 1115–1229 行的校正估计只使用 (25)，没有用 \(t< D\)。

## 4.2 原帐篷校正的前半段

沿用 P 第 1058–1230 行记号。令
\[
Y(s)=s^3/\chi_s,\quad
C_t(u)=\|u\|_2^2+t^2\|\nabla u\|_2^2,
\]
\[
\mathcal E(v)=
\sup_{u\ {\rm finite}}\{2\langle u,v\rangle-\langle u,Gu\rangle\}.
\]
已有
\[
\mathcal E(u)\lesssim C_t(u)/\chi_t,\qquad
\mathcal E(T_s)\asymp Y(s).
\tag{26}
\]

对远离镜面的平移帐篷 \(v=\tau_aT_s,\ 2a_i\ge3s\)，取 \(1\le n\le N\)，按 P 第 1155–1205 行构造 \(b_j,h_j\) 和
\[
F=\frac1{\alpha n}\sum_{j=1}^N v h_j,\qquad 0\le F\le v.
\]

记
\[
\mathcal D=
\frac{1}{(\alpha n)^2\chi_s}
   \sum_{j=1}^N W^jC_{r_j}(v h_j).
\]
由 P 的跨层能量估计、截断梯度估计及 (21)，
\[
\mathcal E(F)\lesssim\mathcal D,\qquad
\mathbb E\mathcal D
 \lesssim\frac{Y(s)}{n^2}
       \left(2n+\frac4{1-\xi}\right),
\tag{27}
\]
只需 \(L^2\rho\le\xi<1,\ L^{2n}\le2\)，其中 \(\rho<1\) 是单站尾率。

原证明到这里完全可以复用。

## 4.3 新的末层处理

原 P 第 1231–1237 行直接用坏站数估计剩余势的能量。若最内半径增长，这一步会留下无法控制的 \(\chi(t)^2/t^3\)。

改为在 \(a+Q_s\) 取确定性的极大 \(r\)-分离中心集 \(\mathcal O\)，其基数至多 \(C(s/r)^3\)，半径 \(r\) 的盒覆盖全部目标站。

记坏中心集
\[
\mathcal B=
\{o\in\mathcal O:
 A\cap Q_r(o)\ne\varnothing,\ 
 P_N(o,A)<\alpha N\}.
\]

若 \(x\in A\cap\operatorname{supp}v\) 且 \(F(x)<v(x)\)，则任一覆盖它的中心 \(o\) 都满足坏中心条件。理由是 P 第 1188–1198 行的加宽帐篷比较实际上允许 \(|o-x|_\infty\le r_j\)。由于 \(r\le r_N\)，在每层都有
\[
\min(1,L_{o,r_j}(A))
 \le B_{r_j,A\cap\Lambda}(x).
\]
而 \(F(x)<v(x)\) 时，原证明的归纳保证右边恰等于实际保留的 \(b_j(x)\)。所以
\[
P_N(o,A)\le\sum_jb_j(x)<\alpha n\le\alpha N.
\]

由 (22)，
\[
\mathbb E|\mathcal B|
 \le C_\delta(s/r)^3\frac{q(s)}{q(r)}e^{-cN}.
\tag{28}
\]

取截断函数
\[
b(x)=\max_{o\in\mathcal B}
       \min\big(1,(2-|x-o|_\infty/r)_+\big).
\]
它在每个坏盒上等于一，支撑于相应二倍盒之并，且每条边的差不超过 \(1/r\)。

定义
\[
g=(v-F)b,\qquad u=v-F-g.
\]
于是 \(u\) 支撑在 \(H\setminus A\)，且
\[
C_r(g)\lesssim r^3|\mathcal B|+r^2\|\nabla F\|_2^2.
\tag{29}
\]

**不能在这里丢掉 \(\nabla F\) 项。** 这是接合两篇稿时需要补写的估计。

令 \(\lambda_j=W^jr_j^2\)。由于
\[
\lambda_j/\lambda_{j-1}=L/d_0^8\le1/4,
\]
加权 Cauchy–Schwarz 给
\[
\|\nabla F\|_2^2
\le
\frac{C}{(\alpha n)^2 W^N r_N^2}
       \sum_j W^j r_j^2\|\nabla(vh_j)\|_2^2.
\]
又由 (1)、(25)
\[
\frac{r^2}{\chi_r W^Nr_N^2}
 \lesssim\frac1{W^N\chi_{r_N}}
 \lesssim\frac1{\chi_s}.
\]
因此
\[
\frac{r^2}{\chi_r}\|\nabla F\|_2^2\lesssim\mathcal D.
\tag{30}
\]

由 (26)–(30) 得
\[
\mathbb E\mathcal E(g)
\lesssim \mathbb E\mathcal D+
 C_\delta Y(r)(s/r)^3
          \frac{q(s)}{q(r)}e^{-cN}.
\]
第二项除以 \(Y(s)\) 后，正好是
\[
C_\delta(s/r)^3\frac{q(s)^2}{q(r)^2}e^{-cN}
\asymp C_\delta\frac{J_s}{J_r}e^{-cN}.
\]
由 (23)，\(J_s/J_r\le C_m(s/r)^{2\delta}\)，而 \(s/r<L_\delta D^{N+1}\)，故
\[
\boxed{
\frac{\mathbb E\mathcal E(v-u)}{Y(s)}
 \le \frac{C}{n}
       +C'_\delta(D^{2\delta}e^{-c})^N.}
\tag{31}
\]

这一步消掉了最内半径的绝对大小。

## 4.4 常数顺序及矛盾

选择顺序现在非常明确。

1. 先按 P 第 1284–1345 行固定远帐篷刚性常数 \(m,\eta_*\)。
2. 再固定单站尾和整盒尾的 \(D,\alpha,c,\rho\)。
3. 固定 \(n\) 足够大，使 (31) 首项小于 \(\eta_*/2\)。
4. 此时才取 \(\delta>0\) 充分小，使
   \[
   D^{2\delta}e^{-c}<1,\quad
   D^{2\delta}\rho<1,\quad D^{2\delta n}\le2.
   \]
5. 固定相应的 \(K_\delta,L_\delta,C'_\delta\)。利用无记录长区间选 \(R/r\) 足够大，使 \(N\) 足够大，末项也小于 \(\eta_*/2\)。

得到一个正偶整数 \(s\)，满足 (24)，并对每个规定镜面与中心都有
\[
\mathbb E\mathcal E(v-u)\le\eta_*Y(s).
\]
这与 P 第 1331–1345 行的不可廉价校正引理矛盾。

该矛盾的最后一步只用 P 已有的三个事实：

- 第 1244–1278 行，反射正性使 \(-\mathcal E(v,\theta w)\) 在正半空间半正定，廉价校正迫使反射交叉项小。
- 第 1291–1311 行，帐篷有精确细分公式，若全部远交叉项都小，较大尺度能量近似一个固定系数乘体积。
- 第 1313–1328 行，在 \(m^4s\) 与 \(bm^4s\) 两个尺度应用此式，前面的体积增长与 \(Y(bh)\lesssim b^2Y(h)\) 冲突。

**因此 (3) 成立，进而得到 (4)。**

此证明复用了 `higher/bootstrap.md` 的记录起点和整盒命中思想，末端直接接 P。原 T 候选的容量及 Stieltjes 逆谱极限仍可作独立对照。见 [D/paper/capacity.tex，第 21–56 行](research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-critical-magnetic-path/paper/capacity.tex#L21)、[D/paper/energy.tex，第 54–113 行](research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-critical-magnetic-path/paper/energy.tex#L54)。本报告的主结论不依赖该连续逆谱步骤。

---

# 五、任意四个非零非负测试的严格四阶负号

这里可以直接使用 F 的固定四端方法。T 亦有一份更早的独立表述，见 [T/paper/pointwise.tex，第 17–76 行](research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/paper/pointwise.tex#L17)。

写
\[
J(x_1,x_2,x_3,x_4)=-\tfrac12\kappa_4(\sigma_{x_1},\ldots,\sigma_{x_4}),
\quad a_i(z)=G(x_i,z),
\]
\[
H_{ij}(z,w)=a_i(z)a_j(w)+a_i(w)a_j(z).
\]
本节的四点 \(J\) 与前面带半径下标的 \(J_r\) 分开。

P 第 384–405、417–450、457–476 行分别给出两访界、添加真空电流的代价和至少两个合格伙伴。对三个配对的不交并作一次 Cauchy–Schwarz，保持四端标签固定，得到
\[
\left(\sum_z b_z\prod_i a_i(z)\right)^2
\le
\frac32J\sum_{ij|kl}\sum_{z,w}b_zb_w
 G(z,w)^2H_{ij}(z,w)H_{kl}(z,w).
\tag{32}
\]

这一步不需要三种配对的总质量相同。具体地，两合格伙伴给左边开方前的因子 \(2\)，三种配对的命中总质量至多 \(6J\)，平方后就是 \(6/4=3/2\)。

另一条核对来自 Huang 的公开源码 [transport_sites_inf](https://github.com/tzu-chen/ising-fourth-cumulant/blob/96841832012377d913a7efc64ff3b40469050c57/lean/HigherVoa/Ising/SpinSums.lean#L136-L146)、[diagram 和 visitBound](https://github.com/tzu-chen/ising-fourth-cumulant/blob/96841832012377d913a7efc64ff3b40469050c57/lean/HigherVoa/Ising/TwoSites.lean) 及[重复端点恒等式](https://github.com/tzu-chen/ising-fourth-cumulant/blob/96841832012377d913a7efc64ff3b40469050c57/lean/HigherVoa/Ising/FreeState.lean)。在其式 (13) 对应的声明中取 \(b(u,v)=b_u\mathbf1_{u=v}\)，可得同量级的两配对版本。其原论文选定半径的结论没有被当成全尺度输入。

若四端直径 \(\le KR\)，取远盒
\[
U=x_1+\lceil(K+3)R\rceil e_1+Q_{\lfloor R/4\rfloor},
\qquad b=\mathbf1_U.
\]
在 \(U\) 上有 \(a_i\asymp_Kq(R)\)。由 (32)
\[
J\gtrsim_K \frac{R^3q(R)^4}{B_R}
          \gtrsim_K q(R)^2.
\tag{33}
\]
最后一步才用全尺度平方泡界。

对每个固定的非零非负 Schwartz 函数 \(f_i\)，各取一个正下界小立方体，格距 \(a\) 下每个含至少 \(c_i a^{-3}\) 个站。取 \(R=\lfloor1/a\rfloor\)，所有小立方体的标记直径至多 \(KR\)。格点四阶亏损逐项非负，因此可只保留这些小立方体，得到
\[
-\kappa_4(M_a(f_1),\ldots,M_a(f_4))
 \gtrsim_f a^{12}R^{12}q(R)^2
 \gtrsim_f q(R)^2.
\tag{34}
\]
而每个 \(Z_a(f_i)^2\asymp_{f_i}q(R)\)，故
\[
\boxed{
\liminf_{a\downarrow0}
\frac{-\kappa_4(M_a(f_1),\ldots,M_a(f_4))}
     {\prod_i Z_a(f_i)}>0.}
\tag{35}
\]

这正是原先 `StatisticalMechanics/Challenge.lean` 的 `fourth_cumulant_gap` 所需范围，允许重复、相交、两两分离以及非紧支。

**全形状的进一步检查。** F 第 75–87 行的放盒方式也成立。最近一对为 \(1,2\)，记 \(a=|x_1-x_3|\le b=|x_1-x_4|\)，取半宽 \(a/4\)、距 \(x_1\) 为 \(4a\) 且朝向远离 \(x_4\) 的盒。前三条腿可比于 \(q(a)\)，第四条腿可比于 \(q(b)\)，因此 (32) 给 \(J\gtrsim q(a)q(b)\)。反向由换源及 \(|x_2-x_4|\ge b/2\) 得
\[
J\le\min_{ij|kl}G_{ij}G_{kl}\lesssim q(a)q(b).
\]
重复点由 \(\sigma^2=1\) 处理。由此 J 第 22 行首个四点比较也能短接，其余热通道结论不参与本任务。

---

# 六、一般归一化和给定弱极限的原列控制

这一部分完全独立于全尺度平方泡证明。

令 \(a_j\to0\)，不要求单调，\(R_j=\lfloor1/a_j\rfloor\)。任给固定非零非负 Schwartz 探针 \(p\)，由 (1) 和分块估计
\[
Z_{a_j}(p)^2\asymp_p q(R_j).
\tag{36}
\]
下界取 \(p\) 有正下界的小立方体中的全部站对。上界按单位物理立方体求 \(L^2\) 范数再相加，Schwartz 衰减使之可和。

同一论证给
\[
\|M_a(|f|)\|_2\le C_p Z_a(p)\,
 \sup_x\langle x\rangle^4|f(x)|.
\]
配对上界再给
\[
\mathbb E|M_a(f)|^{2k}
 \le(2k-1)!!\,\|M_a(|f|)\|_2^{2k}.
\tag{37}
\]

参考 P 第 1483–1537、2181–2204 行和 [R/variance-field.md，第 109–187 行](Topic/ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/variance-field.md#L109)。

现在假定 \(X_j=z(a_j)M_{a_j}\Rightarrow\mu\ne\delta_0\)，设
\[
r_j=z(a_j)Z_{a_j}(p).
\]
因为
\[
\mathbb E X_j(p)^4\le3r_j^4,
\]
Paley–Zygmund 给
\(\Pr(|X_j(p)|>r_j/\sqrt2)\ge1/12\)。弱收敛的实边缘紧，故 \(r_j\) 有界。

由 (37) 及 Hölder，任意固定个数、任意实 Schwartz 测试的乘积在 \(L^2\) 中一致有界。连续评价、截断和一致可积性给出
\[
\mathbb E\prod_i X_j(f_i)\longrightarrow
\int\prod_i\omega(f_i)\,d\mu.
\tag{38}
\]
特别是
\[
r_j^2\to V_\mu(p)
=\int\omega(p)^2\,d\mu>0.
\tag{39}
\]
若此值为零，(37) 迫使每个测试的极限二阶矩为零，再用可数稠密测试集和样本连续性得 \(\mu=\delta_0\)，矛盾。

因此对每个固定 \(p\) 都有**原列**结论
\[
\frac{M_{a_j}}{Z_{a_j}(p)}
\Rightarrow (D_{1/\sqrt{V_\mu(p)}})_*\mu,\qquad
z(a_j)^2q(R_j)\asymp1.
\tag{40}
\]

强对偶上的变动标量收敛可直接用 P 第 2196–2204 行的有界连续函数上下包络证明。无需假定整个强对偶可度量。

将 (34) 乘 \(z(a_j)^4\)，再用 (38)–(40)，立即得到
\[
\boxed{
\kappa_{\mu}(f_1,f_2,f_3,f_4)<0
\quad\text{对任意四个非零非负实 Schwartz 测试。}}
\tag{41}
\]
常数可以依赖四个测试，同一 \(\mu\) 不依赖它们。

存在版可任取固定 \(p\)，在 \(Z_a(p)>0\) 时定义 \(z(a)=1/Z_a(p)\)，其他格距正值补全。由 (37) 和 P 第 1520–1537 行的 Hermite 紧性构造，存在非零弱收敛子列。反过来，一个一般归一化的非零见证借 (39)–(40) 就可恢复以前的同一列 \(\forall p\) 量词。

不需要正则变化、纯幂渐近或 \(z\) 对格距连续。去掉非零弱极限条件则有反例 \(z(a)=a\)，此时场趋于零。

# 七、每个极限的欧氏条件

## 7.1 全联合矩分布及增长

由 (37) 和 (40)，考虑联合矩测度
\[
M_{n,j}=(a_j^3z(a_j))^n
 \sum_{x_1,\ldots,x_n}
 \left\langle\prod_i\sigma_{x_i}\right\rangle
 \delta_{(a_jx_1,\ldots,a_jx_n)}.
\]

偶阶为正测度，奇阶为零。取权 \(\prod_i\langle y_i\rangle^{-4}\)，重复配对估计给
\[
\int\prod_i\langle y_i\rangle^{-4}\,dM_{n,j}
 \le D^n\sqrt{n!}.
\]
因而对全部联合 Schwartz 测试，
\[
|M_{n,j}(F)|\le
 D^n\sqrt{n!}\|F\|_{4n}
 \le e^D(n!)^{3/2}\|F\|_{4n}.
\tag{42}
\]

由 (38)、实张量的复线性张成稠密及 (42)，在原列得到同一个全联合矩分布 \(M_n\)。令 \(S_n=M_n|_{\mathrm{ZeroTest}}\)，零阶归一化显然成立，故 (42) 给 `OriginalGrowth`。

参考 P 第 1547–1586 行、[R/regularity-transfer.md，第 153–290 行](Topic/ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/regularity-transfer.md#L153)。

## 7.2 反射正性和严格正配对

P 第 151–162、1588–1614 行使用格点坐标面、面对角面上的条件平方。这个证明对任意正实格距成立。连续平移由格移逼近和 (42) 获得。

对 `E2.InteriorPositiveTime`，其支撑条件保证测试在严格正时间有序区域之外平坦，反射张量在全部碰撞对角上平坦。直接取有限次联合格点多项式的反射平方再传极限即可。旧稿允许支撑触边的更大测试类，故这里足够。

严格正配对有一个比记录半径证明更直接的办法。任取非负非零
\[
h\in C_c^\infty(\{t>0\}).
\]
在 \(h,\theta h\) 各自的正小立方体上，全部跨镜距离至多 \(KR_j\)。由 (1) 得
\[
\mathbb E X_j(\theta h)X_j(h)
 \gtrsim_h z(a_j)^2q(R_j)\gtrsim_h1.
\]
于是
\[
S_2(\theta h\otimes h)>0.
\tag{43}
\]
这里不需要四点估计，也不需要 P 第 1437 行的平衡半径条件。

## 7.3 对任意联合 Schwartz 块的 E4

这一项可以直接加强到方向一致的定量估计。

记 \(A,B\) 为两个自旋标签列表，标签可重复。有限图换源给
\[
0\le
\langle\sigma_A\sigma_B\rangle-
 \langle\sigma_A\rangle\langle\sigma_B\rangle
\le
\sum_{\substack{i\in A\\j\in B}}
G(x_i,x_j)
\left\langle\sigma_{A\setminus i}\sigma_{B\setminus j}\right\rangle .
\tag{44}
\]
事实上在源为 \(A\triangle B,\varnothing\) 的双电流中，乘积项对应每个分量含偶数个 \(B\) 标签。剩下的记录必有一个同时含奇数个 \(A\)、\(B\) 标签的分量。在该分量选一对跨块标签换源，再作并集上界即得。总阶奇数时两侧为零。

对 (44) 的剩余矩使用 Wick 上界，得到至少含一条跨块边的配对和。

记 \(K_j(x,y)=z(a_j)^2G(x-y)\)。由 (1)、(40)，
\[
\sup_{j,x,v}
a_j^3\sum_y
\langle a_jy-v\rangle^{-4}
 (1+|a_jx-a_jy|)K_j(x,y)<\infty
\]
对原列尾部成立。距离不超过一的部分用
\(a_j^3z(a_j)^2\chi_{R_j}\lesssim1\)，其余部分用
\(K_j(x,y)\lesssim |a_jx-a_jy|^{-1}\)。

因此对任意两个中心 \(u,v\)，
\[
a_j^6\sum_{x,y}
\frac{K_j(x,y)}
 {\langle a_jx-u\rangle^5\langle a_jy-v\rangle^5}
 \lesssim (1+|u-v|)^{-1}.
\]
这是因为 \(1+|u-v|\) 可由两个局部位置权及跨边距离权的乘积控制。

任取联合测试 \(F\in\mathcal S_{n}\)、\(H\in\mathcal S_m\)，以
\[
|F(x)|\le C_F\prod_i\langle x_i\rangle^{-5}
\]
及 \(H\) 的同类界控制系数。每个配对的跨块边获得上面的衰减，其余边一致有界。传到原列极限即得
\[
\boxed{
|M_{n+m}(F\otimes\tau_vH)-M_n(F)M_m(H)|
 \le \frac{C_{F,H}}{1+|v|}.}
\tag{45}
\]

它适用于全部联合 Schwartz 块，包括复测试及无紧支撑情形。零阶情况由平移不变性直接成立。再限制到题面指定的合法平坦乘积，得到准确的 `E4.Schwartz`。

旧仓另有一致的 \(L^2\) 延拓证明，见 [R/review-clustering.md，第 167–186 行](Topic/ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-clustering.md#L167)。因此即使只保留 P 原来的紧支聚类，也能用全联合矩的 Cauchy–Schwarz 实现该升级。

## 7.4 完整欧氏旋转不变性

这里要特别检查 P 哪些地方真正依赖记录半径。

P 第 1617–1652 行使用记录半径的过去与未来比较，以排除接触质量并获得离对角二点包络。现在由更直接的 (1)，对所有格距有
\[
\frac{\chi_{\lceil\rho R\rceil}}{\chi_R}
 \lesssim \rho+R^{-1},\qquad
\frac{q(r)}{q(R)}
 \lesssim
\begin{cases}
(R/r)^2,&r\le R,\\
R/r,&r\ge R.
\end{cases}
\tag{46}
\]
因此二点在近碰撞带的归一质量为 \(O(\rho+a)\)，离对角包络可以取
\[
C(|x|^{-2}+|x|^{-1}).
\]
由 Wick 正测度支配得到全部阶的相应包络和零碰撞质量。它足以替代 P 的 \(r^{-3}+r^{-1}\) 包络。

剩余旋转证明使用的是极限场本身的性质，依赖如下。

1. **多项式谱锥。** P 第 1729–1851 行。对紧支多项式的立方群轨道取矩阵关联，保留反射标签。乘 Yukawa 核，两个正交面对角方向提供共同复楔形域。在固定横频 \(p_j\ne0\) 时，该域含完整圆盘 \(|q|<|p_j|\)。两个半盘给同一延拓，故 Cauchy 跳跃消失。正测度迫使
   \[
   E\ge\max(|p_1|,|p_2|).
   \]
   解除正则化时用正壳卷积的支撑，不能假定 Yukawa 核本身是一族近似恒等算子。
2. **分离核解析性。** P 第 1876–1924 行。严格切口给块平移的统一解析圆盘。对坐标投影有重合的构型，面对角切口提供能拆开重合的方向，再用三圆传播回到原构型。此步骤没有假设连续旋转。
3. **角向刚性。** P 第 1948–1979、1982–2026、2043–2144 行。严格有序时，虚角 \(ib\) 使前向管域余量缩小为 \(e^{-|b|}\) 倍。等距点插入链的 Wick 行和至多 \(C_t\log(e+N)\)，给双指数谱截断尾。用低一偶数阶的 Gram 恒等式控制两端点簇，再插入中间两点，得到
   \[
   |F(\alpha+ib)|\lesssim_x(1+|b|)e^{3|b|}.
   \]
   四分之一转使整角函数具有周期 \(\pi/2\)。非恒定模式的最小指数型是四，故该角函数恒定。
4. 先在互异构型得到全部阶旋转不变，再以零碰撞质量撤除对角截断。加上格点已有的反射即得全 \(O(3)\) 与平移不变性。

[R/rotation-audit.md，第 19–27、74–322 行及后续各节](Topic/ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/rotation-audit.md#L19) 给出了独立的旧稿核对。该文件第 3 行明确记录另一项旧 ADC 高阶上界已撤回，本证明只取实际 Wick 配对支配，没有使用被撤回的式子。

L 第 40–44 行的[旋转证明说明](Lean/three-dimensional-ising--lean/research/nonzero-qft/output/README.md#L40)也把谱锥、解析性和高阶插入分开列出。

因此，**A₂ 所需全阶欧氏不变性可以从现有证明转用，甚至不依赖 (3)**。原来记录半径承担的输入均已由 (46) 替代。

### 关于另一侧严格滑动幂

T 的 [rigidity/upper.md，第 21–86 行](research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/rigidity/upper.md#L21) 还主张 \(q(R)/q(r)\lesssim(r/R)^{1+\epsilon}\)。Lacia 得到一条较短的交叉证明。

若该严格幂失败，利用 (1) 可取任意长的二幂区间，使 \(tq(t)\) 在区间内上下可比。取区间中心作尺度，得到实际切线，其二点核由前述二点旋转证明为径向 \(k(r)\asymp1/r\)。

反射正性还给 \(rk(r)\) 非增。取越来越大的横向归一平滑窗，其重叠函数 \(h_L\) 满足 \(0\le h_L\le1,\ h_L\to1\)。相应时间关联
\[
H_L(t)=\int_{\mathbb R^2}h_L(u)
 k(\sqrt{t^2+|u|^2})\,du
\]
是凸函数。对 \(0<t<s\)，径向二点沿时间非增，故可用正差积分并取极限，
\[
\lim_{L\to\infty}(H_L(t)-H_L(s))
  =2\pi\int_t^s r k(r)\,dr.
\]
凸性即给所述单调性。

因此再放大得到 Coulomb 二点 \(A/|x|\)，\(A>0\)。可通过对原格尺度的对角选择实现，且 (35) 的归一四阶差额保持。

但是 Coulomb 二点使 \(\Phi(\Delta f)\) 对正时间紧支 \(f\) 的反射范数为零。反射 Cauchy–Schwarz 给四点亏损在一腿能由镜面隔开的开集上关于这一腿调和。由上述离对角解析性，在全部互异构型上调和。固定其余三点，换源上盖
\[
0\le-\kappa_4\le2\min_{ij|kl}K_{ij}K_{kl}
\]
使其在三个可能奇点附近有界，且在无穷远趋零。可去奇点和 Liouville 强迫它恒为零，矛盾。

这一交叉证明只需要二点旋转和分离解析性，没有预用高阶旋转。若采用它，令
\[
1<p_1\le p_2<3/2,\qquad
K_2(x,y)\lesssim |x-y|^{-p_1}+|x-y|^{-p_2}.
\]
P 第 2006–2016 行的点插入链行和便独立于链长。对称插入算子 \(T_t\) 满足
\[
\|T_t^Nv\|^2\le C_v(1+N)^{2k}B_t^N,
\qquad B_t=C(1+t^{-p_2}).
\]
对幂范数作对数凸插值并令 \(N\to\infty\)，得
\(\|T_tv\|\le\sqrt{B_t}\|v\|\)。于是可使用有界插入直接作高阶角向归纳。该支路能缩短证明，四条主命题并不依赖它。

---

# 八、同一 Schwinger 族的 OS II 重建

题面对应原 [QuantumFieldTheory/Definition.lean，第 139–155、180–188 行](Lean/constructive-qft-comparator/QFTModel/Ising3D/QuantumFieldTheory/Definition.lean#L139)。

前面给出了同一 \(\mu\) 的全矩分布 \(M\)、它在平坦测试上的限制 \(S\)，以及完整 E0–E4 和 (42)。因此可以应用 [Osterwalder–Schrader II，第四节](https://link.springer.com/article/10.1007/BF01608978) 的 \(E'\to R'\) 重建。

精确接口另见：

- [O/Definitions.lean，第 300–332 行](LeanRef/osterwalder-schrader-reconstruction--lean--xiyin137/os-reconstruction/verification/comparator/Definitions.lean#L300)，反射正性和 Schwartz 聚类的量词。
- [第 353–413 行](LeanRef/osterwalder-schrader-reconstruction--lean--xiyin137/os-reconstruction/verification/comparator/Definitions.lean#L353)，Wick 配对和坐标增长半范数。
- [第 483–489 行](LeanRef/osterwalder-schrader-reconstruction--lean--xiyin137/os-reconstruction/verification/comparator/Definitions.lean#L483)，增长及任意 Wick 伙伴的唯一性。
- [O/Solution.lean，第 29–52 行](LeanRef/osterwalder-schrader-reconstruction--lean--xiyin137/os-reconstruction/verification/comparator/Solution.lean#L29)，上游定理 `e_to_r_osii`。

本地对应声明为 [QFTInfra/WickRotationReconstruction/Challenge.lean，第 21–30 行](Lean/constructive-qft-comparator/QFTInfra/WickRotationReconstruction/Challenge.lean#L21)。

上游的坐标展平和本地按插入标签、时空坐标两重编号，是同一组坐标偏导与欧氏权重的重排。正时序测试、零对角、傅里叶相位、绝对坐标前向管域、基点积分和 Wick 时间代换的数学含义一致。仍需独立的 Lean 接口匹配，不能把这次人工核对算成当前 comparator 验收。

应用定理后有同一族 \(W\)，满足
\[
\operatorname{IsWickPair}(S,W),\qquad
|W_n(F)|\le A B^{n^2}\|F\|_{wn},
\]
且
\[
\forall V,\quad\operatorname{IsWickPair}(S,V)\Rightarrow V=W.
\]
竞争者没有额外增长假设。

## 8.1 为什么 \(W_1=0,\ W_2\ne0\)

题面中 `IsWickPair` 只要求核在正向管域内全纯。故应当使用严格正时间、有序的欧氏测试来识别核。

一阶欧氏矩恒为零。Wick 核在正时间实欧氏开集上为零，由全纯唯一性及取边值得 \(W_1=0\)。

对于二阶，取 (43) 的 \(h\)，将 \(\theta h\) 和 \(h\) 同时平移到严格正时间，前者全部早于后者。由平移不变性仍有
\[
S_2(\tau_v\theta h\otimes\tau_v h)>0.
\]
若 \(W_2=0\)，其管域全纯核由分布边值唯一性必须恒零，矛盾。

这给出了所需的非零单场向量和同一个 \(W_2\) 的非零性。

## 8.2 为什么 \(W_4^{\mathrm T}\ne0\)

设 \(F_n\) 为同一 Wick 配对的全纯核。前向管域上令
\[
F_4^{\mathrm T}(z)=F_4(z)
-\sum_{ij|kl}F_2(z_i,z_j)F_2(z_k,z_l),
\]
每对都保留下标的原顺序。因为未来锥对加法封闭，任何正向有序子对均仍在二点管域中。

假设 \(W_4\) 在所有复 Schwartz 产品测试上都满足 Wick 因子分解。对固定管域方向 \(\eta\) 和紧支产品测试 \(\varphi=\bigotimes_i\varphi_i\)，考虑
\[
H(\zeta)=\int F_4^{\mathrm T}(x+\zeta\eta)\varphi(x)\,dx,
\qquad\Im\zeta>0.
\]

它在上半平面全纯。各个配对项的积分按变量分成两个二点积分。于是其边值为对应的两个 \(W_2\) 乘积，假设给出 \(H\) 的实轴边值为零。平移紧支测试在每个紧实区间形成紧测试族，分布边值收敛由一致有界原理提升为该族上的一致收敛。故 \(H\) 连续延至实轴，Schwarz 反射和唯一性给 \(H=0\)。

对任意 \(\eta\) 和任意产品测试成立，因此 \(F_4^{\mathrm T}\) 在管域恒为零。

现在取四个非零非负紧支小窗，使其支撑满足
\[
0<t_1<t_2<t_3<t_4
\]
并留有严格间隔。四重张量和每个有序二重张量都是合法平坦测试。Wick 配对将上述核恒等式传回
\[
\kappa_\mu(f_1,f_2,f_3,f_4)=0,
\]
与 (41) 矛盾。

因此一定存在题面要求的复 Schwartz 产品见证，满足
\[
W_4(f_1\otimes\cdots\otimes f_4)
\ne \sum_{ij|kl}
 W_2(f_i\otimes f_j)W_2(f_k\otimes f_l).
\]

该证明没有把可能存在的接触项直接延拓到 Minkowski 空间。

## 8.3 换单位不会破坏任何重建条件

若场乘 \(c>0\)，相应取
\[
M'_n=c^n M_n,\qquad S'_n=c^n S_n,\qquad W'_n=c^nW_n.
\]
在反射正性中将各阶测试乘 \(c^n\)，聚类误差乘 \(c^{n+m}\)。原 OS 增长用 \(c^n\le e^c n!\) 吸收，Wightman 增长把 \(B\) 换成 \(B\max(1,c)\)。

对任意与 \(S'\) 配对的 \(V\)，\(c^{-n}V_n\) 与 \(S\) 配对，故由原唯一性得到 \(V=W'\)。

正反射配对及二点非零性乘 \(c^2\)，两个四阶条件乘 \(c^4\)。一阶仍为零。

所以从单位方差版传回一般归一化时，所有目标都落在原给定 \(\mu\) 上。

---

# 九、存在版可以先完成的独立证明

即便暂时把第三、四节的全尺度论证单独隔离，A₁、B₁ 仍可完成。

P 已在同一选定列上获得：

- 第 27–93 行的共同场律、所有混合矩、正反射范数和共同探针更换。
- 第 1386–1404 行的记录泡界。
- 第 1547–1721 行的全联合矩与欧氏条件。
- 第 1723–2146 行的谱锥、解析性和旋转。
- 第 2155–2176、2213–2236 行的分离见证及正包络比较。

B₁ 有两种独立补强。

**第一种**直接在 P 的记录半径上使用 (32)–(34)。该列的泡界已经足够。

**第二种**使用离对角解析性。负四阶累积量
\[
D_4=\sum_{\pi}M_2\otimes M_2-M_4
\]
是非负测度。它在四点互异区域上有实解析密度。已有一个分离见证，故此密度不恒零。三维四点互异构型空间连通，解析函数不能在某个非空开集恒零。因此任意四个非零非负 Schwartz 窗的正值集合乘积都包含严格正亏损的开子集。积分后得到全部四窗严格负号。

再使用第七节的 E4 推广及第八节的同一族重建，即完成 B₁。

这说明存在版并不需要依赖全尺度新突破，也没有把两条独立存在的子列强行相交。

# 十、证明状态和最值得复核的地方

| 结果 | 状态 |
|---|---|
| v3 的共同选列、全矩、正反射范数、严格单窗和存在分离见证 | 有原稿及相应历史 Lean 记录 |
| 任意极限的方差比、全矩、全 Schwartz 聚类、正反射配对 | 可由上述短证明直接得到 |
| 任意极限的完整欧氏旋转 | 原有旋转证明可转用，全尺度包络与接触控制已补齐 |
| 固定四端反泡界 | P 的三个有限图引理可直接推导，F 和 T 有现成推导，Huang 有独立替代 |
| 三维全尺度平方泡 | T 有候选证明，本次复核并给出接 P 的替代收尾 |
| 全尺度严格四窗 | 全尺度平方泡加固定四端反泡直接推出 |
| OS II 重建、增长及伙伴唯一性 | 已有一般理论和上游 Lean 核心证明，本地接口尚须形式匹配 |
| 同一 \(W_2\) 非零、同一截断 \(W_4\) 非零 | 本报告给出有序测试及边值唯一性的补证 |
| 当前 A₁/A₂/B₁/B₂ 四条完整声明 | **没有据此获得新的 Lean 核验** |

旧 Lean 的范围可直接核对：

- [L/nonzero-qft/output/NonGaussianQFT/Lattice.lean，第 13–31 行](Lean/three-dimensional-ising--lean/research/nonzero-qft/output/NonGaussianQFT/Lattice.lean#L13) 的增长命题是无界性。
- [L/positive-fourth-lean/output/PositiveFourth/Common.lean，第 18–28、103–115 行](Lean/three-dimensional-ising--lean/research/positive-fourth-lean/output/PositiveFourth/Common.lean#L18) 的加强包括共同探针和两种原始严格符号。
- [L/atlas-tangent-lean/output/AtlasTangent/Clustering.lean，第 23–75 行](Lean/three-dimensional-ising--lean/research/atlas-tangent-lean/output/AtlasTangent/Clustering.lean#L23) 使用同一次抽取保留的衰减见证。
- [历史核验索引，第 9–31 行](research-task/task/research-swarm/ising/paper/non-gaussian-evidence.md#L9) 区分了原 comparator、强化导出流与固定高斯探针的核验。

在检查过的后续尝试、T 的历史版本及 [研究任务池订正记录](research-task/task/research-swarm/ising/result.md#discussion) 中，没有找到针对 `core/hit.md`、`core/wired.md`、`core/barrier.md` 或 `higher/bootstrap.md` 本身的撤回。相关结论在[专仓记录第 34–60 行](Topic/three-dimensional-ising/result/record/20261211-tangent-uniqueness.yaml#L34)仍按候选登记。

**若安排下一轮独立数学复核，Lacia 建议集中在四处。**

1. 正场余域的四标计数，特别是先揭其他有标分量以获得无偏余图。
2. 正障碍的双重优化及任意删孔 Harnack 中同一组补偿权的使用。
3. `core/hit.md` 式 (6) 的好坏记录分解，以及式 (7) 中衰减率独立于 \(K_\delta\)。
4. 本报告式 (29)–(31) 的末层梯度吸收和 \(J_s/J_r\) 的尺度选择。

本次没有发现上述四处尚需额外物理假设的断点。它们是目前最缺独立核验、也最有价值集中验证的环节。

**最终判断：A₁、A₂、B₁ 可以先按数学证明成立推进。B₂ 已有值得按完整证明审读的闭合版本，其新增核心是全尺度平方泡界。四条均可接准确的 OS II 重建目标。**

Lacia 全程只读研究仓和历史对象，没有修改仓库或 Git 状态，没有运行 Lean/Lake，没有另开会话或代理，也没有干预 comparator 工程。