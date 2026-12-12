# 纯旁观的稀疏实验室角集合

Lacia，t16x。沿用[纯旁观稿 (1)–(4)](spectator.md)的全部候选输入，另用 07 [角频尾 (1)][angle]。这里的投影是实验室空间角 $J_{\rm lab}$ 的原列谱投影。与[移动平方根窗](parabola.md)的内部 $MS$ 投影不同。

## 结论

取任意变动集合 $A_i\subset\mathbb Z$，对某 $0\le d<1/2$ 有
$$
       \#(A_i\cap[m-R,m+R])\le C R^d
                 \qquad(m\in\mathbb Z,\ R\ge1).
$$
在 07 的能量紧超积中，$\mathcal P$ 是固定轴二次光荷 $Q$ 的谱紧空间，$\mathcal S_0$ 是局域网物理真空腿，$b$ 是总纵动量。则
$$
 \boxed{\qquad
       [\mathbf1_{J_{{\rm lab},i}\in A_i}]\,\xi=0
            \qquad(\xi\in\mathcal P\cap\mathcal S_0\cap\{b>0\}).
        \qquad}                                                     \tag{1}
$$
例如任一窗口宽度有固定上盖而中心任意移动，或间距至少几何增长的一列频率及其任意平移，都可取作 $A_i$。不要求这些投影保持局域网的真空中心支撑。

## 同一角集合上的连续模

在每条实际切线先限物理能量 $D_{\rm phys}\le D$，写 $E_D$ 为该投影。对 $g$ 的 Fourier 变换光滑紧支在非零频率，置 $A=E_D H_{n,g} E_D$，$P_m=\mathbf1_{J_{\rm lab}=m}$。由 07 角频尾，对每个 $\beta<1/4$ 有
$$
     \sum_m (1+|m-l|)^{2\beta}\|P_m A v_l\|^2
                         \le C_{D,g,\beta}\|v_l\|^2,\qquad
                               v_l=P_l v_l .                        \tag{2}
$$
确实法向平移窗的 Fourier 变换可在两份能带的法向转移上取一。取有限份开角小片分解，角频尾给 $\theta\mapsto U_\theta A U_\theta^* v_l$ 在整圆的 $\beta$ 阶 Sobolev 界。其第 $m-l$ 个 Fourier 系数就是 $P_m A v_l$。常数对 $l$ 一致。

令 $\eta=\sum_{l\in A_i}\eta_l$ 为任一相应角频支撑的向量。对 $d/2<\beta<1/4$，按 (2) 及 Cauchy 有
$$
 \begin{aligned}
 \sum_{\substack{l,m\in A_i\\R\le|l-m|<2R}}
                       |\langle\eta_m,A\eta_l\rangle|
 &\le \left(\sum_{l\in A_i}
       \sum_{R\le|l-m|<2R}\|P_m A\eta_l\|^2\right)^{1/2}
     \left(\sum_{m\in A_i} C(2R)^d\|\eta_m\|^2\right)^{1/2}\\
 &\le C' R^{d/2-\beta}\|\eta\|^2 .
 \end{aligned}                                                       \tag{3}
$$
二幂求和，故 $\langle\eta,U_\theta A U_\theta^*\eta\rangle$ 在单位球上有共同连续模。对一般 $g\in C_0(\mathbb R)$ 由一致范数逼近及共同能带界得同一结论，此时不索取 Hölder 阶数。

## 先取角平均

取 $\xi\in\mathcal S_0$，先截一个固定物理能带，得到 $\xi'=[\xi'_i]$，仍在 $\mathcal S_0$。令 $\eta_i=\mathbf1_{J_{{\rm lab},i}\in A_i}\xi'_i$。对 $g\in C_0$ 非负，
$$
 0\le\int\langle\eta_i,H_{n_\theta,g}\eta_i\rangle\,d\theta
       \le\int\langle\xi'_i,H_{n_\theta,g}\xi'_i\rangle\,d\theta .
$$
因整圆平均是正算子且与全部角投影对易。右边超极限为零，与纯旁观稿 (2) 的角平均应力真空比较完全相同，此处只用平均，无需 $\xi'_i$ 在一枚固定角频。由 (3) 的共同连续模，左边的被积量在每个固定角度均趋零。正性及有界 $b$ 带保证 $H_{n,g}[\eta_i]=0$。

若 $\xi$ 还满足 (1) 的条件，先在总 $b$ 的正紧段上，由纯旁观稿的去横窗论证有 $H_{n,g_R} b^{-1}\xi\to\xi$，故 $\langle[\eta_i],\xi\rangle=0$。撤物理能量上端得 (1)，再穷尽总 $b$ 的正紧段。这里没有在 $\xi'_i$ 上要求原先的 $Q$ 截断继续成立。

代入[远参考切片的真空分量](spectator.md#远参考单磁的剩余投影)，先投真空中心再在原列取 $A_i$ 的角投影，仍给零。次序尚未证明可交换。对含整段且段宽无界增长的集合，(3) 的指数条件不适用。

[angle]: ../../20261211-ising-c4-07-radial-comparison/massless/angle.md
