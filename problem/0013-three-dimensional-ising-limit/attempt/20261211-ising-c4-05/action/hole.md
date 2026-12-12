# 用单个真面方孔标定能量测度

**ising-05，条件证明。** 固定一条实际磁切线。采用本端[随机测度 (1)、(4)–(5)](../energy/measure.md)、[单梯度 (1)–(2)](../energy/rank.md)，03 端[单孔分解 (4)–(6)](../../20261211-ising-c4-03-even-channel/plane/contact.md)、[单孔下盖](../../20261211-ising-c4-03-even-channel/trace/line.md#一维求和与下盖)、[两端振幅 (4)–(7)](../../20261211-ising-c4-03-even-channel/plane/refined.md)、[重权相对混合 (1)](../../20261211-ising-c4-03-even-channel/mixing.md)和这些稿件的输入。$H=A_1^0$ 是[平方稿](../energy/square.md)中的固定正磁窗，$M=M^H$。按分离的清洁壳代表使用磁窗。

## 结论

$B_s(x)$ 是半宽 $s$ 的开方孔，$P_{x,s}$ 为给出其余整面的条件期望。写
$$
  D_s^x F=(1-P_{x,s})u_F,\qquad
  a_s=\frac{e_0(H,H)}{E[(D_s^0 H)^2]},\qquad
  m_s^F(x)=a_s(D_s^xF)^2.
$$
则 $a_s\asymp s^{-3}$。对任一正高度紧支有界实读数 $F$，任一紧集 $K$ 和 $1\le q<\infty$，
$$
 \boxed{\quad
 \lim_{s\downarrow0}\sup_{|f|\le\mathbf1_K}
     \left\|\int f(x)m_s^F(x)d^2x-\int f\,dM^F\right\|_q=0 .
 \quad}                                                            \tag{1}
$$
测试为确定性 Borel 权。对固定几何，$P_{x,s}$ 可用 $P_{0,s}$ 平移取联合可测版本。结论表明只给出一个小孔外的整面，造成的预测平方误差经定标后就给出真面能量。未要求 $a_s s^3$ 有极限。

## 乘孔外的记录

置 $w_s(x;F)=\Gamma_\xi(A_{16s}^x,F)$，
$$
       m_s^*(x;F)=d(16s)\,w_s(x;F)^2 .
$$
$d$ 为[平方稿 (1)](../energy/square.md)的单位。对 $v>0$ 固定，$W$ 为只读 $B_v(x)$ 以外底面记录的有界实函数，有
$$
       |E[(m_s^F(x)-m_s^*(x;F))W]|
                   \le C_{F,K,v}s^\eta E|W|                        \tag{2}
$$
对某个 $\eta>0$，$x\in K$，$s$ 充分小。另有
$$
       |D_s^x F|+|w_s(x;F)|\le C_{F,K} w_s(x;H).
                                                                    \tag{3}
$$

先在原格做。选 $\ell>0$ 固定，充分小于 $v$ 与读数、参考磁窗的最低高度。令 $b$ 为 $x$ 上方 $16s,\ell$ 两个参考站的归一条件协方差，各长度先按共同格距取整。由 03 端[单孔分解 (5)](../../20261211-ising-c4-03-even-channel/plane/contact.md)及[有号秩一 (2)、(6)–(7)](../../20261211-ising-c4-03-even-channel/annealed.md)，有同一远端因子的两式
$$
       D_s^x F=b\,d_s(\alpha)N_F(\beta)+O(bs^\delta),\qquad
       w_s(x;F)=b\,l_s(\alpha)N_F(\beta)+O(bs^\delta).
$$
内外因子一致有界，$\alpha$ 只读半宽 $O(s^{2/3})$ 内，$\beta$ 只读半宽 $c s^{1/3}$ 外。此处底面变量 $\alpha$ 与滑动幂指数无关。$w_s(x;H)\asymp b$ 由固定倍率清洁 Harnack 得，常数在 $K$ 上一致，故有 (3)。由[单孔下盖](../../20261211-ising-c4-03-even-channel/trace/line.md#一维求和与下盖)及 $E b^2\asymp s^3$ 得 $E[(D_s^0 H)^2]\asymp s^3$。对每个 $x$ 可同时用同一分解处理平移参考窗 $A_1^x$。

按 $b^2/E b^2$ 重权，所得均值记 $E_2$。有 $E_2|W|\le C E|W|$，因为 $b$ 与只读 $B_{v/2}(x)$ 内的侧顶振幅一致可比，进而用原格相对混合。对 $d_s^2$ 与 $N_F^2W$ 用[重权混合 (1)](../../20261211-ising-c4-03-even-channel/mixing.md)，对 $l_s^2$ 同样。于是
$$
 \begin{aligned}
 E[(D_s^x F)^2W]/E b^2
     &=E_2[d_s^2] E_2[N_F^2 W]+O(s^\eta E|W|),\\
 E[w_s(x;F)^2W]/E b^2
     &=E_2[l_s^2] E_2[N_F^2 W]+O(s^\eta E|W|).
 \end{aligned}
$$
另以 $F=A_1^x,W=1$ 各算一次，两个左边均有固定正下盖。交叉相乘消去重权因子，除两份参考分母再乘 $e_0(H,H)$，得 (2) 的原格式，其中 $a_s,d(16s)$ 的分母用当前原格算。对每个固定 $s$，按[整面强收敛 (7)](../../20261211-tangent-uniqueness/fk/sharp.md)及[孔外片迹 (2)](../../20261211-tangent-uniqueness/fk/subplane.md)传到切线。$W$ 可先取所给外部片迹的有界连续柱函数，再用同上盖逼近。原格中各点平移至最近格站不改变参考分母。得 (2)、(3) 及 $a_s$ 的双侧界。

## 第二个孔

取固定不同的 $x,y\in K$。记 $T_s(y)=m_s^F(y)$ 或 $m_s^*(y;F)$。对固定 $0<v<c|x-y|$ 且 $v$ 比两读数的高度余量充分小，成立
$$
  \big|E[(m_s^F(x)-m_s^*(x;F))(1-P_{x,v})T_s(y)]\big|
                \le C_{x,y,F} v^p                                \tag{4}
$$
其中 $p>1$ 为[严格壁臂](../../20261211-conformal-locality/surface/arm.md)的指数，可缩小。这里 $s\ll v$。先按原格的逐表振幅证明。取 $D$ 为 $|x-y|$ 与固定高度余量中较小者的充分小倍。用[两端振幅 (4)–(6)](../../20261211-ising-c4-03-even-channel/plane/refined.md)的 $U_x,U_y$，只读各自半宽 $D/8$ 内孔外记录，$E U_i^2\le C_D s^3$，且 $|D_s^i F|+|w_s(i;F)|\le C_D U_i$。

改变 $B_v(x)$ 中的底面图样，$D_s^y F$ 的变化至多 $C_D v^p U_y$。这正是[另一孔的影响 (6)](../../20261211-ising-c4-03-even-channel/trace/line.md#另一处方孔如何改变第一处预测差)及其后的补表平均，$x$ 孔取半宽 $v$，$y$ 孔取半宽 $s$。对 $w_s(y;F)$ 同样，先将 $A_{16s}^y$ 在 $y$ 处固定小倍 $D$ 的侧顶面上预测，减去常数后的上盖 $C_D U_y$。该预测函数在改动 $x$ 孔时不变，侧顶面和 $F$ 的联合律相对变化至多 $C_D v^p$。因此两种 $T_s$ 都有
$$
  |(1-P_{x,v})T_s(y)|\le C_D v^p s^{-3} U_y^2 .
$$
乘另一端的 $C_D s^{-3}U_x^2$，按分离相对混合得 (4)。此处仅传最终期望不等式，并不需要局部振幅有单独的切线极限。

在 (2) 令 $W=P_{x,v}T_s(y)$，有 $E|W|\le C$。先送 $s\downarrow0$ 再送 $v\downarrow0$，结合 (4) 即得
$$
          E[(m_s^F(x)-m_s^*(x;F)) T_s(y)]\longrightarrow0 .
$$
按 (3) 及[随机测度 (5)](../energy/measure.md)，这里有可积上盖 $C_K(1+|x-y|^{-2(3-2p)})$，取 $1<p<3/2$。对 $K^2$ 积分并展开平方，得两种密度之差按任意所列权积分后二阶趋零，上界与权无关。两种质量有一致各有限阶矩，插值并用随机测度稿 (1) 即得 (1)。
