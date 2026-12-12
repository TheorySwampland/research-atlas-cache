# 加权热算子的单倍率判据

采用[振子 (1)–(4)](confined.md)、02 [带权热核 (2)][heat]及[质量余弦有限传播][finite]的候选输入。与 03 [临界加权热核 (1)–(3)][analytic]的区别是两端的长度指数均取临界值的一半，实正热时保持原值。下文一直使用固定的一族实际切线，要求换单位时仍在该族内。可只在翻号奇空间使用。

## 磁方向

写 $H=M^2$，$0<t\le r$，定义
$$
 \begin{aligned}
   T_{t,r}&= e^{t^2\kappa/2}
                    e^{-(t^{-2}-r^{-2})H/4}e^{-r^2\kappa/2},\\
   L_{t,r}&=\frac{\|W_r\|}{\|W_t\|}\,T_{t,r},\quad
   W_t=e^{t^2\kappa/2}J[e^{-m^2/(4t^2)}],\quad e_t=W_t/\|W_t\|.
 \end{aligned}
$$
每个算子都在同一条切线 $X$ 上使用。由带权热核，$T_{t,r}$ 是处处有定义的收缩。确实对于热时 $u=(t^{-2}-r^{-2})/4$，左权 $\lambda=t^2/2$ 所需右衰减为 $\lambda/(1-4u\lambda)=t^2r^2/(t^2+r^2)\le r^2/2$。直接消去中间权得
$$
      T_{t,s} T_{s,r}=T_{t,r},\quad T_{t,r}W_r=W_t,\quad
      L_{t,s} L_{s,r}=L_{t,r},\quad L_{t,r}e_r=e_t
                       \qquad (t\le s\le r).                         \tag{1}
$$
列向量在中间无界权的域内，故消去合法。用 $X^{[r]}$ 换单位后，算子只依赖 $t/r$ 和新切线，磁波的整体倍数在 $L$ 的定义中抵消。

## 两个上盖等价

令 $S_X(t,r)=\|\mathbf1_{\Lambda\le1/r}\mathbf1_{M\le t}\|$，则有
$$
 \boxed{\qquad
     \sup_{X,\ 0<t\le r}
            \frac{m_X(r)}{m_X(t)} S_X(t,r)<\infty
       \quad\Longleftrightarrow\quad
     \sup_{X,\ 0<t\le r}\|L_{t,r}\|<\infty .
       \qquad}                                                      \tag{2}
