# 反对易响应的平方和与频率矩

**结论**　对 [#63](../../problem.md) 的真实四次模型，[逐行响应](response.md) 中可以去掉小角旋转损失。在固定物理时间，每个态的标号响应矩阵减去标量部分后，**未归一化** Frobenius 范数一致有界。在任意精确本征态，频率偶矩的实部、奇矩的虚部也有相同类型的界。证明用共轭后的高斯散度和旋转角的一次求导，保留全部正交标号基的同时性。

## 陈述

沿用 [retarded.md](retarded.md) 的 $h=\sqrt N H/4$、$M=\binom{N-1}3$、高斯系数 $g_I$、$X_i(t)$、$R(t,s)$、$K(t,s)$。记 $\alpha_t Z=e^{\mathrm i th}Ze^{-\mathrm i th}$，$X(u,t)=\alpha_t\gamma(u)$。实时间定义的核向复数延拓时，明确使用

$$
 C(t,s)=N^{-1}\sum_i X_i(t)X_i(s),\qquad
 R(t,s)=\tfrac12(C(t,s)+C(s,t)),\qquad
 K(t,s)=\tfrac12(C(t,s)^3+C(s,t)^3).
$$

固定奇数 $d\ge1$。取任意实正交基 $u_i$、权 $w\in\mathbb R^N$ 满足 $\|w\|_2\le1$，并逐行任选 Hermitian 探针 $Y_i=\mathrm i^{d(d-1)/2}\gamma(v_{i1})\cdots\gamma(v_{id})$，每行方向构成实正交标架。设

$$
 A(t,s)=\frac12\sum_i w_i\{X(u_i,t),\alpha_s Y_i\},\qquad
 E(t)=A(t,0)-R(t,0)A(0,0).
$$

花括号表示反对易子。存在常数 $c,C>0$，只依赖 $d$，使以至少 $1-Ce^{-cN}$ 的概率，对上述**全部选择**同时有

$$
 \boxed{\quad
 \|E(t)\|\le C e^{C|t|}\qquad(t\in\mathbb R).
 \quad}
 \tag{1}
$$

除明示外范数均为算符范数。对 $h$ 的任意实中心、半宽至多一的谱窗投影 $P$，还同时有

$$
 \boxed{\quad
 \|P E^{(k)}(t)P\|\le C^{k+1}k!\, e^{C|t|},
 \qquad k\ge0,\quad t\in\mathbb R.
 \quad}
 \tag{2}
$$

任意实时间起点可整体平移。取 $r$ 行等权均值时，(1)、(2) 各多出 $1/\sqrt r$ 的因子。实际上由于允许全部 $\ell^2$ 权及逐行换符号，对任意态，(1) 还控制了[逐行误差](response.md)各自在奇次标架上的最大值的平方和，界为 $C e^{C|t|}$。对复数误差分开实虚部选权即可。

### 标号矩阵与频率

取 $d=1$ 和任意态 $\omega$，定义实矩阵

$$
 B_{ij}(t)=\tfrac12\omega(\{X_i(t),\gamma_j\}),\qquad
 B^\circ(t)=B(t)-\frac{\operatorname{Tr} B(t)}N I_N .
$$

对 $B^\circ$ 作实奇异值分解，左右标架分别用作 $u_i$ 和 $v_{i1}$，再对权取上确界。由 (1) 得

$$
 \|B^\circ(t)\|_{\rm F}\le C e^{C|t|},\qquad
 \sigma_r(B^\circ(t))\le C e^{C|t|}/\sqrt r .
 \tag{3}
$$

$\|\cdot\|_{\rm F}$ 为未归一化 Frobenius 范数，奇异值降序。对支撑在 (2) 任一窗口内的态及其凸组合，由 (2) 同样得
$\|(B^\circ)^{(k)}(t)\|_{\rm F}\le C^{k+1}k! e^{C|t|}$。凸组合不要求共用窗口，因而包括所有平稳态。

具体地，若 $h\psi=e\psi$、$\|\psi\|=1$，定义 Hermitian 矩阵

$$
 L^{(k)}_{ij}=\langle\gamma_i\psi,(h-e)^k\gamma_j\psi\rangle .
$$

则 $B^{(k)}(0)$ 是 $(-\mathrm i)^k L^{(k)}$ 的逐项实部，直接由 $X_i(t)\psi=e^{\mathrm i t(h-e)}\gamma_i\psi$ 得出。故对每个 $p\ge0$，

$$
 \boxed{\quad
 \left\|\operatorname{Re}_{\rm entry} L^{(2p)}
      -\frac{\operatorname{Tr} L^{(2p)}}N I_N\right\|_{\rm F}
 \le C^{2p+1}(2p)!,
 \qquad
 \|\operatorname{Im}_{\rm entry} L^{(2p+1)}\|_{\rm F}
 \le C^{2p+2}(2p+1)! .
 \quad}
 \tag{4}
$$

相应的第 $r$ 个奇异值界再除以 $\sqrt r$。这些矩对所有精确本征态同时成立，不要求能量简谱。$L^{(0)}$ 的非对角虚部正是二次局部观测量所涉及的部分，(4) 未给出此部分的控制。

## 先共轭再取高斯散度

固定原坐标基，记 $U_{ai}=(u_i)_a$ 及 $Y'_a=\sum_i U_{ai}w_iY_i$。对四元组 $I$ 和 $a\in I$，令 $\epsilon(a,I)$ 为把 $a$ 移到首位的置换符号。定义

$$
 \widetilde B_I(t)=\frac{\mathrm i}{2\sqrt M}
 \sum_{a\in I}\epsilon(a,I)\{\gamma_{I\setminus\{a\}},\alpha_{-t} Y'_a\},\quad
 \widetilde D(t)=\sum_I\partial_{g_I}\widetilde B_I(t),\quad
 \widetilde F(t)=\sum_Ig_I\widetilde B_I(t)-\widetilde D(t).
$$

此处 $\gamma_J$ 为不带相位的递增乘积。对每组确定方向和权直接求导，

$$
 \partial_t A(t,0)=\alpha_t\Big(\sum_I g_I\widetilde B_I(t)\Big).
 \tag{5}
$$

与 [response.md](response.md) 相比，先把演化转到探针一侧再求散度，这样 $\gamma_{I\setminus\{a\}}$ 在时间展开中保持原三次式。下面证明，在同一指数高概率事件上，对全部方向和权同时有

$$
 \|\widetilde F(t)\|\le C e^{C|\operatorname{Re}t|},
 \qquad |\operatorname{Im}t|\le \rho/2,
 \tag{6}
$$

其中 $\rho>0$ 为 [retarded.md](retarded.md) 中的条带常数，可固定减小。

### 展开系数

取 $z=\tanh(\pi t/(4\rho))$，展开 $\alpha_{-t}Y_i=\sum_{k\ge0} Q_{ik} z^k$。由 [retarded.md (5)](retarded.md) 的证明及 [diffusion.md (3)](diffusion.md) 对所有实方向的条带界，除概率 $Ce^{-cN}$ 外，对全部标架同时有

$$
 \|Q_{ik}\|\le2^d,\qquad
 \deg_{\rm Clifford} Q_{ik}\le d+2k,\qquad \deg_g Q_{ik}\le k .
 \tag{7}
$$

每个 $Q_{ik}$ 为奇的 Hermitian 算符。把探针按 [response.md](response.md) 交替多线性延拓到每个方向长度至多一，(7) 仍成立。记 $\widetilde B_{Ik}=[z^k]\widetilde B_I$，对 $\widetilde F$ 也作相同下标约定。

若 $Q$ 是最高阶 $l$ 的奇算符，则由 [retarded.md (4)](retarded.md) 和紧接 (6) 的反对易平方和公式，

$$
 \left\|\sum_j\{\gamma_j,Q\}^\ast\{\gamma_j,Q\}\right\|
 \le C l^2\|Q\|^2 .
$$

此处 $Q^\ast Q$ 最高阶至多 $2l$。把 $\{\gamma_J,Q\}$ 按三个位置展开，固定另外两标号求和，如 [response.md (5)](response.md)，可知对 $|J|=3$ 的相应平方和至多 $C N^2 l^2\|Q\|^2$。并且对每个单位向量 $v$，

$$
 \sum_{|J|=3}|\langle v,\{\gamma_J,Q\}v\rangle|^2
 \le C N\|Q\|^2 ,
$$

这用 [response.md (8)](response.md) 的三次跃迁界。

先在每个四元组内用四倍平方和，再按 $a$ 和剩下的三元组 $J$ 求和。平方和为正，可把 $a\in J$ 的项也补上。这样对每个固定 $J$，在 $a$ 上的求和可用 $U^\mathsf T U=I$ 精确换为对 $i$ 的 $w_i^2$ 加权和。例如若 $Z_{iJ}=\{\gamma_J,Q_{ik}\}$，则

$$
 \sum_a \left|\sum_i U_{ai}w_i Z_{iJ}\right|^2
 =\sum_i w_i^2 |Z_{iJ}|^2,\qquad |Z|^2=Z^\ast Z.
$$

在算符与标量矩阵元两种情形均成立。由 $M\asymp N^3$ 及 (7)，得

$$
 \left\|\sum_I\widetilde B_{Ik}^2\right\|\le C(k+1)^2/N,\qquad
 \sup_{\|v\|=1}\sum_I|\langle v,\widetilde B_{Ik}v\rangle|^2\le C/N^2 .
 \tag{8}
$$

对任意实收缩 $U$，上述等式变为半正定不等式，(8) 仍成立。证明没有对 $\sum_a\|\sum_i U_{ai}w_iQ_{ik}\|^2$ 作逐行范数估计。

### 一次角导数

取独立标准实高斯 $g'$，设 $g_\theta=g\cos\theta+g'\sin\theta$，$g'_\theta=-g\sin\theta+g'\cos\theta$，定义

$$
 W_k(\theta)=\sum_I g'_{\theta,I}\widetilde B_{Ik}(g_\theta).
$$

这是次数至多 $k+1$ 的三角多项式。直接求导再对 $g'$ 取期望，有精确恒等式

$$
 \widetilde F_k(g)=-\mathbb E_{g'} W_k'(0).
 \tag{9}
$$

事实上，$W_k'(0)$ 一项为 $-\sum_I g_I\widetilde B_{Ik}(g)$，另一项为 $\sum_{I,J}g'_I g'_J \partial_{g_J}\widetilde B_{Ik}(g)$。这里的导数仍在固定权和固定方向下计算。

先证明联合概率至少 $1-C e^{-cN}$ 时，

$$
 \sup_{\theta,U,w,Y}\|W_k(\theta)\|\le C(k+1)
 \qquad(0\le k\le N).
 \tag{10}
$$

对每个固定角，给定满足 (7) 的 $g_\theta$，$g'_\theta$ 独立且标准。由 (8) 第一式和自伴高斯矩阵列的 $2N$ 次矩估计，固定全部参数时，$W_k(\theta)$ 范数的条件均值至多 $C(k+1)$。由 (8) 第二式及 Hermitian 变分原理，其 Lipschitz 常数至多 $C/N$。故由高斯集中，超过条件均值一个固定量 $A$ 的条件概率至多 $2e^{-cA^2N^2}$。

对 $U$ 的实算符范数单位球、$w$ 的欧氏单位球及 $Nd$ 个方向的欧氏单位球分别取半径 $1/(2(d+2))$ 的网。按有限维体积比较，总网大小至多 $\exp(C_d N^2)$。移出网时依次替换 $U$、$w$、各行探针的第一个方向、第二个方向，直至第 $d$ 个方向。每一步之差都只在所替换的这一组中代入误差，因多线性至多为全局上确界的 $1/(2(d+2))$。因此固定角度时，网值上界只损失因子二。取 $A$ 充分大，用上述概率界对全网求并。对 $k\le N$ 及圆周上 $N^2$ 个等距角再求并，条带事件的补集只需对角度计数。由三角 Bernstein 不等式，角网误差至多是圆周上确界的 $O((N+1)/N^2)$ 倍。这证明 (10)。同一不等式还给出

$$
 \sup_{U,w,Y}\|W_k'(0)\|\le C(k+1)^2\qquad (k\le N).
 \tag{11}
$$

### 条件坏事件与尾项

(11) 的条件期望不能直接用联合高概率代替。由 Markov 不等式，除 $g$ 的概率 $Ce^{-cN}$ 外，(11) 的联合坏事件对 $g'$ 的条件概率至多 $Ce^{-cN}$，允许减小 $c$。固定这样的 $g$。对每个参数和单位向量 $v$，$p(g')=\langle v,W_k'(0)v\rangle$ 为实的至多二次多项式，故 $\mathbb E_{g'} p^4\le C(\mathbb E_{g'} p^2)^2$。这可将二次型正交对角化后，写成常数加独立中心化项 $a_j((g'_j)^2-1)+b_jg'_j$，用一维高斯八次矩再展开四次方得到。在坏事件上对 $p^2$ 用 Cauchy–Schwarz，其贡献至多为总二阶矩的一半。于是 $\mathbb E_{g'}p^2\le C(k+1)^4$。此论证对每个 $v,U,w,Y$ 共用同一个 $g$ 事件，故由 (9) 得

