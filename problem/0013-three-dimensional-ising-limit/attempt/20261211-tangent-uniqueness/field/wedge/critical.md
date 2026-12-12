# 平方根宽度上的小片和纵向集中

**归属与复用。** 05 [双侧面片 (1)](../../../20261211-ising-c4-05/evolution/spot.md)与[平方根集中 (1)](../../../20261211-ising-c4-05/evolution/critical.md)已有下文 (1)、(3) 的结论。下游可直接采用该处的候选输入。本页保留经 Tomita 截断和有界势余项的另一种接合。

采用 05 [Tomita 穿片 (1)–(4)](../../../20261211-ising-c4-05/evolution/tomita.md)、[小片分解 (3)–(4)](../../../20261211-ising-c4-05/evolution/sparse.md)、[纵条 (1)–(2)](../../../20261211-ising-c4-05/action/narrow.md)及其候选输入。以下对任一固定实际磁切线成立。与 05 [迟移 (1)–(3)](../../../20261211-ising-c4-05/evolution/delay.md)相比，宽度取固定倍平方根，无须假定光面位置概率的密度有界或奇异部分的支撑稀疏。

## 小片上所有有界乘子的弱极限

用 $x,y$ 表纵、横坐标，$t\downarrow0$ 为推进参数，$B_t$ 将 $(u,v)$ 送至 $(tu,v/t)$。取 $A_0<\infty$，$0<s\le A_0\sqrt t$，$q$ 在固定紧集。令 $F$ 为真面乘子，
$$
      \operatorname{supp}F\subset
             \{|x|\le c_0s,\ |y-q|\le c_0s\},
       \qquad EF=0,\qquad \|F\|_\infty\le1 .
$$
支撑指只读该面片内的资料。则对任意固定向量 $\phi,\psi$，
$$
 \boxed{\quad
        \sup_{s,q,F} |\langle\phi,B_t F B_t^*\psi\rangle|
                                      \longrightarrow 0 .
 \quad}                                                             \tag{1}
$$
这里是真面乘子整体的弱算子估计，不给该算子的强收敛。对正的平方根倍数不要求另加趋无穷因子。

任取允许参数的一列，记 $X=B_t F B_t^*$。不妨沿子列
$s^2/t\to d\in[0,A_0^2]$，$q\to q_0$。由 05 穿片稿 (4)，$X\Omega$ 弱趋零，且该估计对二次空间中的任一预紧向量族一致。按稠密性只须证明 (1) 第一槽为 $C\Omega$，$C$ 是左楔中的有界算子。令 $S$ 为右楔 Tomita 算子。用穿片稿 $W=s$ 的几何和相同 $g,L$，置
$$
     Z_t=e^{-iLts a},\qquad
     G_t=\int \frac s t\, g((Y+z-q)/s)\mu_{\rm int}(dz).
$$
这里 $Y$ 是光向横质心，$\mu_{\rm int}$ 是内部交换位置概率，$a,b$ 为两光向动量。$Z_t\to1$ 强。真空上的 $G_t$ 取零。

取 $l>0$ 和 $0\le\chi\le1$ 连续，支在 $[0,1]$，在零的相对邻域为一，置 $P_t=\chi(G_t/l)$。对 $\psi_l=e^{il b}\xi,\ \xi\in\operatorname{Dom} S$ 有
$$
 \boxed{\quad
     \langle C\Omega,X Z_t P_t\psi_l\rangle
                       =\langle C Z_t P_t S\psi_l,X\Omega\rangle .
 \quad}                                                            \tag{2}
$$
这是穿片稿 (2) 的同式。其证明在 $P_t$ 参与处只用 $P_t$ 与 $S$ 交换及谱支在 $G_t\le l$，把实截断直接放在 $\xi$ 上即可。也可先对硬截断使用该式，再在图中作连续函数逼近。

关键是固定 $l$ 时 $P_t$ 强收敛。先令中心为零。在内部交换谱的每个样本上，用 $m(z)$ 表 $\mu_{\rm int}$ 对 Lebesgue 测度的绝对连续密度，允许另有任意奇异部分。于是
$$
       \int s^{-1}g((Y+z)/s)\mu_{\rm int}(dz)
                        \longrightarrow m(-Y)\int g
              \quad\text{对几乎每个 }Y .
$$
这是有限测度的 Lebesgue 微分定理，奇异部分在几乎每点的对称密度为零。有界紧支 $g$ 可在绝对连续部分用 Lebesgue 点，在奇异部分直接用区间质量上盖。$m$ 可以用对称差商的极限取联合可测版本。真实光向表示为 $db/b$ 与横向 $dY$ 上的内部空间，内部测度作用与 $Y$ 无关，故可对一切固定向量先按内部谱分解、再用 Fubini。于是 $\chi$ 截断后在二次空间有强收敛。中心 $q$ 的改变由 $Y$ 平移共轭实现，因平移强连续且 $q\to q_0$，极限为
$$
                P^{(l)}=\chi\left(d\,m(q_0-Y)\int g/l\right).
