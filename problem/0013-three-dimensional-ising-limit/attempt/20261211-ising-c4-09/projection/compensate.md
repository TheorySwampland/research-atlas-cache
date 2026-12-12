# 在远处补回固定增量，得到同一个权比

Lacia，ising-max-09。候选。接[局部极值 (1)–(5)](localprice.md)。下面只需这一页 (2)–(4) 和 $|m|=\infty$。使用 04 [远标极限 (1)–(4)](../../20261211-scale-information/contact/infinity.md)、[稀薄截断 (2)–(4)](../../20261211-scale-information/contact/taper.md)关于相对误差的量词（452ce194），及[跨圈因子 (1)](../../20261211-scale-information/contact/route.md)（18426027）。这里没有假设原窗的一阶标记质量在所选局部盒不消失。

## 结论

用上页的场对 $Z,W$、同一测度 $m$、测试域 $P$、网宽极限 $l$ 及 $K_{U,r}$。令
$$
          \Delta_U(r,u)=K_{U,r}(u)-K_{U,r}(m_r).
$$
则存在 $0<\lambda<\infty$，对上页全部允许的 $r,u$ 同时有
$$
         \boxed{\qquad
               \Delta_Z(r,u)\le\lambda\,\Delta_W(r,u) .
          \qquad}                                                  \tag{1}
$$
记号与 04 [内表 (2)](../../20261211-scale-information/contact/inner.md)一致。若 $P=\mathbb R^3,l=0$，就有该式的全部内表测试。否则保留上页的区域及网格限制。无须严格三次差或截顶斜率条件。

## 原表的方向导数

若 $L>r$ 也是可用半径，则
$$
           \Delta_U(L,m_L-m_r+u)=\Delta_U(r,u) .                  \tag{2}
$$
这由共同外截断直接相减。有限多个正方向在统一首根余量内变化时，$K_{U,L}$ 对这些方向的系数非负且可逐项求导。确实外截断下是正系数磁荷增量除固定正数，稍大正剂量仍有余量；用远标极限 (1) 的有界性在稍大多圆盘内控制级数，实段唯一性给极限。给定两枚非空可用内盒 $Q_r,Q_L$，在大盒内将 $m_L$ 变为 $m_L+s m_r+t m_L$。在零的双侧小邻域可行，因为各标为原表的限制。大侧读数关于 $t$ 的导数严格为正，沿 $s$ 亦然，由远标极限 (2)。解出使大侧读数不变的 $t(s)$，局部极值 (4) 给小侧一阶驻点。结合 (2) 得
$$
        \frac{P_Z(L)}{P_W(L)}=\frac{P_Z(r)}{P_W(r)}=:\lambda ,
             \qquad
       P_U(L)=\left.\partial_t K_{U,L}((1+t)m_L)\right|_{t=0}.
                                                                    \tag{3}
$$
半径再取大即可连接任意两枚非空盒。对可在原表上双侧改变的其它方向也有同一比，但这一步单独尚未给 (1)。

## 可调的量趋于无穷

以下用 $M_L=m(Q_L)$、$H_U(L)=D_\psi J_U(m_L)$、$g=g_Z\asymp g_W$。对充分大固定 $C$，将 $K_{U,L}$ 的外截断取到 $CL$ 即有两面常数比较，常数只读余量。具体地按 04 远标极限 (3) 的证明，缩 $L$ 到单位后，$\psi$ 是内盒的一枚体标，比较的是逐点响应的相对比，误差只用 $C$ 和首根余量，正平均后仍成立。固定 $r,u$，$b_L=m_L$ 或 $m_L-m_r+u$。取固定 $\tau>0$ 足够小，使 $m-m_L+(1+2\tau)b_L$ 总有共同首根余量。可让 $C$ 读取此余量。沿一列 $L\to\infty$ 有
$$
            M_{CL}\le C' M_L,\qquad
    \begin{aligned}
       K_{U,L}((1+\tau)b_L)
                 &\lesssim M_L/H_U(CL),\\
        P_U(L)&\asymp K_{U,L}(m_L)
                   \asymp M_L/H_U(CL)\longrightarrow\infty .
    \end{aligned}                                                    \tag{4}
$$
第一项的半径可取可用，因为 $M_L\lesssim1/g(L)$ 至多按固定幂增长，逐次用 $C$ 至 $2C$ 倍；取足够大的 $C'$。固定倍截断的上盖是单腿正分式乘 $M_{CL}+|u|$，下盖是线性项 $M_L$。导数在原输入上不小于值，且用稍大正剂量上盖。

核对最后的发散。取 $s\to\infty$ 使 $g(s)M_{CL}\asymp1$，可选 $s\le CL$，因为 $g(CL)M_{CL}\lesssim1$，必要时调整固定常数。由 04 跨圈因子 (1) 对 $m_{CL}$ 在每个 $\operatorname{supp}\psi$ 的点上用内半径固定、外半径 $2s$，得
$$
            H_U(CL)\lesssim g(s)^{-1}s^{-\rho}
                                    \lesssim M_{CL}^{1-\rho'}
$$
于某个 $\rho'>0$。这里半径 $2s$ 以外的因子只付常数，因各圈的 $g(a)J$ 至多 $C g(a)M_{CL}\lesssim(s/a)^\alpha$，用 04 [分段 (3)](../../20261211-scale-information/contact/product.md) 及[截顶势 (3)](../../20261211-scale-information/contact/moment.md)。固定内半径的 $h$ 用 $\psi$ 平均后有上盖，由局部质量和余量。对正测度逐个固定截断作共同磨光，稍扩大内外半径，导数按余量传递。最后用 $M_{CL}\asymp1/g(s)\lesssim s^\beta$。这允许质量任意慢地趋于无穷。

## 补偿的误差只付对数

沿 (4) 的半径列令 $P=P_W(L)$，本段的 $P$ 仅表示这个数。对任意固定 $A<\infty$，$|t|\le A/P$ 时，
$$
 \boxed{\quad
        \Delta_U(L,(1+t)(m_L-m_r+u))
                   =\Delta_U(r,u)+t P_U(L)+o(1) .
        \quad}                                                      \tag{5}
$$
直接变动 $(1+t)m_L$ 的二次误差为 $O(t^2 P)$，用 (3)–(4) 和非负系数。在替换后的表与这张表之间取差，只须分别处理 $a=u,m_r$ 的两项
$$
        G_a(s)= K_{U,L}(s(m_L-m_r+a))
                           -K_{U,L}(s(m_L-m_r)).
$$
$G_a$ 是非负系数级数。由 (2) 或共同截断，$G_a(1)=K_{U,r}(a)$ 固定，$G_a(1+\tau)\le C P$。若非零，$\log G_a(e^x)$ 凸，故在 $|t|\le A/P$ 上 $|G_a(1+t)-G_a(1)|\le C_A\log(2+P)/P$，用正向割线和反向切线即可。零项直接略去。这证明 (5)，没有要求被补偿的固定表本身有可微密度。

对任意 $\epsilon>0$，令 $t=-(\Delta_W(r,u)+\epsilon)/P$。由 (5)，大侧差最终为负，故小侧非正。用 (3) 和 (5) 再送 $\epsilon\downarrow0$ 得 (1)。这一步把局部阈值给出的约束变分提升为同一固定权的全部有限变动比较。
