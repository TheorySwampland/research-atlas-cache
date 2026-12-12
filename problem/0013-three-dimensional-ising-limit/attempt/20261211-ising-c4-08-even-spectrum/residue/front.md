# 复磁预解波的固定宽度首项

本端 ising-c2-08，Lacia。沿用[能量核 (1)–(6)](energy.md)及其全部候选上游，特别用奇空间真实长度的二重对易子等号。本页把[扩大窗首项 (1)](arrival.md#结论)改为**平移的固定宽度窗**。不另加尺度律、有限模能或伸缩不变概率。

## 结论

取 $\Re p,\Re q>0$，仍以 $U_p=J_X[(m^2+p^2)^{-1}]$，$W_p=e^{p\Lambda} U_p$，
$b(p)=\sqrt{\pi/2}\,p^{-3/2}a(\log p+i\pi/2)$。对实轴上任意有界、紧支、除 Lebesgue 零集外连续的 $F$，
$$
     \boxed{\quad
       \lim_{R\to\infty}
          \langle W_p,F(\Lambda-R)W_q\rangle
           =\langle b(p),b(q)\rangle\int_{\mathbb R}F(l)\,dl .
     \quad}                                                          \tag{1}
$$
收敛在参数紧段局部一致，允许对 $\bar p,q$ 求任意固定阶导数。特别有
$$
     \boxed{\quad
       \lim_{R\to\infty}
        e^{(\bar p+q)R}\langle U_p,\mathbf1_{\Lambda>R} U_q\rangle
                  =\frac{\langle b(p),b(q)\rangle}{\bar p+q}.
     \quad}                                                          \tag{2}
$$
对实 $p>0$，右端对角值为 $\pi\|a(\log p+i\pi/2)\|^2/(4p^4)$。这是一条切线上未经中心平均的实数极限，在该处标准磁向量为零时也成立。

## 只对一槽截断

记 $\gamma_z=\lim_{L\to\infty} M\eta_L W_z$ 为能量核中的第一分量。对固定实光滑紧支长度函数 $\zeta$，用
$$
       X_\zeta=\langle M\zeta W_p,\gamma_q\rangle,\qquad
       Y_\zeta=\langle\gamma_p,M\zeta W_q\rangle .
$$
与能量核稿一样，$C=[H,\Lambda]$ 是型，$S(q)=\int (m^2+q^2)^{-1}d\rho_X$，$D_{pq}=\langle P_0 U_p,P_0 U_q\rangle$。有
$$
 \begin{aligned}
    X_\zeta-q C(\zeta W_p,W_q)&=\zeta(0)\{S(\bar p)-q^2D_{pq}\},\\
    Y_\zeta+\bar p C(W_p,\zeta W_q)&=\zeta(0)\{S(q)-\bar p^2D_{pq}\}.
 \end{aligned}
$$
确实在第一式取 $e^{\bar q\Lambda}\zeta W_p$ 测试 $(H+q^2)U_q=\mathsf x$，用紧带指数共轭。无截断的 $W_q$ 在 $C$ 中可乘任一在 $\zeta$ 支撑邻域为一的大截断，因能量型在隔带间为零。第二式交换后共轭。由 $[\zeta,[H,\Lambda]]=2\zeta'(1-P_0)$ 得
$$
  \begin{aligned}
      \bar p X_\zeta+qY_\zeta
       ={}&\zeta(0)\{\bar p S(\bar p)+q S(q)
                             -\bar p q(\bar p+q)D_{pq}\}\\
         &+2\bar p q\langle W_p,\zeta'(1-P_0)W_q\rangle .
  \end{aligned}                                                       \tag{3}
$$
如果两槽同时用固定宽度的同一个截断，能量中会多出截面导数平方，通常不小。(3) 避免这一项。

## 平移的导数窗

先取 $F\in C_c^\infty(\mathbb R)$ 实值，$c=\int F$，令
$$
               \zeta_R(\lambda)=\int_{\lambda-R}^\infty F(l)\,dl .
$$
在 $\lambda\ge0$ 上 $\zeta_R$ 光滑紧支，大 $R$ 时近零恒为 $c$。则
$$
     X_{\zeta_R},\,Y_{\zeta_R}
                         \longrightarrow c\langle\gamma_p,\gamma_q\rangle .
                                                                    \tag{4}
$$
先证 $\|M\zeta_R W_p\|$ 一致有界。在[能量核 (5)](energy.md#截断等式)取 $\zeta=\zeta_R$，$q=p$。由[单位带上盖 (6)](arrival.md#余弦尾和解析族)，$\|\zeta_R' W_p\|$ 和 $\langle W_p,|\zeta_R\zeta_R'|W_p\rangle$ 均一致有界。在一次交换子项以 $\eta_{2R}W_p$ 作较大截断，其质量范数已知一致有界。按能量核 (6) 有 $\|M\zeta_R W_p\|^2\le C_p(1+\|M\zeta_R W_p\|)$，即得所需。随后把 $X_{\zeta_R}$ 中的 $\gamma_q$ 按普通范数换成 $M\eta_L W_q$，误差在 $R$ 一致趋零。固定 $L$ 后取 $R$ 充分大，$\zeta_R$ 在 $\eta_L$ 支撑邻域上恒为 $c$，由隔带为零，配对就等于 $c\langle\gamma_p,M\eta_L W_q\rangle$。令 $L\to\infty$ 得 (4)，另一槽同理。

将 (4) 代入 (3)，再用[完整能量核 (1)](energy.md#结论)消去 $\gamma$ 及 $D_{pq}$，注意 $\zeta_R'=-F(\lambda-R)$，得 (1) 的光滑窗版本。零长度校正恰好抵消。

## 尖窗和参数导数

对角测度平移后的紧段质量由单位带上盖一致控制，光滑窗收敛给局部弱收敛，极限是 Lebesgue 测度乘常数。先极化非负测度，再用极限零集上的有界收敛准则，即得所述有界窗。固定窗的配对关于 $\bar p,q$ 全纯，且由单位带上盖局部一致有界，因此结论对参数紧段一致并可求导。取 $F(l)=\mathbf1_{l>0}e^{-(\bar p+q)l}$，单位带上盖使大端绝对可和，在紧参数段保持一致，得 (2)。
