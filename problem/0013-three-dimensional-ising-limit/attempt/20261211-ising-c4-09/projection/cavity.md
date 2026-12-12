# 外径任意时用孔内同一站扣去多盒主项

Lacia，ising-max-09。与 04 合攻近二重根的候选。接[外表内标 (1)–(5)](basin.md)（89116029）、[逆荷选面 (3)–(7)](regular.md)（2bcbbc13）、[多盒 (2)、(5)](patch.md)（80d3a2f5），04 [无源内盒 (1)](../../20261211-scale-information/potential/bound.md)及[实场归纳 (1)](../../20261211-scale-information/potential/induction.md)（b05a7449）。这里参考站在孔内，不能直接用固定宿主上的远磁荷下盖。

## 量词

题定三维最近邻单位耦合精确临界零场无限自由态的实际磁切线，逐行可变。归一 $R=g(1)=1$，以下 $g_t=g(t)$。取非负有界紧支体窗 $w$、中心 $o$、$1\le r\le2$，$t_0=1/4$。只要求外表 $b_t=w|_{Q_{r+t}(o)^c}$ 在 $0\le t\le t_0$ 严格根前。用 $q_i=-D_i\log M$，记
$$
        P_t=q_o(b_t),\qquad Q=1+P_0.
$$
沿试验列假设
$$
 \boxed{\quad P_{t_0}\to\infty,\qquad
    \frac1{1+P_t}-\frac1Q\le \epsilon t
                       \quad(0<t\le t_0),\qquad \epsilon\to0 .\quad} \tag{1}
$$
不要求直径上盖。对 $z\in Q_r(o)^\circ$，写 $d=\min(1,r-|z-o|_\infty)$。则在充分晚的行上有
$$
 \boxed{\begin{aligned}
   q_z(b_0)&\le C(Q+g_d),\\
   q_z(b_0)-\Gamma_{zo}(b_0)/Q&\le Cg_d \qquad(z\ne o),\\
        q_z(b_0)&\ge cQ \qquad(z\in Q_{1/2}(o)).
 \end{aligned}}                                                     \tag{2}
$$
$\Gamma_{zo}=D_z q_o$。任取有限列内盒 $P_i^*=Q_{s_i}(z_i)$，中心如上，$\eta d_i\le s_i\le d_i/32$，$d_i=\min(1,r-|z_i-o|_\infty)$，$\eta>0$ 固定。则原格实现的联合条件最大模满足
$$
 \boxed{\qquad
      \limsup_N
       \frac{\|E_0[e^{i\sigma(b_{0,N})}\mid\bigcup_{i=1}^k P_{i,N}^*]
                                                      \|_\infty}
            {M_{\rm lat}(b_{0,N})}
                       \le C_\eta^k Q\qquad(k\ge1).
 \qquad}                                                            \tag{3}
$$
先固定该行及全部 $k$ 个盒再送格距到零。盒可重叠，$o$ 可在其中。下面的 $P_t$ 只指点磁化。

## 从固定空带出发

希望沿 $t$ 由大至小保持 $q_z(b_t)\asymp P_t$，直到 $g_t$ 接近终时磁化的一小固定倍。以 $b_{t_0}$ 开始，所有 $Q_r(o)$ 上的点均离源有固定空距，由无源内盒 (1) 的固定次比较及 $P_{t_0}\to\infty$，存在固定 $c_0,C_0$ 给出 $c_0 P_{t_0}\le q_z\le C_0 P_{t_0}$。沿每行实现格所有这些区域的格单位磁化趋零。这也适用于 $t$ 留有任意固定的正下界时。

取大固定 $L$。令 $t_Q$ 为从 $t_0$ 开始逐次减半中，首个 $g_{t_Q}\ge Q/L$ 的尺度；$g_{t_Q}\asymp Q/L$，且 $Q t_Q\to0$。在 $t_Q\le t\le t_0$ 直到上述比较范围首次扩到 $[c_0/2,2C_0]$ 边界前，记
$$
      D_{ij}=\frac{G_{ij}+q_i q_j-\Gamma_{ij}}{q_iq_j}
                           \quad\text{在 } b_t\text{ 处}.
$$
对 $z\in Q_r(o)$ 沿线段至 $o$，行进距离 $h$ 后到源至少 $t+h$。按二幂尺度 $s\ge t$ 每程取固定数目无源小盒。由[单位球 (2)](../arbor/radius.md)（d9dba34c），每一步两端有 $D_{ij}\le C g_s/P_t$，因为
$$
                 g_t/P_t\le C(g_t/Q+\epsilon t g_t)
                                          \le C/L+C'\epsilon .
$$
取 $L$ 大再取晚期行，使各步 $q_i\gtrsim g_s$。由[平方根三角 (1)](../arbor/inner.md)（5c530a63）及 $\sum_{s\ge t}\sqrt{g_s}\lesssim\sqrt{g_t}$（二幂和）得
$$
                       D_{zo}\le C g_t/P_t .                       \tag{4}
