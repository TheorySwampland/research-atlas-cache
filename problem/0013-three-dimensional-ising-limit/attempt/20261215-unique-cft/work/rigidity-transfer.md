# 双磁窗的整核强收敛

设格距 $a_n\to0$，临界零场自由态 $\nu$ 在固定探针方差归一后沿此列有磁场弱极限。取两份独立的原格与极限场耦合。先抽共同子列，使边长为 $1/(m+1)$ 的固定半开立方磁窗逐一几乎处处收敛。下文所有口径都在耦合选好以后指定。

取整数序列 $u_n,v_n,j_n$，$a_n(u_n,v_n,j_n)\to(x,y,z)$，$0<x<y<z$。设 $S_n$ 为半径 $u_n$ 的最大范数闭格框，$T_n$ 为任一有限宿主中半径严格大于 $v_n$ 的部分。宿主最终包含半径 $j_n$ 的格框。宿主只限制记录，测度一直是无限格临界态。记 $W(S,T)$ 为两端完整记录的联合律对独立边际乘积的密度。

$W_n=W(S_n,T_n)$ 在同一份耦合上强收敛于 $L^2$。极限只依赖第一份极限场在 $\{|z'|_\infty<x\}$ 与第二份极限场在 $\{|z'|_\infty>y\}$ 的限制，具有双边正界和积分一。下游工程 `UniqueCFT.Lattice.Report.Collar.Local` 的 `exists_local_density` 已逐文件严格检查。共同耦合用 `UniqueCFT.Transfer.exists_realization`。将极限识别为连续场联合律的密度还需对局部柱测试核实积分。

## 取小框的代价

取 $A\subset S,B\subset T$，分别从两端删去很薄的正比例带。写 $W=W(S,T)$，$H=W(A,B)$。两端分离给各密度统一上盖 $C$。按条件期望有

$$
 \|W\|_2^2-\|H\|_2^2
 \le C\{d(S\setminus A,T\mid A)+d(T\setminus B,A\mid B)\}.       \tag{1}
$$

这里 $d$ 是[薄层稿 (3)](rigidity-collar.md)的一次偏差。第一侧的平方范数差可直接写成 $\sum_t\mathbb E[(P(t\mid S)-P(t\mid A))W(S,t)]$，另一侧同理。该式允许 $T$ 向外无界增长。

薄层稿的平移只需局部条件。设平移 $d_0$ 在欲加面 $L$ 的 $3R$ 邻域内恰使原记录 $P$ 变成 $P\cup L$。令 $N|d_0|_\infty\le R$，将 $P+i d_0$ 截到原面 $2R$ 邻域内得到 $P_i$。则 $P_{i+1}=P_i\cup(L+i d_0)$。把每次丢弃的记录和所有平移后的远端一起放入共同远端。若原远端离 $L$ 至少 $4R$，共同远端离新加入的全部记录仍有 $R$。于是薄层稿 (3) 给 $N d^2\le4(C_0-1)$。平移外侧时只需宿主含足够厚的一圈，无需对其外边界另作分离。

## 单一中间壁

在 $S,T$ 之间固定一个到两侧距离均有正宏观下界的壁 $J$。在 $S\setminus A$ 选有限格胞磁窗 $s$，加独立标准高斯 $Z$。对 $|f(A)|\le1$ 定义

$$
 P_s f(v)=\int\mathbb E[f(A)\mid s+Z=v+w]\,d\gamma(w).
$$

$\gamma$ 是标准高斯律。$P_s$ 是正的保常算子，$\|P_s f(s)\|_2\le\|f\|_2$。用高斯平移后密度的一次距离 $\rho$ 得 $|P_s f(v)-P_s f(v')|\le\rho(v,v')$，且 $\rho(v_i,v)\to0$ 对每个 $v_i\to v$ 成立。外端 $P_t$ 同理。

体积报告估计只需保证

$$
 |\mathbb E_\nu[(f(A)-P_s f(s))g(J)]|\le\epsilon
 \quad (|f|,|g|\le1).
$$

由格点分离及 $J,T$ 的密度上盖，固定每个 $T$ 的值，把它对 $J$ 的相对似然除以上盖当作 $g$ 再对 $T$ 求和。因而 $f$ 可依赖整个远端记录，支付 $C\epsilon$。反向用 $J,S$ 也有此结论。这些正距上盖可在选薄带之前统一。

设 $f=H/C$，$G=C P_tP_s f$。对一个样本依次替换两端。对独立边际逐次用平方收缩。于是

$$
 |\mathbb E_\nu[H-G]|\le 2 C^2\epsilon,\qquad
 \|G\|_2^2\le\|H\|_2^2.
$$

由 $\langle W,G\rangle=\mathbb E_\nu G$ 得

$$
 \|W-G\|_2^2\le\|W\|_2^2-\|H\|_2^2+4 C^2\epsilon .                \tag{2}
$$

先定带厚使 (1) 小，再定 $\epsilon$，最后取足够细的格距。对应 `Level`、`Channel`、`Pair`、`Vector`、`Wall`、`Annular`。相较[一次偏差路线](rigidity-kernel.md)，不需在固定噪声样本下证明端点独立，也不需对报告分箱。

## 跨层配对

给定误差 $\delta$，(2) 给出从某层起 $\|W_n-G_n\|_2^2\le\delta$。$G_n=g_n(s_n,t_n)$ 的函数可逐层变化，但共同上盖和连续模已固定。对任意 $n,m\to\infty$，

$$
                  \langle W_n-W_m,G_n\rangle\longrightarrow0.      \tag{3}
$$

把第二个内积中的 $g_n(s_n,t_n)$ 换成 $g_n(s_m,t_m)$，两份独立样本上由共同模和有界收敛控制。换完后两个内积分别等于以同一个 $g_n$ 在第 $n,m$ 层单份样本上的期望，这两项之差同样趋零。由平方展开

$$
 \|W_n-W_m\|_2^2
 \le 4\delta+2\langle W_n-W_m,G_n-G_m\rangle .
$$

先用 (3)，再送 $\delta\downarrow0$。同一连续模允许把 $G_n$ 中的 $s_n,t_n$ 换成极限磁窗而不影响误差上极限。各磁窗的物理闭包都在相应开域内，故由可测子空间闭性得到所述局部性。这里完全不要求 $g_n$ 收敛。对应 `Mixed`、`Cauchy`、`Localization`、`Local`。
