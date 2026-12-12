# 二阶变分给饱和余量的四阶上盖

Lacia，ising-09。沿用[全相对方向 (1)–(9)](station.md)，写 $c=c_*>0$，$\mu$ 为同一枚非零极限测度，$E=\operatorname{supp}\mu$。这里不需要知道饱和曲线有四阶展开。结论也适用于[01 固定环的阈值 (3)][threshold]所用的无额外代价、线性质量价版本，条件见末节。

## 逆二次型

对实有界函数 $h,w$，以下导数均取在 $\mu$，方向 $h$ 表 $h\mu$，方向 $hw$ 表 $hw\mu$。定义
$$
 \mathcal H(h,w)=-D^2G(\mu)[h,w],\qquad
 \mathcal T(h,w)=3DP(\mu)[hw]+D^2P(\mu)[h,w].
$$
由[有号二阶式 (8)](station.md)，$\mathcal H$ 半正定。给定严格正连续 $v$，置 $w=v^{-2}$。则有
$$
 \boxed{\quad
 \begin{aligned}
   &\limsup_{s\to\infty} s^4\left(
          A(sv\mu)-A_\mu-\frac{c}{2s^2} DP(\mu)[w]\right)\\
   &\hspace{22mm}\le\frac{c^2}{8}
       \left(\mathcal T(w,w)-
                 \sup_{h\in C(E;\mathbb R)}
                   \frac{\mathcal T(h,w)^2}{\mathcal H(h,h)}\right).
 \end{aligned}\quad}                                              \tag{1}
$$
分母为零时，分子非零则比值为无穷，同为零则取零。特别只要求左边严格大于 $-\infty$，便迫使 $h\mapsto\mathcal T(h,w)$ 在 $\mathcal H$ 半范数下有界。若 $P(y)=\delta |y|$，则 $\mathcal T(h,w)=3\delta\int hw\,d\mu$。

证明。取 $d=s^{-2}$，在[双源不等式 (3)](station.md)中用 $u=sv,\ a=1+d h$。各个 $h$ 固定，$s$ 充分大时可用。由 (2) 的双向极大性，
$$
                G(\mu)-G(a\mu)=\tfrac12 d^2\mathcal H(h,h)+o_h(d^2).
$$
实际计费的乘子为
$$
      \frac a{\sqrt{1-cdw a^2}}
         =1+d\big(h+\tfrac c2 w\big)
               +d^2\big(\tfrac{3c}2 hw+\tfrac{3c^2}{8}w^2\big)
               +O_{h,w}(d^3).
$$
按 $P$ 的有界乘子多项式展开，减去 $P(a\mu)$ 后有
$$
      \tfrac c2 d\,DP[w]+d^2
           \left(\tfrac c2\mathcal T(h,w)+\tfrac{c^2}8\mathcal T(w,w)\right)
                                 +O_{h,w}(d^3).
$$
两行相加，在每一条固定实直线 $\tau h$ 上优化 $\tau$。不需要余项统一于 $\tau$ 或 $h$，因为先各自送 $s\to\infty$。这证明 (1)。

## 一个固定的连续乘子就可以使四阶差商趋于负无穷

在 $C(E;(0,\infty))$ 的一致范数拓扑下，存在稠密 $G_\delta$ 子集，使其中每个 $v$ 都有
$$
       \lim_{s\to\infty} s^4
          \left(A(sv\mu)-A_\mu-\frac{c}{2s^2}DP[v^{-2}]\right)
                                                 =-\infty .        \tag{2}
$$
如果已另证所有正连续乘子的二次主项均取等，则 (2) 表示该支撑的饱和曲线对一般连续乘子不能有有限四次系数。若某一方向主项已有严格缺口，(2) 在该方向本身不再增加信息。

证明。$\mu$ 无原子，可以取连续实函数 $h_n$，$|h_n|\le1$，$h_n\to0$ 于 $L^\infty(\mu)$ 的弱星拓扑，$h_n^2\to1$ 于 $L^1(\mu)$。一种做法是在直径趋零的有限分区每片内按 $\mu$ 平分两块，分别取正负一，再在 $L^1(\mu)$ 中连续逼近并夹回 $[-1,1]$。在连续测试上求和先得弱收敛，稠密性给弱星收敛。

对固定 $|s|\le1/4$，$(1+s h_n)\mu$ 弱收敛到 $\mu$，且共同受 $2\mu$ 支配。按[延拓 (6)](station.md)及所用的连续费用，
$$
 G((1+s h_n)\mu)\to G(\mu),\qquad P((1+s h_n)\mu)\to P(\mu).
