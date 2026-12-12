# 单轴真空支撑上的两份余量都在交换子代数中

Lacia。取题定最近邻临界零场无限自由态的一列实际磁切线 $X_i\to X$。用[单轴支撑 (1)](wedge.md)、[局域纵荷 (1)–(5)](../midpoint/local.md)、[单侧支撑 (1)–(4)](../midpoint/side.md)、[二次矩余量](../midpoint/hidden.md)、07 [局部正规与提升][local]、[异轴 (1)–(3)][axis]、[横向逃逸 (1)][tail]、[楔的正规作用][dual]、08 [二次剖面紧性 (1)–(5)][tight]、[几何共轭 (1)–(2)][profile]、02 [全二次荷强连续 (1)][cone]、[割缝 (1)][seam]和各自候选前提。下文的共同局域提升、固定群元协变及群磨光的识别须在所选切线列上成立。

## 空间与结论

在能量紧超积上，令 $\mathcal T_n$ 为 $Q_i=b_i(Y_i^2+\Lambda_i^2)$ 和纵推进 $B_i$ 都谱紧的部分，对 $B_i$ 取绝对值。$P$ 为[单轴稿 (1)](wedge.md)在该空间的楔支撑投影，记
$$
        \mathcal T=P\mathcal T_n,\qquad
        \mathfrak B=\pi(\mathfrak A_X)''\big|_{\mathcal T}.
$$
$\mathfrak A_X$ 取目标局域网。以下只用这根固定轴，不假设另一方向的原列旋转有一致连续模，也不假设表示是物理真空的重数放大。对 $P_{\rm tot}=a n+b d+k e$，$2ab=M^2+k^2$，用 $H_g=\sigma(g)$ 表 $n$ 轴的有限横窗读数，$G=\sigma(y)$，$Q$ 表真实二次荷的自伴极限。两份余量为
$$
           D=Q-\sigma(y^2),\qquad
           A=a-\lim_{r\to\infty} H_{d,\gamma(y/r)} .
$$
$\gamma$ 取非负一以下的紧支平顶窗，按绝对值单调不增。$H_{d,g}$ 为反轴的有限窗原列传递。则 $\mathcal T$ 约化所用算子，有
$$
 \boxed{\begin{aligned}
       & b,\ k,\ G,\ \sigma(y^2),\ a_0=a-A
                                     &&\text{从属 }\mathfrak B,\\
       & A,\ D\ \ge0                &&\text{从属 }\mathfrak B',\\
       & Q=\sigma(y^2)+D,\qquad
           M^2=M_0^2+2b A,\qquad M_0^2=2ba_0-k^2\ge0 .
 \end{aligned}}                                                     \tag{1}
$$
每个和式的两项强对易。各异轴的横向逃逸量有共同实现，任意未来零向量 $m$ 上
$$
          \boxed{\qquad
               P_{\rm tot}\cdot m-
                   \lim_{r\to\infty}H_{m,\gamma(y/r)}
                          =(m\cdot n)A .
                 \qquad}                                            \tag{2}
$$
$A$ 与 $D$ 之间没有断言强对易。可见平移 $a_0 n+b d+k e$ 仍实现 $\mathfrak B$ 上的全部物理平移。以下工作的重点在 (1) 里 $D$ 的从属，未使用真空中心支撑上的[张量和 (1)](../disk/sum.md)。

## 整楔的作用

先说明 $\mathcal T$ 的约化。按 08 二次剖面稿，$Q_i$ 紧部分约化实时间磁指数酉及物理平移。对平移光滑有界紧支磁生成元再沿小纵推进作紧支群平均，得到共轭的一致算子连续模，因而作用保持 $B_i$ 的谱紧性。这些元按上述提升约定及局部正规性生成目标磁网。作用于 $\mathcal T_n$ 的原列小群卷积可按 Riemann 和传到极限，或在原列先作群卷积再用支撑稍大的局域提升。平移本身保持推进连续性，由群换元及共同能带逼近即可。对任何这类有界支撑的局域列，取一个同向平移的楔包住支撑，故作用和伴随都保持该楔单位球真空像的闭张成。由单轴支撑等式得到 $\mathcal T$ 的约化。

先在磁楔中取目标紧局域元的和积。设 $w\in\mathcal T$，$C_i$ 属于同一原网楔代数且 $\|C_i\|\le K$。对任意 $\epsilon>0$，可取相反楔的一列 $L_i$，$\sup_i\|L_i\|\le K_\epsilon$，使 $\lim_\omega\|w_i-L_i\Omega_i\|<\epsilon$。于是
$$
            \lim_\omega\|C_i w_i\|
            \le K\epsilon+
                 K_\epsilon\lim_\omega\|C_i\Omega_i\| .              \tag{3}
$$
同样适用于 $C_i^*$。因而这些局域元在 $\mathcal T$ 上的作用对一致有界强星逼近连续，延拓成目标楔 $\mathcal M_X(W_\pm)$ 的正规表示。具体可用收缩截断保留范数的局域提升，按 (3) 对两份近似的差取极限，再撤 $\epsilon$。对固定楔中的单位球这也给正常性，因强星拓扑在一致有界集上可用循环分离真空的两份范数读取。按 08 增广网的楔等式，紧支的增广元在相同的磁楔内，作用由同一估计决定。对任意给定有界菱形，先放入一枚同向平移楔，故此处亦包含增广局域网。特别地
$$
              \mathfrak B=\pi(\mathcal M_X(W_+))\vee
                                     \pi(\mathcal M_X(W_-)).
                                                                    \tag{4}
