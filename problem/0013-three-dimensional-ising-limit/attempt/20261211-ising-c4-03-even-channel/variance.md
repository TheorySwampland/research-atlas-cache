# 任意有界区间重权下的对数方差

本端 ising-c4-03。用[点标记](mark.md)的全部前提。另用 ising-c4-05 的[分圈稿](../20261211-ising-c4-05/evolution/separation.md)中“只读一圈的变量”及“两个分离的事件”，版本 90aca2f8。该稿已得每对不同实次幂的 Hellinger 幂衰减。此处要把两幂靠近时的指数定到幂差的平方阶，并用于同一实际切线的随机测度。以下为条件结论。

## 结论

取 $0<h\ll1$，$b_h=b_h(y)$ 是点标记稿的正窗响应。令
$$
         P_h(q)=\log E_\pi b_h^q,\qquad
         d\pi_{q,h}=e^{-P_h(q)} b_h^q\,d\pi .
$$
对每个 $K<\infty$ 有 $c_K,C_K>0$，对 $|q|\le K$ 和全部充分小 $h$，
$$
 \boxed{\quad
       c_K \log(1/h)\le P_h''(q)
             =\operatorname{Var}_{\pi_{q,h}}(\log b_h)
                          \le C_K\log(1/h) .\quad}                   \tag{1}
$$
常数对实际切线一致。不要求 $P_h(q)/\log h$ 收敛。原格上取归一的轴站响应 $b(r,R)$，将 $\log(1/h)$ 换为 $\log(R/r)$ 也成立。特别地，两尺度均可趋向无穷。

对 $p,q\in[-K,K]$，由 (1) 两次积分并调整常数，
$$
       h^{C_K(p-q)^2}\le
       E_\pi\sqrt{W_{p,h} W_{q,h}}\le h^{c_K(p-q)^2}.               \tag{2}
$$
同一 $y$ 的[穿孔面概率](mark.md)上有
$$
     C_K^{-1}s^{C_K(p-q)^2}\le
        E_\pi\sqrt{L_{p,s} L_{q,s}}\le C_K s^{c_K(p-q)^2}.
                                                                    \tag{3}
$$
特别地，所有不同的 $q$ 给两两奇异的穿孔面概率。

## 分层揭示

先在原格上记 $Z=\log b(r,R)$，按 $b(r,R)^q$ 的归一重权取期望 $E_q$。固定倍改动两个端半径时，只比较振幅的阶。取 $s_i=s_0 4^i$，$0\le i\le n$，$s_0$ 为 $r$ 的大固定整数倍，$n$ 取到 $s_n$ 与 $R$ 相隔充分大的固定倍，$n\asymp\log(R/r)$。令 $\mathcal H_i$ 是半宽 $s_i$ 内的全部底面资料。按[点标记 (5)](mark.md)，
$$
 Z=\log U_i+\log V_i+O(1),\qquad
 U_i=U(r,s_i),\quad V_i=V(s_i,R).
$$
$U_i$ 可测于 $\mathcal H_i$，$V_i$ 只读半宽 $2s_i$ 外的资料。任意相邻 $U_i$ 的比和相邻 $V_i$ 的比有统一正常数上下盖，这是固定倍率的 Harnack。$U_0,V_n$ 也在两正常数之间。

令 $M_i=E_q[Z\mid\mathcal H_i]$，$c_i=E_q\log V_i$。有**与 $i$ 和总宽度无关**的误差
$$
                   M_i=\log U_i+c_i+O_K(1).                        \tag{4}
$$
确实，将 $\log V_i$ 写成 $\log V_n$ 加上 $j=i,\ldots,n-1$ 的 $\log(V_j/V_{j+1})$ 之和。各项一致有界，且只读 $2s_j$ 以外。按[相对混合 (1)](mixing.md)，在给定 $\mathcal H_i$ 前后，每项期望差至多 $C_K4^{-\delta(j-i)}$，有限个相邻项用平凡界即可。末项同理。求和即得 (4)。

由 (4)，相邻 $M_i$ 的差一致有界，因为 $c_{i+1}-c_i$ 一致有界。$M_0$ 与 $E_q Z$ 的差、$Z-M_n$ 也一致有界。对鞅差平方求和即得方差上界。

## 每个固定长段的方差