$$
$z=o$ 时无需比较。两端若很近仍可直接用单位球估计，它允许同盒点对任意互距。比较常数仅依赖起始 $c_0,C_0$ 和固定几何。

沿角表增加使用[亏量 (3)–(4)](../arbor/phase.md)（530b4355）：
$$
     |d\log(q_z/P_t)|
                  \le dD_{zo}+D_{zo}\,d\log(q_z P_t).
$$
在所用段中 $D_{zo}\le1/2$，用 $d\log q_z\le d\log P_t+|d\log(q_z/P_t)|$ 后积分，保留 $D$ 的有号端值。于是任何初段内
$$
   \int |d\log(q_z/P_t)|
       \le C/L+C\epsilon+C\int g_t\,dP_t/P_t^2
       \le C'/L+C''\epsilon .                                      \tag{5}
$$
最末积分沿 $t$ 下降，按 (1) 每段 $[t/2,t]$ 至多 $C\epsilon\,t g_t$，$\sum t g_t<\infty$。取右端小于 $\log(3/2)$，首次越界不可能。这里必须用 (1) 中趋零的常数，或另行给出足够小的固定常数，不能只用未定的 $O(t)$。

沿途读数的连续性及积分可按每个正厚度闭段先用层间线性插值，或以有界体密度用余面积。更具体地，固定行对每段截取有限分割，以格胞实现，格上沿相邻两表的线段用上述有号微分式。每步可用后端层的清空半宽和前端的点下盖，网细时这些量收敛；在首次越界以前对两端之间的比较由单调性留小余量。先传格，再加细分割。点导数及零场二点只在互异固定点传递，所需全体点的首次检验也可以在每行用无源紧区上 $q_z$ 的一致连续性。以上没有要求角表全程在一个固定直径的宿主内。

## 最后一些尺度

在 $t_Q$ 处，$P_{t_Q}\asymp Q$ 由 (1) 得。若 $d\ge t_Q$，此后到 $b_0$ 仍可用 (4)–(5)，把距离尺度换成 $d$，只对这条线段上的点同时保持比较。此段附加费用至多 $C g_d/Q+C g_d\epsilon t_Q$，仍可取小。于是 $q_z\asymp Q$ 且 $D_{zo}\le C g_d/Q$，由 $\Gamma_{zo}=G_{zo}+q_z P_0(1-D_{zo})$ 得 (2)。

若 $d<t_Q$，在 $t_Q$ 时由 (4) 有 $\Gamma_{zo}\gtrsim Q^2$，随后由角导数非负保持。在 $t\to t/2$ 或最后一次 $t\asymp d$ 推到零时，从 $z$ 到当前表和增量的距离至少是 $t$ 的固定倍。[方向乘积 (5)](lift.md)（e999ae0a）的有限站标记取 $o$，得
$$
     \Gamma_{zo}\,dq_z\le C(g_t^2+q_z^2)dP_t,\qquad
        dq_z\le C(g_t^2+q_z^2)\frac{dP_t}{(1+P_t)^2} .             \tag{6}
$$
实现格上传回时 $q$ 乘格胞磁单位、$\Gamma$ 乘其平方，与前式齐次。具体取 [逆荷选面 (3)](regular.md) 中使格磁化不超过小门槛的最大二幂清空半宽，方向 $o$ 与 $z$ 此时有固定距离。每段逆荷长度至多 $\epsilon t$。从 $t_Q q_z\to0$ 起，(6) 给 $t q_z(b_t)$ 一致小，且
$$
             q_z(b_{t/2})
                   \le (1+\xi)q_z(b_t)+ C\epsilon t g_t^2 .
$$
先在 $q_z$ 不超过 $2a/t$ 的时段吸收二次项，$a$ 取充分小固定数，再用 $t^2g_t^2\to0$ 排除从 $a/t$ 翻倍，即得该式且可取 $1+\xi<2^\alpha$。按滑动下幂反复代入并做完最后一步，得 $q_z(b_0)\lesssim g_d$，也足够推出 (2) 的第二行。

## 同一枚孔内磁标

对全部 $P_i^*$ 取多盒稿最后一节的预付正实场 $f=\sum f_i$。磁标换为原格 $o$ 站乘格胞磁单位 $U_N$。于是多盒稿 (5) 的 $J$ 传到 $P_0$，$h_f$ 传到 $\Gamma_{of}$。$m=G(o,f)$ 至多 $C_\eta k$，因为靠近 $o$ 的盒半宽有固定下盖且二点局部可积，其它盒距 $o$ 有固定下盖。$q_f\le C_\eta k Q$，$q_f-\Gamma_{of}/Q\le C_\eta k$ 由 (2) 积分而得。穿过 $o$ 的单盒只须略去点本身再取下盖，$\Gamma\ge0$；其余项用单点和积分窗传递。现在用多盒稿 (5) 和 04 实场归纳 (1) 逐盒钉正，完全同该稿 (6) 之后，得到 (3)。
