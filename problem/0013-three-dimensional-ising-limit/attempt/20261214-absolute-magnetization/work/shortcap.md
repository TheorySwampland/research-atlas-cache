# 用固定长度表恢复失去的帽端角

接[截角 (1)–(8)](inner.md)、[圆整角表 (BW)](arc.md)、[长端 (BS)–(BV)](arc.md)、[平直中段 (1)–(3)](middle.md)及所引原格候选前件。取 $k=k_\alpha$，$0<\alpha<1/4$。将[固定幂表 (1)–(2)](angle.md)中的口径固定为 $D_*$，写 $P_*=P_{D_*},J_*=J_{D_*}$。下文的常数可依赖固定表。记
$$
  W_*(t)=1+k*(P_*+J_*)(t),\qquad r=e^t,\qquad
     F(t;a)=F_r(ra),\qquad \bar F(t)=F(t;1).
$$
$P_*$ 是非负的 $P_0$ 平均，**没有**加上 $S_{D_*}$。非负导数可按光滑位置扰动后的正分布极限使用。取 $m=m_\epsilon^*$ 为 (BW) 的角权，常数 $C_0$ 允许预先固定得更大。用 $F^m,j_v^m,d^m$ 表[截角 (1)](inner.md)的量。对一切充分小的 $\epsilon>0$，
$$
 \boxed{\quad
       0\le k*(\bar F-F^m(\,\cdot\,;1))
                     \le C\epsilon^{3/64}W_* .
       \quad}                                                        \tag{1}
$$
指数严格大于 $1/32$。特别只要 $\epsilon^{1/32}W_*$ 有界，右端就趋零。证明中不用整份首斜率 $y$ 有界，也不要求 $\epsilon^{1/32}W_*$ 自身趋零。

## 把固定表放到长一些的直边

记 $p_0(t,v)=P_0(r,rv)$，$P_0(r,l)=l\partial_l M(r,l)-l^2 f_{rl}(r,l)/8$，偏导保持格半径不动。下标 $0$ 的 $p_0$ 不是条带率。用 $G_r(v,w)$ 表[平直中段](middle.md)中到两端距离为格长 $v,w$ 的直边读数。存在固定 $0<A<1/4$，使
$$
 \begin{aligned}
    k*\int_0^A v^{\gamma-1}p_0(t,v)\,dv &\le C W_*,\\
    k*[r^2 G_r(Ar/2,Ar/2)] &\le C W_*,\\
    k*\int_A^M p_0(t,v)\frac{dv}{v^2} &\le C M W_*,
                                             \qquad M\ge1 .
 \end{aligned}                                                       \tag{2}
$$
这里 $\gamma$ 是固定表的直长幂指数，$0<\gamma<1/2$。第一行由[固定表上界第一节](ceiling.md)中真实直长比的密度下盖直接得到，并可先把 $A$ 上端放至 $2A$。

第二行用[平直中段 (3)](middle.md)。在 $0<v<U$ 上用 $\gamma v^{\gamma-1}/U^\gamma$ 平均，$U$ 在 $[A,2A]$ 取固定光滑紧支平均。左侧的中点量限制在 $A/2<v<A$ 即下盖 $c_A r^2G_r(Ar/2,Ar/2)$，因为两端距离都变短。右侧的 $p_0$ 由第一行支付。余下的有号项用
$$
       (rv)^2 f_{rl}(r,rv)
                   =v^2(\partial_t-1-v\partial_v)(j_v-x).           \tag{3}
$$
确实 $j_v-x=r(f_l(r,rv)-2\tau)$。在 $t,v$ 上分部，$|k'|\le\alpha k$，长度权及其对数导数有 $C_A v^{\gamma-1}$ 上盖。由 $v j_v\le F(t;v)\le\bar F(t)$ 于 $v\le1$，$x$ 一致有界，费用最多 $C_A(1+k*\bar F)\le C W_*$。末一步是[口径平均 (5)](aperture.md)，也可只用 $J_*$ 对短长度 $j_v$ 的幂平均下盖。下截断趋零只需在 (3) 中使用同一绝对上盖。