$$
特别可在右侧只查一根固定的等比格 $r/t=A^n$，$A>1$。剩余的倍率在 $[1,A]$ 内，由 $T$ 的收缩性和[磁波倍率](confined.md#两种权)给共同界。这一步仍须允许格点起始单位变化。

先取 $\xi$ 支在 $\Lambda\le1/r$，将 $T_{t,r}$ 用在 $e^{r^2\kappa/2}\xi$，左权至少为一，热乘子在 $M\le t$ 至少为 $e^{-1/4}$。由此
$$
                   S_X(t,r)\le e^{3/4}\|T_{t,r}\| .
$$
反向须给增长的左权留余量。设 (2) 左侧上确界为 $K$。只需处理 $\alpha=t/r\le1/8$。将右端向量按 $j\le r\Lambda<j+1$ 分带，左端按 $l\le t\Lambda<l+1$ 分带，记投影 $E_j,P_l$，其中 $j,l=0,1,\ldots$。置
$$
                     d=(l-\alpha(j+1))_+ .
$$
有对任意整数 $N>1$ 的估计
$$
       \|P_l e^{-uH} E_j\|
         \le C_N e^{-3d^2/4}
                \|(1+M^2/t^2)^{-N/2} E_j\| .                        \tag{3}
$$
确实 $e^{-uH}$ 是 $\cos(vM/t)$ 对密度
$(\pi(1-\alpha^2))^{-1/2} e^{-v^2/(1-\alpha^2)}$ 的积分。两投影间在 $|v|<d$ 为零，由长度上的有限传播。$d>2$ 时把密度乘实偶光滑窗，在 $|v|\ge d$ 取一、$|v|\le d-1$ 取零，各固定阶导数有共同上界。新密度及其前 $N$ 阶导数的一次范数至多 $C_N e^{-3d^2/4}$，因 $e^{-(d-1)^2}$ 留有严格二次余量。$d\le2$ 不改密度即可。分部积分给 (3)，没有用半波的有限传播。

由 (2) 左侧与磁质量的滑动幂，
$$
       \|(1+M^2/t^2)^{-N/2} E_j\|
         \le C_N(1+K)(1+j)^{\delta_+}\frac{m_X(t)}{m_X(r)} .
$$
事实上先用 $\Lambda\le (j+1)/r$，若 $t\le r/(j+1)$ 就在质量上按[负权稿末段的分带](confined.md#负权和反向积分)求和；其余时由 $m_X(t)/m_X(r)\ge c(t/r)^{\delta_+}$ 足够。再乘两端指数权。因为
$$
       \frac{(l+1)^2}{2}-\frac{j^2}{2}
                        -\frac34(l-\alpha(j+1))_+^2
                            \le C-c(l^2+j^2),
$$
各段算子范数可绝对相加。例如可用 $(l-b)_+^2\ge(4/5)l^2-4b^2$。这证 (2)。

## 一次倍率足够的情形

记 $\Pi_t=|e_t\rangle\langle e_t|$，在 $e_r^\perp\to e_t^\perp$ 上写
$$
                 B_{t,r}=(1-\Pi_t)L_{t,r}|_{e_r^\perp}.
$$
若存在固定 $A>1$ 满足
$$
 \boxed{\qquad
           \sup_X\|B_{1/A,1}\|<1,
       \qquad}                                                      \tag{4}
$$
则 (2) 成立。这个测试不要求每个瞬时振子的正交补下界高于滑动上幂。检验的只是一份两端都扣去磁方向的正时间算子。

确实 (1) 使 $B_{t,s}B_{s,r}=B_{t,r}$。一格写成
$$
            L_{s/A,s}=\begin{pmatrix}1&f_s\\0&B_{s/A,s}\end{pmatrix}
$$
时，上行泛函 $f_s$ 在所有切线及单位上共同有界，因 $T$ 收缩且格比固定。若 (4) 的上界为 $\rho<1$，则 $n$ 格乘积的右上项范数至多 $(\sup\|f_s\|)\sum_{j<n}\rho^j$，右下项至多 $\rho^n$。这给 (2)，还给某个 $\nu>0$ 的一致上盖
$$
        \|(1-\Pi_t)L_{t,r}\|\le C(t/r)^\nu .
                                                                    \tag{5}
$$
若把 (4) 放宽为 $\le1$，则同法得至多 $C(1+\log(r/t))$。更一般地，若对一列 $A_j\to\infty$ 有
$\log^+\sup_X\|B_{1/A_j,1}\|=o(\log A_j)$，仍得到每个 $\epsilon>0$ 的 $C_\epsilon(r/t)^\epsilon$ 上盖。取一枚固定的 $A_j$ 使该格的增长不超过 $A_j^{\epsilon/2}$，再求有限几何和即可。

## 若商上严格收缩

(4) 还给一族有界的对偶磁方向。沿 $t\downarrow0$ 有算子范数估计
$$
 \boxed{\begin{aligned}
          &p_r=\lim_{t\downarrow0}L_{t,r}^*e_t,\qquad
                 \|p_r\|\le C,\quad \langle p_r,e_r\rangle=1,\\
          &L_{s,r}^*p_s=p_r,\qquad
                 \|L_{t,r}-|e_t\rangle\langle p_r|\|
                                   \le C(t/r)^\nu .
 \end{aligned}}                                                      \tag{6}
$$
这是因为对 $t'<t$，$L_{t',t}^*e_{t'}-e_t\perp e_t$ 且范数共同有界。再作用 $L_{t,r}^*$ 由 (5) 得 Cauchy 估计。(6) 的后两项分别来自 (1) 和 (5)。

这里的 $p_r$ 可用纯磁腿强逼近。任取固定 $a>0$，令
$$
           z_t=e^{-t^2\kappa/2}J[e^{-a m^2/t^2}],\qquad
           c_t=\langle z_t,e_t\rangle\asymp m_X(t)>0 .
$$
由 (6)，一致有
$$
 \left\|p_r-
 \frac{\|W_r\|\,e^{-r^2\kappa/2}
         J\big[\exp(-((a+1/4)t^{-2}-r^{-2}/4)m^2)\big]}
        {\int \exp(-(a+1/4)m^2/t^2)\,d\rho_X(m)}
           \right\|\le C_a(t/r)^\nu .                              \tag{7}
$$
确实 $z_t/c_t$ 范数有共同上界，把它代入 (6) 的伴随即得。由 $e^{t^2\kappa/2}z_t$ 的定义域及 $J$ 与质量的交织，中间两枚相反权严格消去。(7) 是强逼近，图中的负权仍然存在，不把 $p_r$ 与 $e_r$ 等同。

**边界。** 没有证明 (4) 或 (2) 的任一边。即使有 (4)，(6) 的第一方向是带正权的磁波，第二方向仍可能与之不同。该差异正是不能直接套用[两磁波判据 (1)](pair.md)的原因。

[heat]: ../../20261211-ising-c4-02-entropy/heat.md
[finite]: ../../20261211-ising-c4-02-entropy/loss/threshold.md#热核给内部测试
[analytic]: ../../20261211-ising-c4-03-even-channel/balance/analytic.md