$$
确实对每个固定层，几乎每个平移的界面无 $\mu$ 质量，密度受控给统一尾；$S$ 则按连续多重积分及其可和尾。由[有号导数的共同上盖](station.md#精确的一阶条件与有号二阶条件)，两式在零处的二阶导数也收敛。因此
$$
       \mathcal H(h_n,h_n)\to0,\qquad
       \mathcal T(h_n,h_n)\ge3\delta|\mu|+o(1).                    \tag{3}
$$
后一式使用 $DP(\mu)\ge\delta$ 在非负方向上的密度下盖。

若有 $h$ 使 $\mathcal H(h,h)=0$ 且 $\mathcal T(h,\cdot)$ 非零，则该连续线性泛函的零空间之外已有 (2)。否则，取 $\mathcal H(h_n,h_n)>0$ 的尾列。连续线性泛函
$$
                 w\longmapsto
          \frac{\mathcal T(h_n,w)}{\sqrt{\mathcal H(h_n,h_n)}}
$$
由 (3) 有无界的算子范数。由一致有界原理，泛函值的上确界按绝对值为无穷的 $w$ 组成稠密 $G_\delta$。具体地，若所有泛函值共同受某个整数控制的闭集有内点，则在一枚球上取差即可控制全部算子范数。取正连续函数的开子锥，再用 $w=v^{-2}$ 的同胚，即得 (2)。

## 任意预定的二次余量速度

对任一固定 $\eta(s)>0$ 且 $\eta(s)\to0$，还有稠密 $G_\delta$ 个正连续 $v$ 满足
$$
  \limsup_{s\to\infty}
   \frac{\tfrac c2 DP[v^{-2}]-s^2(A(sv\mu)-A_\mu)}{\eta(s)}
                                       =+\infty .                 \tag{4}
$$
只须 $s$ 取整数。给任意正连续 $v_0$ 和它的任一小开邻域，固定 $0<b<1$ 充分小，使 $v_n=v_0(1+b h_n)$ 全在其中。固定 $s$ 时 $A(sv_n\mu)\to A(sv_0\mu)$，由共同支配及[固定剂量传递](station.md)；对 $\Lambda$ 中的项也沿用该稿的平移和磁化代价论证。另一方面
$$
    DP[v_n^{-2}]
       \longrightarrow \tfrac12\big((1+b)^{-2}+(1-b)^{-2}\big)DP[v_0^{-2}]
                            > DP[v_0^{-2}].
$$
这是因为 $DP$ 是相对于 $\mu$ 的有限正密度，$h_n$ 弱星趋零而 $h_n^2$ 在测度上趋一。取固定大整数 $s$，按[二次上盖 (4)](station.md)使 $v_0$ 处的分子至少为 $-O_{v_0}(s^{-2})$，再取 $n$ 大，使 $v_n$ 处分子超过一个只依邻域的正常数。因 $\eta(s)\to0$，对任意整数 $M$，在整数 $s\ge M$ 上比值有一次超过 $M$ 的开条件稠密。交这些开集得 (4)。这一步也解释了为何不能把固定光滑模板的速度直接传给所有连续乘子。

## 固定环的系数

在[01 阈值 (3)–(5)][threshold]的版本下，记其基准环测度为 $\omega$，极限控制为 $\mu=v_0\omega$，$v_0>0$ 连续。其等式 $H_*=c_*\delta v_0^3$ 与饱和梯度极限使 (1) 的二次主项恰为
$$
        \frac1{2s^2}\int (vv_0)^{-2}H_*\,d\omega
                 =\frac{c_*\delta}{2s^2}\int v^{-2}\,d\mu .
$$
此处的 $A$ 只读分离探针梯度。说明连续乘子的量词。先取在某一代胞上常值的严格正乘子，按[01 阈值 (4)][threshold]中沿探针加 $\tau f$ 的证明得到极限。一般严格正连续乘子可按每胞上、下值夹逼 $b_X(svv_0\omega+\tau f;x)$，因为 $b$ 随场反单调。固定 $\tau$ 先送 $s\to\infty$，再令胞的代数增大，乘子的相对振荡一致消失。对 $\tau$ 求一次右导时用该稿的 $|\partial_\tau^2 b|\le C_f b_X(svv_0\omega;x)$ 和零处归一化的一致上盖，便同样得到 $\ell_X$ 的极限。沿 $s$ 从当前强度积到无穷即有上述二次主项。

固定的避界网格可保留，因 $\mu$ 不给网面质量。该稿整体近极大条件与[双源包络](../packet/pair.md)允许在[全相对稿 (3)](station.md)的两份候选上共同磨光、依次取上确界，得到该不等式，不需要另有 $\epsilon>0$。对固定剂量各读数的连续性来自该环的一致小势尾。故 (1)–(4) 适用。对这一版本，若要从 (2) 推出矛盾，尚须在足够多的连续乘子上反向约束四阶余项。该条件并非仅由环稿的 $o(s^{-2})$ 得到。

[threshold]: ../../20261211-c4-01-dilation-order/gauge/threshold.md