第三行用 $G_r$ 随两距离各自非增，得到
$$
     p_0(t,v)/v^2
       \le \tfrac14 r^2 G_r(rv/2,rv/2)
                 -\tfrac18(\partial_t-1-v\partial_v)(j_v-x).
$$
这是直接求 $M$ 的长度偏导后，舍去直边积分中的非正项。取在 $[A,M]$ 为一、在 $[A/2,2M]$ 以外为零的非负光滑权，对数导数一致有界。支撑上的 $G_r$ 用第二行对 $A/2$ 的版本。对末项分部，只须 $j_v\le j_{A/2}\le 2\bar F/A$。所以费用至多为 $C M W_*$。上述三步都可先以有限时间窗和长度内紧段测试，按[中段稿](middle.md)的正分布约定去扰动和截断。

## 帽的近角积分

记 $\mathcal H(r,l)$ 为两枚完整半圆帽上的根增量弧长积分，故
$\mathcal H(r,l)=4r\int_0^{\pi/2}H_{T_l}(p_\theta)d\theta$。这里 $l$ 是格长。由[中段 (2)](middle.md)，$0\le-l^2\partial_l\mathcal H\le8P_0(r,l)$。于是对 $u_0\le u\le1\le M$，$0<\sigma<1/8$，
$$
 \begin{split}
     0\le \int_0^\sigma (Z_M-Z_u)d\theta
       &\le \tfrac12 \sigma r\,[\mathcal H(r,ru)-\mathcal H(r,rM)]\\
       &\le 4\sigma\int_{u_0}^M p_0(t,v)\frac{dv}{v^2}.
 \end{split}                                                        \tag{4}
$$
第一步用伸长时逐根读数非增，以及 $\sin\theta\le\sigma$。式中帽差可用长度连续代表，或在两端先留固定倍率余量。由 (2)，右边按 $k$ 平均至多 $C\sigma(u_0^{-1-\gamma}+M)W_*$。小于 $u_0$ 的伸长改用
$$
       F(t;u_0)=\int_0^{u_0}j_v\,dv\le C u_0^{1-\gamma}J_*(t)
                                                                  \tag{5}
$$
于充分小的 $u_0$。这是因固定表的 $\Lambda$ 在零端也有 $c v^{\gamma-1}$ 的密度下盖，见[有限臂 (3)](finitearm.md)前的同一估计。

对 $\theta\ge\sigma\ge\epsilon$，$1-m(\theta)\le C\epsilon/\sigma$。对 $\theta<\sigma$，先对 $u<u_0$ 用 (5)，再按
$Z_\infty-Z_u=(Z_\infty-Z_M)+(Z_M-Z_u)$
拆开。第一份用[长端 (BS)](arc.md)仅近角的版本，第二份用 (4)。因此
$$
 \begin{split}
  k*(\bar F-F^m(\,\cdot\,;1))
       \le C W_*\left[
         \epsilon/\sigma+u_0^{1-\gamma}
           +\sigma M^3+M^{\alpha-1}
           +\sigma(u_0^{-1-\gamma}+M)\right].
 \end{split}
$$
取 $\sigma=\sqrt\epsilon,\ M=\epsilon^{-1/16},\ u_0=\epsilon^{1/8}$。其中 $M^{\alpha-1}\le\epsilon^{3/64}$，其余各项也都满足 (1) 的指数。这一估计只将平直中段公式用在有限长区间，最远端没有对 $P_0$ 作无穷积分。

## 固定尺度上的完整恢复

令 $t_n\to\infty,\ \epsilon_n\downarrow0,\ m_n=m_{\epsilon_n}^*$，并假定
$$
 \begin{gathered}
       Y_{t_n}\to X,\qquad
       k*(S^{m_n}-x)(t_n)\longrightarrow0,\qquad
       \sup_n\epsilon_n^{1/32}W_*(t_n)<\infty .
 \end{gathered}                                                       \tag{6}
