# 在同一份分量记录上读取全部乘积自旋

本页是[树上正性 (6)](tree.md)的有限图加强，不取极限。采用[两种奇权 (1)](../energy/response.md)的两种选择。给出一份概率实验，能同时读取所有奇门输入的乘积记录。互斥激活时，若各边 $a=b$ 且用较小奇权，输出是一个二值变量。

## 符号

令 $L$ 是零场有限铁磁图，可有彼此不交的层。$\sigma,\tau$ 是两份独立 $L$ 自旋，$\xi=\sigma\tau$ 为逐站乘积。树叶可在任意层，允许重合，用叶标号记集合，写 $\sigma_A$ 表这些叶上自旋之积。$z$ 为任意一站。取[树稿 (1)–(3)](tree.md)的 $F,w$，在同一份树上写
$$
     W(s)=\sum_{D\ {\rm odd}} w(D)s_D,\qquad
     U(s)=\sum_{D\ {\rm even}} w(D)s_D,\qquad
     C_z=E[\tau_z W(\tau)].
$$
完整版保持 (2)、(4)。互斥版允许在 (2) 的奇 $k$ 时将 $m_{k+1}=k!!$ 换成 $(k-1)!!$，所有偶 $k$ 不变。事实上被 $n$ 激活的子树内只有奇 $k$，故在 (5) 中总是使用 $W(x,0)$ 的奇 $k$ 公式，此处 $W(x,0)$ 指[多数门](majority.md)中的记号。改动后每次恰为 $\mathrm{Maj}_k$，递增且绝对值至多一。叶输入为签名时，各边 $a=b$ 给出二值输出。

置
$$
 T(s,t)=\sum_{A\ {\rm odd},\,B'\ {\rm even}}^*
                  \widehat F(A)w(B')s_A t_{B'},
$$
上标指完整版取全部项，互斥版仅取两套激活边不相交的项。完整版有 $T(s,t)=F(s)U(t)$。$T$ 不与基础电流合并记录混记。以下 $\Phi$ 是任意实或复函数。

## 实验与配对

令 $K(S)=E\sigma_S$，$S$ 可以含重复站。假设 $C_z>0$。先按 $w(D)K(D\triangle\{z\})/C_z$ 抽奇叶集 $D$。这里与站集作对称差以前先投到物理站，并按模二相加。条件于 $D$，在 $L$ 上抽两份独立电流，一份无源，另一份源为 $D\triangle\{z\}$。由二者的合并图取连通分量，包括孤点。各分量独立取公平符号，所得物理站号记作 $\eta$。令 $B$ 为 $R_D(\eta)$，用[树稿 (3)](tree.md)中相应的选择。

则有 $|B|\le1$，以及
$$
 \boxed{\begin{aligned}
   C_z E_*[\Phi(\eta)]&=E[\tau_z W(\tau)\Phi(\sigma\tau)],\\
   C_z E_*[B\Phi(\eta)]&=E[\tau_z T(\sigma,\tau)\Phi(\sigma\tau)].
 \end{aligned}}                                                     \tag{1}
$$
$E_*$ 表上述单次实验。特别地，对任意非负 $\Phi$，
$$
 \begin{split}
      |E[\tau_z T(\sigma,\tau)\Phi(\xi)]|
                 &\le E[\tau_z W(\tau)\Phi(\xi)],\\
      E[\sigma_z T(\sigma,\tau)\Phi(\xi)]
                 &\le E[\tau_z W(\tau)\Phi(\xi)] .
 \end{split}                                                        \tag{2}
$$
第二式也可在左侧加绝对值。右侧不用任何条件号的假设，整体是一份正测度。取 $\Phi=1$ 时，$E[\sigma_z T]=C_z E_*[\eta_z B]\ge0$，因为固定电流记录后 $B$ 对每个分量的号均递增。在二值版本，后一个条件配对等于 $z$ 的分量翻号会改变递推结果的概率。

证明只须取任意站集 $S$ 的 $\Phi(\eta)=\eta_S$。给定 $D$，分量独立符号给每分量偶数个标的指示。按[共同着色的换源](../energy/color.md)，
$$
       E_*[\eta_S\mid D]
             =\frac{K(S)K(D\triangle\{z\}\triangle S)}
                    {K(D\triangle\{z\})}.                           \tag{3}
$$
乘上 $D$ 的权并求和便是 (1) 第一式。在 (3) 中再乘 $\eta_A$，把 $S$ 换成 $S\triangle A$。乘 (3) 以 $R_D$ 中的系数和 $D$ 的权，两处分母均消去。置 $B'=A\triangle D$，恰得到
$$
      \widehat F(A)w(B')K(A\triangle S)K(B'\triangle\{z\}\triangle S).
$$
两份独立自旋给出 (1) 第二式。若 $K(D\triangle\{z\})=0$，则不可能有右侧两个 $K$ 的乘积非零，因某个物理连通分量具有奇源。最后用 $\eta_z\Phi(\eta)$ 代 $\Phi$ 就把 $\tau_z$ 换成 $\sigma_z$。实函数按单项式展开，复函数取实虚部。

## 固定乘积表

完整版取指定表 $u\in\{\pm1\}^{L}$ 上的指示，可等价地写
$$
       \left|E_{u}\big[\tau_z F(u\tau)U(\tau)\big]\right|
                       \le E_{u}[\tau_z W(\tau)] .                  \tag{4}
$$
$E_{u}$ 是原键改为 $J_{ij}(1+u_i u_j)$ 的零场平均。它来自 $\sigma\tau=u$ 的精确条件律。这里 $u$ 可任取，例如按每张物理层内的一组碎片分别翻号。比较[单份重叠场 (1)](overlap.md)，(4) 的 $F$ 不要求在整张实表上递增，但右侧需要保留辅助奇权。互斥版把 $F(u\tau)U(\tau)$ 换为 $T(u\tau,\tau)$。将受限式用于切线时，不能从 [energy 的总绝对误差 (1)](../energy/dilute.md) 自动得到对任意放大后的稀有条件事件都一致的误差。

(1)–(4) 提供固定树上的联合测试，未得到在两个不同物理层将 $z$ 对换时响应比的上盖。