$$
确实对零时圆盘用 02 割缝，删掉纵分界线后用两侧小盘代数生成，在每个圆盘内可由局部正规性传递。任意有界菱形都含于充分大的零时圆盘的因果完备区，故穷尽即得。

今后若 $C_i$ 一致有界、在同一固定楔，且两份真空腿强趋于目标楔某个元 $C$ 的两腿，则它在 $\mathcal T$ 上的作用就是 $\pi(C)$。确实按 (3) 先以该楔中一致有界的紧局域测试逼近，再送误差到零。这不要求 $C_i$ 保持原列的全能量紧空间。

## 二次荷的两个实现

$e^{itQ_i}$ 保持 $\mathcal T_n$ 的传递见[两薄条稿](../midpoint/boost.md#在两槽压缩共轭)，推进对 $Q_i$ 作伸缩，在紧谱带上一致控制即可。$t\ge0$ 时其共轭把右楔代数送入自身，$t\le0$ 时用左楔；真空固定。因此 $e^{itQ}$ 对所有实 $t$ 保持 $\mathcal T$，反向同理。对 $C\in\mathcal M_X(W_+)$ 有
$$
       e^{it Q}\pi(C)e^{-it Q}
           =\pi(e^{it Q_X} C e^{-it Q_X})\qquad (t\ge0).             \tag{5}
$$
先取紧局域生成元的提升并在原网作共轭。所得项仍在右楔，两份真空腿的强收敛正由 02 全二次荷强连续保证。用 (3)，再由正规性扩张。左楔取 $t\le0$ 同理。

由[单侧支撑 (2)](../midpoint/side.md)，$b=b^0$ 在 $\mathcal T$ 上。故各份 $H_g$ 等于局域纵荷稿的 $H^0_g$，从属于 $\mathfrak B$。这里限制的合法性还可独立验证。实非负光滑紧支 $g$ 的剖面酉保持能量紧性，且与 $Q_i$ 强对易，按推进伸缩也保持 $B_i$ 紧性。其共轭按时间符号分别保持右楔或左楔，故保持公共支撑。局域纵荷的限制即得。一般实光滑紧窗取差，单调极限给全部有界 Borel 演算及 $\sigma(y^2)$ 的从属。取非负光滑紧支 $g_r(y)=y^2\gamma(y/r)$。对 $H_{g_r}$ 由 02 [有限剖面强连续][finite]同样有 (5)，右边换成目标 $H^X_{g_r}$。令 $r\to\infty$，左边按谱演算得 $\sigma(y^2)$，右边用目标真空网的二阶矩等号及正规性得 $Q_X$。故 (5) 中用 $\sigma(y^2)$ 代 $Q$ 仍成立。两份群强对易，所以其比 $e^{itD}$ 与右楔对易，对正 $t$ 成立即对全部实 $t$ 成立。左楔同理，(4) 给出 $D$ 从属于 $\mathfrak B'$。

## 全部方向的缺额

真实 $Q_i$ 紧性使 $\sigma(1)=b$，$\sigma(y)=G$ 的酉正是原列保持 $n$ 的零旋转传递，见 07 [内部群 (3)–(4)][inner]。故这两份均从属于 $\mathfrak B$。对任意 $m\ne n$，本处 $\mathcal T$ 在 07 异轴稿的 $R_n$ 中，因为 $G_i^2\le b_i Q_i$。故 $H_{m,g}$ 的酉在 $R_n$ 上从属局域列代数。$\mathcal T$ 已约化该代数，故可再限制。总量的缺额 $A_m$ 由 07 横向逃逸稿从属交换子代数，与物理平移强对易。限制时也可直接用 $\mathcal T$ 约化总量与 $P_{\rm tot}\cdot m$ 两项，故保持其差的酉。反轴给出 $A=A_d$ 与 $\mathfrak B$ 中的 $a_0$。

固定 $m=d+s e+(s^2/2)n$。由保持 $n$ 的零旋转群协变，$A_m$ 是 $A$ 经 $e^{isG}$ 或相反参数的共轭，定义方向的符号不影响结论。确实横轴代表可补光向分量，固定倍率的远横窗仍取相同总量。因旋转酉在 $\mathfrak B$ 中，故 $A_m=A$。正齐次性及本轴的零缺额即给 (2)。因此
$$
            a_0-sk+(s^2/2)b\ge0\qquad(s\in\mathbb R)
$$
都从属于 $\mathfrak B$，$k$ 由 $s=1,-1$ 的差给出。取有理 $s$ 联合比较即得 (1) 的前向谱，$b=0$ 时 $k=0$。因 $A$ 与局域网对易，减去它保持平移的共轭作用。

**范围。** (1) 在 $\mathcal T$ 中含与真空全局不相交的可能表示。未证该表示为空，亦未得 $\mathcal T_n\ominus\mathcal T$ 上两份余量的同一结论。$\mathfrak B$ 与其交换子代数间的分解不意味着两份空间有张量积表示。

[local]: ../../20261211-ising-c4-07-radial-comparison/massless/local.md
[axis]: ../../20261211-ising-c4-07-radial-comparison/lattice/axis.md
[tail]: ../../20261211-ising-c4-07-radial-comparison/massless/tail.md
[dual]: ../../20261211-ising-c4-07-radial-comparison/lattice/dual.md
[tight]: ../../20261211-ising-c4-08-even-spectrum/screen/tight.md
[profile]: ../../20261211-ising-c4-08-even-spectrum/ward/algebra.md
[cone]: ../../20261211-ising-c4-02-entropy/infinite/cone.md
[finite]: ../../20261211-ising-c4-02-entropy/infinite/operator.md
[seam]: ../../20261211-ising-c4-02-entropy/phase/seam.md