$$
由[截角 (7)–(8)](inner.md)，$X=Q$ 为伸缩固定场。令 $F_Q(a)=d_Q(1;a,\infty)$，$i_*=i_Q(2)=c_1(Q)$，则 $F_Q(a)\le a i_*$。下面均在 $k(s)ds$ 的一范数下，时间参数取 $t_n+s$。有
$$
 \boxed{\begin{aligned}
             F(t_n+s;a)&\longrightarrow F_Q(a),\\
       d^1(t_n+s;a,b)&\longrightarrow d_Q(1;a,b)
                       \qquad (0<a,b<\infty).
 \end{aligned}}                                                       \tag{7}
$$
事实上 $F-F^{m_n}=F^{1-m_n}$ 非降凹且在零处为零，故任意 $a>0$ 上至多是 $a=1$ 误差的 $\max(1,a)$ 倍。由 (1)、(6) 该差的均值为 $O(\epsilon_n^{1/64})$。加回截角量的极限即可。两臂用三份 $F$ 即得。特别
$$
            (k*\bar F)(t_n)\longrightarrow F_Q(1)\le i_* .          \tag{8}
$$
若只假设 $k*S^{m_n}$ 有界及 (6) 的最后一个上盖，仍有 $k*\bar F$ 有界。长度位于任一正紧段时，(7) 可取长度上的上确界再作一范数极限，由凹性、非降性及有限网格即可。对 $t_n$ 再作有界平移，(7)–(8) 的误差还可同乘 $e^{\alpha |h|}$ 后用在平移 $h$ 上，因核的比值有该上盖。由正长度的割线夹逼，在 $F_Q$ 可导处也有 $j_a(t_n+s)\to F_Q'(a)$ 的一范数收敛。这里没有主张在 $a=0$ 的完整首斜率恢复。

## 固定口径下的可积负误差

在 (6) 下存在统一 $\nu>0,C<\infty$，使每个充分小的固定 $a>0$ 满足
$$
 \boxed{\begin{aligned}
  \limsup_n k*[(x-j_a)_+](t_n) &\le C a^\nu,\\
  \limsup_n k*[(x-J_a)_+](t_n) &\le C a^{3\nu}.
 \end{aligned}}                                                       \tag{9}
$$
$J_a$ 为[固定幂表](angle.md)将 $D$ 取 $a$ 时的平均，区别于单个直长比 $a$ 的 $j_a$。尤其 $k*(J_a-x)$ 的下极限有关于 $d\log a$ 可积的负误差。两式在固定有界时间平移上也成立。

说明常数的来源。在 $Q$ 中，$F_Q(v)\le v i_*$，$i_*$ 由原格条带率统一上盖。因此[有限臂证明 (3)–(8)](finitearm.md)自 (3) 起可直接使用，(3) 所需的每个尺度积分都等于 $F_Q(v)$。其余费用只用 (3) 和统一几何前件，故
$$
              F_Q(v)/v\ge i_*-Cv^\nu,\qquad 0<v<1 .
$$
这一步没有从 (6) 推出 $k*J_*$ 有界。由凹性及 (7)，原格的 $j_a\ge [F(t;2a)-F(t;a)]/a$，右边在一范数下趋于至少 $i_*-C'a^\nu$ 的常数。$x(t_n+s)$ 按[条带率传递](../../20261214-fixed-point-subtraction/work/striprate.md)在同一范数下趋于 $i_*$，得第一式。因 $J_a\ge j_{a^3}$，得第二式。平移时仍可直接用 (7) 和 $x$ 的收敛，故负误差常数不随所取固定平移改变。这里固定口径后才送 $n\to\infty$；若只需带号的卷积下极限，另有[有限臂 (9)](finitearm.md)在一般晚时刻的版本。
