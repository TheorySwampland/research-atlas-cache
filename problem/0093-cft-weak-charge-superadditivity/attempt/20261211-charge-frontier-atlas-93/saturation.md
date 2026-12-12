# 谱刚性只需短时间的领先系数

这里将[谱刚性](rigidity.md)和[无散流证明](curl.md)中对角有限差有界的要求进一步放宽。仍沿 $E\le\mu q$ 的假想基态序列，保留[两粒子权](residue.md)、[空间流](curl.md)的其余输入。设 $W^F(a)=\limsup_q W_q^F(a)$ 在充分小的固定 $a>0$ 时有限。只假设
$$
\limsup_{a\downarrow0} a W^F(a)\le \frac\pi4 .
\tag{1}
$$
则纵向、横向的全部正频率密度谱仍为 [二次模型](fluctuation.md)的两个频率和对应的矩阵权。这里**没有**假定常数阶的号或有界性。单独的 (1) 也**不能**证明能量截距为正。

## 次线性的剩余质量

对[密度比较](window.md)中的两对数据定义
$$
B_\tau(S)=\sum_{\ell\ge1}2j\int_{\omega+j\le S}
|D_\tau U|^2d\alpha .
$$
纵向取 $\tau=0$，横向可取 $0$ 或 $t$。取任意共同有限带极限 $N$，用 $N_{\rm mod}$ 记[两粒子证明](residue.md)保留的实际正交分量，$\mathcal R=N-N_{\rm mod}\ge0$。这里暂不要求 $\mathcal R$ 有限。

先在两块的比较中都取 $\tau=0$。在 $\omega+j\le 1/a$ 的区域，[一致尾界](window.md)还可保留 $c|D_0 U|^2$。中心带的 Young 不等式留下正平方的固定部分，其余部分 $F_a(w_\sigma)$ 有绝对正下界，且远离中心时 $|D_0 U|^2$ 足以吸收被减的 $\omega |u|^2/(2j)$。有限个小 $j$ 的有界区间可单独损失有限常数，大 $\omega$ 也有相同吸收。故
$$
c B_0(1/a)+\tfrac12\mathcal R([0,1/a])
\le W^F(a)-\sum_{\ell\ge0} F_a(2j)+O(1).
\tag{2}
$$
这里 $B_0$ 可取纵横之和，零层只损失常数。由中点和或积分比较，$a\sum F_a(2j)\to\pi/4$。于是
$$
B_0(S)=o(S),\qquad \mathcal R([0,S])=o(S).
\tag{3}
$$
对横向还有 $B_t(S)=o(S)$。事实上 $\|\sqrt{M_0}-\sqrt{M_t}\|\le C/j$，而 $\omega\le2j$ 区域内 $\sum 2j\,j^{-2}\int|U|^2<\infty$。在 $\omega\ge j/2$ 直接用第一矩，在 $\omega<j/2$ 用固定 $F_a$ 可积及 $k_++k_-\ge|D_0 U|^2/2$。当 $\omega>2j$ 可直接用 $|D_t U|\le C|D_0 U|$。

## 残差的低角层比较

沿用[残差式 (4)](rigidity.md)，记对应滤波矩阵为 $G_{ab,\ell}(T)$。不把 $\omega$ 上的快降提前估掉。对在北极消失至 $m$ 阶的截断角测试，逐层的 $j_k T^{m+2}(1+j_k T)^{-N}$ 界和
$$
|r_a|\le C j_k^{h_a}(\omega+j_k)|D_\tau U|
$$
给出非零层的总上界
$$
C T^{m-1-h_a-h_b}
\int (1+Ts)^{-N'}dB_\tau(s).
$$
这里 $h_u=0,h_p=1$，$N'$ 可任取充分大。由 (3) 积分为 $o(1/T)$。零层仍按单独的第三矩处理。于是对 $uu$ 用 $P_\ell-1$，对 $up,pp$ 均用 $P_\ell-1-\lambda(P_1-1)/2$，得到
$$
G_{uu,\ell}=G_{uu,0}+o(1),\qquad
G_{up,\ell}=\tfrac{\lambda}2G_{up,1}+o(1),\qquad
G_{pp,\ell}=\tfrac{\lambda}2G_{pp,1}+o(1).
\tag{4}
$$

纵向在第一角层精确有 $r_u+r_p=0$，故若 $A(T)=G_{uu,1}$，则 $G_{up,1}=-A(T)$、$G_{pp,1}=A(T)$。在任意固定 $\lambda>2$ 上对向量 $(1,1)$ 用正性，
$$
0\le (1-\lambda/2)A(T)+o(1).
$$
这就迫使 $A(T)\to0$。由 (4) 与 Fatou 得全纵向残差为零。横向同样由零层得 $r_u=0$。

## 横向第一矩和空间流

横向相位动量的第一矩仍为 $\kappa\lambda$。在 $j\in[J,2J]$ 中，由 $B_0(7J)=o(J)$ 可选一层使
$$
\int_{\omega\le4J}2\omega |D_0 U|^2d\alpha=o(1).
$$
这是因为 $2\omega\le Cj$，层数为 $J$ 阶。为排除该层形状第一矩有质量逃到 $\omega>4J$，注意 $\sqrt{M_0}$ 的两个本征值为 $j\pm1/2$，故在所保留带内 $\int (\omega/j-1)^2 d\nu_u=o(1)$，其中 $d\nu_u=2\omega|u|^2d\alpha$。带外 $\omega/j\ge2$，而整个 $\int(\omega/j)^2 d\nu_u\le1+O(1/j^2)$。故带外质量趋零。

再将 $U$ 分解到 $\sqrt{M_0}$ 的两个正交本征空间。在每一空间内 $|u|^2-|b|^2$ 至多为 $O(1/j)|U|^2$，交叉项至多为 $C |D_0 U||U|$，因为两个本征值相差一。以第一矩积分并用 Cauchy，所保留的 $b$ 第一矩质量也趋于一。由于 $\kappa\le1$ 且与层无关，所以 $\kappa=1$。

在[无散流证明](curl.md)中，剩余向量 $Z$ 只按有限带定义。该文式 (4) 的求和部分可用
$$
C_N\int s^3(1+Ts)^{-N}d\mathcal R(s)
=o(T^{-4})
$$
控制，输入能量的半单位平移可吸收进常数及有界区间。依然有每个固定层的旋度滤波矩趋零。对最后的向量场 $W$，只剩梯度部分，比较第一梯度谐波与 Killing 场时，界改为 $C T\int(1+Ts)^{-N}dB_t(s)=o(1)$。由 (4) 得所有 $r_p$ 也为零。于是固定层的两极点和归一化均已确定。

## 与常数项的区别

在上述条件下，全部非零层的 $N_{\rm mod}$ 就是[振子正谱](spectrum.md)的测度，零层的式 (6) 见[后裔投影的再推导](residue.md)。同样用该文频率偏差的 $O(1/\ell)$ 界和 $|F_a'(w)|\le C a(1+aw)^{-2}$，滤波换到中心只产生 $o(1)$。故
$$
\liminf_{a\downarrow0}\left[W^F(a)-\sum_{\ell\ge0}F_a(2j)\right]
\ge C(t)-t C'(t)>0 .
$$
严格性也可只用形状零层的 $(1-\mu)^2/(4\mu)>0$，其余层由[非负激发能](spectrum.md)给非负数。若另有此有限差的非正上界，或按[密度比较式 (10)](window.md)有严格的匹配余量，即得矛盾。领先系数本身不能决定这个有限差。