$$
在真空上取一。每个 $l$ 固定时，$C Z_t P_t S\psi_l$ 因而有强极限。(2) 右边趋零。这一步没有补回 $1-P_t$ 作用于 $S\psi_l$ 的部分，所以不必对 $\|S\psi_l\|$ 随 $l$ 的增长计费。

对任意固定 $\psi$，可依次对正整数 $l$ 选 $\psi_l$ 满足 $\|\psi_l-\psi\|<1/l$，因 $\operatorname{Dom} S$ 稠密，迟移为酉。还原 (2) 左边得
$$
   \limsup_{t\to0}|\langle C\Omega,X\psi\rangle|
             \le\|C\|\big(1/l+\|(1-P^{(l)})\psi\|\big)
$$
沿所取子列成立。几乎处处 $m(q_0-Y)$ 有限，再令 $l\to\infty$ 即为零。每列都有这样的子列，得 (1)。

## 任意固定向量的纵向集中

在真空上取零，令
$$
          I=\nabla A^{-1/2},\qquad J_t=I B_t^*,\qquad \tau=\sqrt2\,t .
$$
则对每个 $c>0$ 和每个固定向量 $\psi$，
$$
 \boxed{\qquad
              \|\mathbf1_{\{|x|>c\sqrt t\}} J_t\psi\|
                                      \longrightarrow0 .
 \qquad}                                                            \tag{3}
$$
在 $\operatorname{Dom}\sqrt A$ 内还可将 $J_t\psi$ 换为 $\sqrt\tau\nabla B_t^*\psi$。后者与 $J_t\sqrt b\,\psi$ 的差由
$\|(\sqrt{b+t^2a}-\sqrt b)\psi\|\to0$ 控制。

给出正侧证明。置 $d=c\sqrt t$，取非负光滑 $f_t$，在 $d\le x\le r_0,\ |y|\le T$ 等于一，支在 $d/2\le x\le 2r_0,\ |y|\le2T$，模至多一。$T$ 固定，$r_0$ 小固定。按 05 小片分解稿 (3)–(4) 及其末节，对紧含在左楔的平移光滑有界局域算子 $C$，
$$
          L_{f_t} B_t^* C\Omega
                =\sum_{r,s}[W_{r,s},B_t^* C B_t]\Omega .
$$
这里两层二幂量级为 $d\lesssim r\lesssim 1,\ s=2^j r\ge r$。$W_{r,s}$ 是只读边长 $O(s)$ 小片的中心化实乘子的积分，各乘子上确界的绝对积分至多 $C_T r^{-2}(r/s)^p$，$1<p<3/2$。$s$ 小时中心 $q$ 有共同紧区间。特别地 $\tau$ 乘全部上确界之和至多 $C_T t d^{-2}$，有界。

取任意固定 $K\gg1$。对 $s\le K\sqrt t$，(1) 使各归一乘子推进后与 $C$ 的交换差在真空配对中一致趋零。对 $s>K\sqrt t$，同 05 小片分解末节的二幂和，用 $p<2$ 直接上盖
$$
       C_T t d^{-2}\big(d/(K\sqrt t)\big)^p+C_T K^{-2}.
$$
先 $t\to0$ 再 $K\to\infty$，得
$\tau\langle B_t^* C\Omega,L_{f_t} B_t^* C\Omega\rangle\to0$。
负侧用右楔。左楔这类真空腿在 $\operatorname{Dom}\sqrt A$ 的图中稠密，见 05 [推进弱式 (7) 后](../../../20261211-ising-c4-05/boost/limit.md)。故 $\sqrt b\, C\Omega$ 在真空补中稠密，因为 $b\le\sqrt2 A$ 且 $\ker b$ 只有真空。由 $J_t$ 的收缩性得到 (3) 的固定矩形版本。再由 05 [固定位置权强极限 (1)](../../../20261211-ising-c4-05/boost/strong.md)在纵向固定正距外及横向无穷远的紧性去掉外截断，证毕。

特别对 $\chi$ 有界且在零连续，$c_0(y)$ 有界连续，
$B_t I^*\chi(x/\sqrt t)c_0(y)I B_t^*\to\chi(0)G_{c_0}$ 强收敛，依然按去真空约定。这里未证明任意给定的 $o(\sqrt t)$ 窗宽可用，也未得到统一的正幂改进。
