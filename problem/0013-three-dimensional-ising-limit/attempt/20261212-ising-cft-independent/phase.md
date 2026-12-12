# 原磁切线决定降温正相的范围

采用[磁压 (1)–(2)](magnetic.md)、[正相截断和 (1)](plateau.md)及各自输入。$t>0$ 降温，$s$ 为磁场，仍用同一条实际原格列。定义
$$
       M_X(t)=m_X(t,0+),\qquad
       \mathbb P_X^{t,+}=\lim_{s\downarrow0}\mathbb P_X^{t,s}.
$$
两者对所有 $t>0$ 存在，$0<M_X(t)<\infty$。$M_X$ 非减且右连续，只有至多可数个跳点。在任一连续点有
$$
 \boxed{\quad
   u_R M^+(\beta_R(t))\longrightarrow M_X(t),\qquad
   X_R\ {\buildrel +\over\Longrightarrow}\ \mathbb P_X^{t,+},
       \qquad X_R\ {\buildrel {\rm f}\over\Longrightarrow}\
                    \tfrac12(\mathbb P_X^{t,+}+\mathbb P_X^{t,-}) .
           \quad}
 \tag{1}
$$
$+$ 表示先取无限格正相，$\rm f$ 为零场自由态，$-$ 为全场反号。均含 $\mathcal S'$ 弱收敛及全部混合矩。允许任意 $t_R\to t$。正相亦允许同时 $s_R\ge0,\ s_R\to0$。若同一原磁切线满足 D，则 (1) 对**每个** $t>0$ 成立。

本页先保留可能跳点。[后续证明 (1)](selection.md)在另用薄膜等输入后将全部跳点排除。

## 选相与次序

正场间的单调耦合先在有限正边界图上作，再耗尽。取 $s_1\ge s_2\ge0$，对任意紧支连续 $f$，所得耦合满足
$$
 \mathbb E|X_{R,s_1}(f)-X_{R,s_2}(f)|
          \le [m_R(t,s_1)-m_R(t,s_2)]R^{-3}\sum_i |f(i/R)|.
 \tag{2}
$$
对 $s_i>0$ 送格距极限。非负磁化有界且单调，故 $M_X$ 存在，用 (2) 及[小盒矩上盖](magnetic.md#小盒与边界费用)得到趋零磁场的场律及全部矩。由[冷相 (1)](cold.md)在每个正紧段上 $M_X$ 有固定正下界。由正场 GKS，$m_X(t,s)$ 随 $t$ 非减；$M_X$ 是连续函数的下确界，故右连续。

再令 $I$ 为任意降温正紧段。由[温度平均 (1)](plateau.md)，
$$
   \int_I |m_R(t,0)-M_X(t)|\,dt \ \longrightarrow\ 0 .
 \tag{3}
$$
确实中间插入 $m_R(t,s)$ 和 $m_X(t,s)$，先固定 $s>0$ 送 $R$，后送 $s$。格上的 $m_R(t,0)$ 随 $t$ 非减，所以任意 $t_R\to t$ 有
$$
      M_X(t-)\le\liminf_R m_R(t_R,0)\le
           \limsup_R m_R(t_R,0)\le M_X(t).
$$
在连续点由此得第一式。再在 (2) 中先取固定正 $s_1$，送 $R$ 后令 $s_1\downarrow0$，得正相和同时小正场的收敛。零场自由态在每个固定格距下是正负相等权混合，由[Raoufi 的不变态定理](https://arxiv.org/abs/1710.07608)应用于三维单位最近邻，再用自由态的翻号对称性。故得末式。未把这个定理直接用在连续场上。

## 两支在无穷远可分

取非负光滑紧支概率窗 $\psi$，$\psi_L(x)=L^{-3}\psi(x/L)$。极限场记为 $Y$。对每个 $t>0$，
$$
     Y(\psi_L)\to\pm M_X(t)\quad\text{在 }\mathbb P_X^{t,\pm}
                          \text{ 下分别按 }L^2\text{ 收敛}.
 \tag{4}
$$
在固定 $s>0$ 时，格上正场截断和 $\sum_y \langle\sigma_x;\sigma_y\rangle$ 至多为 $\langle\sigma_x\rangle/h_R(s)$。先在有限盒用 GHS 沿共同正源，保留任意有限部分，再耗尽。故 $Y(\psi_L)$ 在 $\mathbb P_X^{t,s}$ 下方差至多 $C m_X(t,s)/(s L^3)$。用 (2) 控制一阶绝对误差，与 $L$ 无关。先取 $L\to\infty$ 再送 $s\downarrow0$ 即得一阶收敛。单位盒四阶矩和 Minkowski 给均匀四阶上盖，从而得 (4)。取一列 $L$ 使两支均几乎处处收敛，故两律互奇异。对原 $X$ 无需假定 D。跳点处此段只陈述先取正场连续极限、后取零磁场的两支。

## 同一尺度变换

取[尺度单位 (5)](limit.md)，用 $\ell>0$ 表示伸缩比。把热强度和正场强度分别改为
$$
         t'=t\,\ell^3/L_X(\ell),\qquad
         s'=s\,\ell^3/c_X(\ell) .
$$
与[升温换尺 (6)](limit.md)一样，在同一张格上先用正外场和收敛参数，得到
$$
 \begin{aligned}
      P_{X^{[\ell]}}(t',s')&=\ell^3 P_X(t,s),\\
      m_{X^{[\ell]}}(t',s')&=c_X(\ell)m_X(t,s),\\
      Y'\ {\rm law}&= {\rm law}\big(c_X(\ell)Y(\ell\cdot)\big).
 \end{aligned}
 \tag{5}
$$
末式按两边各自正场律取 $Y',Y$。令 $s\downarrow0$，后两式对 $M_X$ 和正支成立。若满足 D，记 $y_t=3-\Delta_\varepsilon$，$y_h=3-\Delta_\sigma$，则
$$
       M_X(t)=t^{\Delta_\sigma/y_t} M_X(1),\qquad
       P_X(t,s)=t^{3/y_t}P_X(1,s t^{-y_h/y_t}).
 \tag{6}
$$
故无例外温度。并且[无序侧质量及磁化率 (7)](limit.md)和这里的正相来自**同一** $X$，同等绝对热参数下 $M_X(t)^2/(\chi_X(t)m_X^{\rm hot}(t)^3)$ 与 $t$ 无关。$m_X^{\rm hot}$ 指升温侧的质量，不是本页正场磁化。换用原格可比单位时，(1) 首式须按所取单位改变，相同的格距列与题面纯幂单位仍需区分。