取一枚足够大的固定整数 $m$，$j=i+m\le n$。由分段比较，
$$
             M_j-M_i=\log b(s_i,s_j)+c_j-c_i+O_K(1).              \tag{5}
$$
这里误差常数也**不依赖 $m$**。确实，
$U_j/U_i\asymp b(r,s_j)/b(r,s_i)\asymp b(s_i,s_j)$，最后一步用[重权稿中段分解](mixing.md#中间一圈任意改变)，只切一次。并没有逐圈累加误差。

直接使用[分圈稿](../20261211-ising-c4-05/evolution/separation.md)中的 $Y$，取 $s=s_i,v=s_j,t=K_0s,u=v/K_0,B=u/t$，$K_0$ 取为 $4$ 的足够大的固定整数次幂。$Y$ 只读 $t$ 至 $u$ 之间的资料，$\log b(s_i,s_j)=\log Y+O_{K_0}(1)$。存在两个事件
$$
   L=\{Y\le C B^{-1-\alpha}\},\qquad
   H=\{Y\ge c B^{-3/2}\},
                    \qquad \alpha>1/2 .
$$
其在 $\pi$ 下的概率下界分别为 $1/2$ 和 $c_B>0$。且在本页 $E_q$ 下任给 $\mathcal H_i$，两事件仍有正下界 $\delta_{K,m}>0$。理由正是该稿 (3) 的有限段证明。具体而言，此处
$$
         b(r,R)\asymp U_i Y V_j .
$$
两端站可为任意高度 $r,R$，由两次分段和固定倍率 Harnack 即得。对非负 $\mathcal H_i$ 测试 $A$ 和这圈的非负函数 $J$，按真实底面的分离相对表先分出 $V_j^q$，再分开 $U_i^q A$ 与 $Y^q J$，得
$$
             \frac{E_q[A J]}{E_q A}\asymp_K
                           \frac{E_\pi[Y^q J]}{E_\pi Y^q}.
$$
固定 $m$ 时 $Y$ 有正常数上下界，故上述概率下界成立。

取 $m$ 足够大，使 $\log Y$ 两个阈值的差 $(\alpha-1/2)\log B-O(1)$ 超过 (5) 中两份固定误差之和再加一。于是任给 $\mathcal H_i$，$M_j-M_i$ 有两块相距至少一、概率均至少 $\delta_{K,m}$ 的取值。用两份条件独立样本之差的平方得
$$
            E_q[(M_j-M_i)^2\mid\mathcal H_i]\ge \delta_{K,m}^2 .
$$
只沿 $m$ 的倍数取鞅差，便有 $\operatorname{Var}_q Z\ge\lfloor n/m\rfloor\delta_{K,m}^2$。这给出 (1) 的原格下界。

## 正窗、穿孔面和随机测度

同一格上两个正端窗的响应与轴站响应逐底面可比。换成正窗后，概率密度比有正常数上下界，对数变量差有常数上盖。方差是到常数空间的平方距离，故由三角不等式和等价范数，保留上、下两个对数阶。固定 $h>0$ 后，由[点标记 (6)](mark.md)的上下界和整面强收敛，二次对数矩及重权可传到实际切线。取格极限后再令 $h$ 趋零，得到 (1)。

由 (2) 和[点标记 (1)](mark.md)的固定倍比较得 (3)。当 $p\ne q$ 时，右端在二幂列上可和。特别地，对任一[曲线稿](curve.md)中的参考测度 $\nu$，
$$
                  M_1^\nu\perp M_2^\nu,\qquad
                      M_1^\nu\perp\nu,\qquad M_2^\nu\perp\nu
                      \quad \pi\text{ 几乎处处}.                   \tag{6}
$$
事实上，用 $p,q$ 依次取 $0,1,2$ 中不同的两项，令 $M_0^\nu=\nu$。在曲线稿 (6) 的位置与面记录联合测度论证中，以 $\{L_{p,s}\ge L_{q,s}\}$ 区分两份联合测度。错误分类的总质量至多 $\nu(1)$ 乘 (3) 的上盖。沿二幂列取事件下极限即可。两种法向配对的差别因而在同一完整面图样上亦能检出。

(6) 是同一条切线内部的分离，无法直接比较两条不同切线。