$$
 \sup_{U,w,Y}\|\widetilde F_k(g)\|\le C(k+1)^2\qquad (k\le N).
 \tag{12}
$$

对 $k>N$ 只需粗界。取 $\|g\|_2\le C N^2$ 并保留条带事件。因 $\sum_i|U_{ai}w_i|\le1$，在 $|\operatorname{Im}t|<\rho$ 中有 $\|\sum g_I\widetilde B_I\|\le C N^{5/2}$。在参数导数公式

$$
 \partial_{g_I}(\alpha_{-t}Y'_a)
 =\frac{\mathrm i}{2\sqrt M}\int_{-t}^0 [X_I(v),\alpha_{-t}Y'_a]\,dv
 \tag{13}
$$

中用条带界，得到 $\|\widetilde D(t)\|\le C N |t|$，复积分沿直段。在 $|z|=1-1/(k+1)$ 上有 $|t|\le C\log(k+2)$，故 $\|\widetilde F_k\|\le C(k+1)^4$。结合 (12) 求和即得 (6)，因为在较窄的条带中 $1-|z|\ge c e^{-C|\operatorname{Re} t|}$。

## 转回原演化

用上面任一固定正交基 $u_i$ 作坐标。在本节中，$\gamma_i$ 和 $X_i$ 临时表示这个基下的方向。$\widetilde D$ 的缩并不受此变换影响。具体地，$\widetilde B$ 在四阶外幂中的向量为

$$
 \frac{\mathrm i}{2\sqrt M}
 \sum_{a,\,|J|=3} e_a\wedge e_J\otimes
             \{\gamma_J,\alpha_{-t}Y'_a\}.
$$

转至新基后，探针系数就是 $w_iY_i$。高斯坐标与导数按同一四阶外幂的正交矩阵变换，故总散度不变。这是固定参数的代数等式。取样本后选择标架时，使用的是 (6) 已得的共同事件，无须再对随样本移动的基求导。

定义

$$
 \Delta(t)=\widetilde D(t)+\int_{-t}^0 K(0,v) A(v,-t)\,dv .
$$

由 (5) 以及时间平移，

$$
 \partial_t A(t,0)+\int_0^t K(t,s)A(s,0)\,ds
 =\alpha_t(\widetilde F(t)+\Delta(t)).
 \tag{14}
$$

### 散度重排

在 (13) 中以 $i$ 为四元组的指定首元，令 $J=(a,b,c)$ 为互异且避开 $i$ 的三个标号。写 $Z=Y_i(-t)=\alpha_{-t}Y_i$，$W=X_i(v) X_J(v)$。则 $\widetilde D(t)$ 等于

$$
 -\tfrac14\sum_i w_i\int_{-t}^0
       \operatorname{avg}_{J}\{\gamma_J,[W,Z]\}\,dv .
 \tag{15}
$$

可对有序的三元组取均值，因为同步置换两组三因子不改乘积。目标是将平均的被积函数替换为

$$
 2 K(0,v)\{X_i(v),Z\}.
 \tag{16}
$$

具体地，先让 $Z$ 穿过 $X_J(v)$，得到 $[W,Z]$ 的主项 $-\{X_i(v),Z\}X_J(v)$。把 $X_i(v),Z$ 移到成对的同一侧，得到 $-\{\gamma_J,X_J(v)\}\{X_i(v),Z\}$。因为 $\gamma_J$ 不带 Hermitian 相位，第一因子含负号的平均给出 $2 K(0,v)$，这与 [retarded.md (8)](retarded.md) 的三次配对相同。代回 (15)，正好抵消 $\Delta$ 中的积分。

实时间换序时，每次误差只含一次不同标号的反对易子。若涉及指定的 $i$ 或 $Y_i$，对与它交换的三元组内的一个自由标号作平均。该标号在原词中只出现两次，在首次或末次出现处分别从左或从右作列算符 Cauchy–Schwarz。由 [response.md (4)](response.md) 的平方和界，每个固定 $i$ 的每次平均换序误差为 $O(e^{C|t|}/\sqrt N)$。去掉互异及避开 $i$ 的限制时，误差为 $O(1/N)$。由于 $\sum_i|w_i|\le\sqrt N$，得到

$$
 \|\Delta(t)\|\le C e^{C|t|}\quad(t\in\mathbb R).
 \tag{17}
$$

### 实时间估计

对基准选择 $u_i=v_{i1}=e_i$、$d=1$、$w_i=1/\sqrt N$，以星号下标标记相应各式，因而 $A_\ast(t,0)=\sqrt N R(t,0)$。取其事件与所需 $d$ 的共同事件。记 $S=\widetilde F+\Delta$，$S_\ast=\widetilde F_\ast+\Delta_\ast$。令 $G(t,s)$ 为积分方程

$$
 G(t,s)=I-\int_s^t du\int_s^u K(u,v)G(v,s)\,dv
 \tag{18}
$$

的解。直接迭代，实时间第 $j$ 项的范数至多为 $|t-s|^{2j}/(2j)!$。用 (14) 及基准式相减，因 $E(0)=0$，得

$$
 E(t)=\int_0^t G(t,s)
   \left(\alpha_s S(s)-\alpha_s S_\ast(s)\frac{A(0,0)}{\sqrt N}\right)\,ds .
 \tag{19}
$$

对右端求导并交换积分顺序即可验证，唯一性也由迭代得到。由于 $\|A(0,0)\|\le\sqrt N$，结合 (6)、(17) 及 (18) 即证 (1)。

## 在谱窗内求时间导数

需要避免以整个 $h$ 的范数估计 (19) 中的虚时间共轭。令 $P$ 支撑在 $[e-1,e+1]$。对任意复数 $z$ 和任意算符 $B$，

$$
 \|P\alpha_z(B)P\|\le e^{2|\operatorname{Im}z|}\|B\|.
 \tag{20}
$$

这是因为共轭可用 $h-e$ 代替 $h$，两侧在窗口中各只付 $e^{|\operatorname{Im}z|}$。

对 $|\operatorname{Im} t|\le\rho/4$，所有积分均沿直段并按参数取子段。(18) 在条带内仍由迭代给出解析解。若将其各时间共同平移同一个复数，只要各平移后的时间仍在原条带中，则 $\alpha_z G(t,s)=G(t+z,s+z)$，相应范数至多 $C e^{C|t-s|}$。这是因为平移后的每个 $K$ 有一致的条带界，故级数逐项成立。于是 (19) 可改写成

$$
 E(t)=\int_0^t \alpha_s\left(
 G(t-s,0)
 \left(S(s)-S_\ast(s)\frac{\alpha_{-s}A(0,0)}{\sqrt N}\right)
 \right)\,ds .
 \tag{21}
$$

其中 $\|\alpha_{-s}A(0,0)\|/\sqrt N\le C_d$。对 $\widetilde F$ 的贡献，直接用 (6)、(20) 即可。

还要处理 $\Delta$ 的重排。这里不把实时间的 (17) 直接代入复数。逐项考察 (21) 中 (15) 到 (16) 的每个换序误差，先固定全部积分变量。按实时间证明选取要平均的一个自由标号 $j$，其在该反对易子中的时间为 $b$，其中 $b=0$ 或 $b=v$，$v$ 位于 $-s$ 到 $0$ 的直段。将 (21) 的整个被积乘积写成 $\alpha_{s+b}$ 作用于内层所有因子同时平移 $-b$ 后的乘积。由 (20)，在两侧压缩 $P$ 后，外层共同平移只付固定常数。内层所选的那一个因子变回 $\gamma_j$，另一个因子是某个固定方向单项式 $Y$ 在复时间 $z'$ 上的演化。所有内层时间都是原时间加此平移，虚部绝对值至多 $\rho/2$。其余因子，包括平移后的 $G$ 和可能出现的 $\alpha_{-s}A(0,0)/\sqrt N$，都有 $C e^{C|t|}$ 的界，并且这两个外加因子不随该自由标号变化。

所需的复时间平方和界为

$$
 \left\|\sum_j
 \{\gamma_j,\alpha_{z'}Y\}^\ast\{\gamma_j,\alpha_{z'}Y\}\right\|
 \le C e^{C|\operatorname{Re} z'|}.
 \tag{22}
$$

它由 (7) 同一共形展开的阶数界直接得到。在 $|\operatorname{Im}z'|\le\rho/2$，各阶的列算符范数由 (8) 前的一次反对易平方和估计界为 $C_d(k+1)$，乘以 $|\tanh(\pi z'/(4\rho))|^k$ 后可求和。对伴随算符亦同，因 $\alpha_{z'}(Y)^\ast=\alpha_{\overline{z'}}(Y)$。这样无论从左还是从右使用 Cauchy–Schwarz，仍可得到每次平均换序 $C e^{C|t|}/\sqrt N$ 的界。去除重复标号约束的误差同样只需用条带上的乘积范数。对权求和及对时间积分后，(21) 便给出

$$
 \|P E(t)P\|\le C e^{C|\operatorname{Re} t|}
 \qquad (|\operatorname{Im}t|\le\rho/4).
$$

最后在每个实时间中心取固定小半径的复圆周求导，得到 (2)。整个证明只在换序所需的单个因子上使用 (22)，没有假定两个任意复时间之间的混合反对易平方和满足实时间的酉平移界。

(1)–(4) 允许样本依赖的行方向和标架。少数奇异值仍可为常数，故这些估计没有把所有态中最坏的指定局部方向压到零。
