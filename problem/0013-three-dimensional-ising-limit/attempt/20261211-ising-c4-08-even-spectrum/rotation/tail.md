# 高质量端必须付出的自旋尾

本端 ising-c2-08，Lacia。取[换轴主项 (1)–(5)](../crest/phase.md)与[三阶矩 (1)](../crest/moment.md)的全部候选前提，有限剪切谱的不变概率，$d\ne0$，$Cd=0,\ Cv_1\in L^2$，将应力和 $d$ 一同归一至 $\|d\|=1$。在[旧的半阶角稿](../helicity/spin.md#由第三矩升至第四矩)中，曾用剩余项的平方尾 $O(1/R)$ 得到四阶位置矩，再在辅助径向分离条件下排除。这里不假设径向分离。以下第二步只另需一个带号消去式，且只在已恢复二阶自旋矩后使用。

## 一次积分的正号

沿用[主项稿](../crest/phase.md)的记号。$m$ 是质量，$S$ 为自旋，$e$ 为三半阶通道的单位重数向量，$a_j=\|\Pi_j e\|^2$。$X=|y|$ 是按角边缘律读出的位置模，$\mathbb E X^2=1$。置
$$
 \begin{gathered}
 H=1+m^2,\quad N=N_1,\quad U=R_1N,\qquad E=HU-e,\quad
    \theta_m=2\arctan(1/m),\quad A_m=(e^{i\theta_m S}-I)e,\\
 D_m=\tfrac12\|A_m\|^2,\qquad n(m)=\langle e,N(m)\rangle,\quad
 F(m)=H n(m)-1,\qquad
   C_R=\int_R^\infty\|E(m)\|^2dm,\quad L_R=\int_R^\infty D_m\,dm .
 \end{gathered}
$$
这里 $C_R$ 表尾积分，裸 $C$ 为联络。$E$ 是 $2iCv_1$ 的质量像。对 $R\ge1$，有
$$
 \boxed{\begin{gathered}
   B_R:=\int_R^\infty F(m)\,dm
       =\int_R^\infty n(m)dm+\mathbb E[X^3 H_*(R/X)]>0,\\
    (B_R+L_R)^2\le 2L_R C_R,\qquad
     C_R\ge 2B_R,\qquad L_R\le 2 C_R,\\
    R B_R\ \longrightarrow\ 1+\tfrac13\mathbb E X^4,\qquad
    R L_R\ \longrightarrow\ 2\sum_j j^2 a_j .
 \end{gathered}}                                                     \tag{1}
$$
末行在扩充正半轴取值。此处 $H_*(u)=u/2-(u^2-1)\log((u+1)/|u-1|)/4$，零位置的贡献取零。

确实 $R_1e=e^{i\theta_m S}e$，$\langle e,E\rangle=0$ 逐质量成立。因此
$$
                  F+D_m=\langle A_m,E(m)\rangle .                  \tag{2}
$$
三阶矩稿给 $\sum |j|a_j<\infty$，所以 $A_m\in L^2(dm)$，$F$ 绝对可积。由[主项稿 (3)](../crest/phase.md#真长度投影和自旋方向)及 $\mathbb E X^3<\infty$，$\int_0^R(m^2 n-1)=-\mathbb E[X^3H_*(R/X)]\to0$。故得 (1) 首式。积分 (2) 后用 Cauchy 即得中间一行，$C_R\ge2B_R$ 用 $(B_R+L_R)^2\ge4B_R L_R$，而 $L_R=0$ 会与 $B_R>0$ 冲突。

最后 $uH_*(u)$ 有界且在无穷趋于 $1/3$。对每个 $X>0$，
$$
   R\int_R^\infty \frac X{2m}\log\frac{m+X}{|m-X|}\,dm
    =X^2 \left[\frac{R}{X}\int_{R/X}^\infty
                  \frac1{2u}\log\frac{u+1}{|u-1|}\,du\right].
$$
方括号在正轴有界，无穷趋于一。故 $R\int_R^\infty n\to1$。对 $R L_R$ 按自旋逐行，$m^2(1-\cos(j\theta_m))\le2j^2$ 且在无穷趋于 $2j^2$，再用 $R\int_R^\infty m^{-2}dm=1$。有限情形用支配收敛，无穷情形用 Fatou 即得 (1)。

**直接推论。** 若 $\liminf_{R\to\infty}R C_R<\infty$，则同时有 $\mathbb E X^4<\infty$ 与 $e\in\operatorname{Dom}S$。以上未用带号自旋消去。

## 去掉相位的一次项

本节另用[真长度截断 (2)](../pencil/shift.md)及其候选输入，所需内容只有
$$
   \text{若 }e\in\operatorname{Dom}S,\quad
                   \langle Se,E(m)\rangle=0\quad\text{几乎处处}.     \tag{3}
$$
若先有质量开轴上的分布等式即已足够。这一式不同于 $\langle e,E\rangle=0$，两者都需要。则
$$
 \boxed{\begin{gathered}
       \lim_{R\to\infty} R C_R=\infty,\qquad
           \sup_{t\ge1}t^3\sum_{|j|>t}a_j=\infty .\\
       e\in\operatorname{Dom} S\quad\Longrightarrow\quad
       K_R:=R^{-1}\!\sum_{|j|\le R} j^4 a_j+
                    R\!\sum_{|j|>R} j^2 a_j\ \longrightarrow\infty .
 \end{gathered}}                                                     \tag{4}
$$
因而甚至沿一列无界质量尺度，剩余项的平方尾也不能是 $O(1/R)$。角向上被排除的是三阶弱尾界。三阶位置矩仍为有限。

先设 $e\in\operatorname{Dom}S$。由 (3)，在 (2) 中可将 $A_m$ 换成 $A_m-i\theta_m S e$。用 $|e^{ix}-1-ix|\le C\min(|x|,|x|^2)$，对 $|j|\le R$ 积分四次幂，其余积分二次幂，得到
$$
 \begin{aligned}
       \int_R^\infty\|A_m-i\theta_m Se\|^2dm&\le c_1 R^{-2} K_R,\\
           (R B_R+R L_R)^2&\le c_1 K_R C_R .                       \tag{5}
 \end{aligned}
$$
左边下极限严格为正，且 $C_R\to0$，故 $K_R\to\infty$。同时 $K_R/R\to0$，因为 $\sum j^2a_j<\infty$，对每个固定 $j$ 的系数趋零。于是 $R C_R\to\infty$。若 $e\notin\operatorname{Dom}S$，从 (1) 即得后一结论。最后若存在 $c_2$ 使 $\sum_{|j|>t}a_j\le c_2 t^{-3}$，按二幂带求和给 $\sum_{|j|\le R}j^4 a_j=O(R)$ 及 $\sum_{|j|>R}j^2a_j=O(1/R)$。这既保证 $e\in\operatorname{Dom}S$ 又违反 (5)，故得 (4)。

## 等价的长度波表述

令 $P=ee^*$，$Y=\kappa Z_1$。由 [02 换轴式 (3)](../../20261211-ising-c4-02-entropy/balance/vector.md)
$$
       E=H(I-P)Y/2+(I-P)(v_1-2v'_1).
$$
末项由有界剪切标签的有理函数给出，在 $m>R$ 上的平方积分是 $O(1/R)$。因此 (4) 等价地迫使
$$
                 R\int_R^\infty m^4\|(I-P)Y(m)\|^2dm
                                   \ \longrightarrow\infty .       \tag{6}
$$
更准确地，两份尾范数先乘 $\sqrt R$ 后相差有界，其中第二份另取系数 $1/2$。$H-m^2=1$ 的误差可由 $H(I-P)Y\in L^2$ 控制。此处只将 (4) 的第一条极限改写为 (6)。

这些都是 $d\ne0$ 分支的必要条件。没有证明物理剪切波必须满足相反上界。

**可省去的域前提。** 若仅讨论 (6)，则在 $Cd=0$ 情形连 $Cv_1\in L^2$ 也无需预设。若 (6) 失败，必有某个 $R$ 后的积分有限。结合小质量段上 $\kappa Z_1\in L^2$ 和换轴公式在 $P$ 上的精确消去，得 $E\in L^2$。由[质量差 (3)–(4)](../residue/phase.md)的正长度式，$E=2iCv_1$ 于型配对，因此又落入本文已排除的情形。若积分无穷，(6) 按扩充实数理解。
