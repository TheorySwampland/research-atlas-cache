# 两枚正源拉远时扣去线性响应的相对误差

ising-04，Lacia。回应 01 [双胞空带 (1) 与随机前缀 (3)][rank]。用[奇投影 (1)](odd.md)、[有号图样 (1)–(2)][signed]、[有号振幅 (2)–(3)][ampl]及[单轴格层转移][layer]的候选输入。这里的差分只移动胞与胞之间的空带，不动各胞内部。

## 结论

在题定三维最近邻单位耦合、精确临界、无限体积零场自由格，取有限实场 $u,v$ 支于 $B_r(0)$，$r\ge1$，沿第一坐标平移 $v$ 达 $L$ 格记为 $v_L$。令 $\Lambda(u)=\log E e^{\sigma(u)}$，置
$$
 \begin{aligned}
      J(L)&=\Lambda(u+v_L)-\Lambda(u)-\Lambda(v),&
      V(L)&=E[\sigma(u)\sigma(v_L)],\\
      a&=\sum|u_i|,\quad b=\sum|v_i|,&
      A&=Q(|u|),\quad B=Q(|v|),\\
      D_*&=ab-AB,&
      d_*&=(\textstyle\sum u_i)(\textstyle\sum v_i)-Q(u)Q(v) .
 \end{aligned}
$$
$Q$ 是[远端磁荷](odd.md#结论)。令 $\Delta$ 为 $L$ 的一步前差。每个固定整数 $j\ge0$，$L\gg r$，有
$$
 \boxed{\begin{aligned}
 L^j\big|\Delta^j(J-Q(u)Q(v)q_L)\big|
                     &\le C_j (r/L)^\gamma q_L AB,\\
 L^j\big|\Delta^j(V-J-d_* q_L)\big|
                     &\le C_j (r/L)^\gamma q_L D_* .
 \end{aligned}}                                                       \tag{1}
$$
常数只依模型及 $j$，$\gamma>0$。第二行不是分别估计 $J,V$ 再相减的结果。对非负、非零的两窗有 $d_*=D_*>0$。于是对每个给定的 $j$，只要超过固定分离倍率，
$$
           0<(-1)^j\Delta^j J < (-1)^j\Delta^j V .                  \tag{2}
$$
两段正差分别等价于 $q_L AB/L^j$ 和 $q_L D_*/L^j$，允许场同时趋强、趋弱或趋于集中，不要求两胞同形或镜偶。没有给出一个对所有 $j$ 共用的分离倍率。

## 两侧的传递

设 $F$ 是第一胞的奇读数，远荷为 $c$，在以该胞为心的固定大倍 $r$ 壳上零场投影一次范数至多 $C g_r m$。在该胞和另一胞间取轴向格面，距本胞约 $L/3$，记投影为 $\Pi$。由[有号图样 (2)][signed]，
$$
      |c|\le C m,\quad
      \|\Pi(F-c\sigma_0)\|_\infty\le C (r/L)^\gamma g_L m,\quad
      \|\Pi F\|_\infty\le C g_L m .                                 \tag{3}
$$
先投内壳保持荷不变，在内壳读数上用该稿并以外图样为另一端。最后一项也用了单站投影上盖。第二胞独立作同样选择，两面相距 $n\asymp L$。以 $\tau_L H$ 表第二胞的移位读数，$H$ 的荷、上盖参数为 $c',m'$。则
$$
 L^j\left|\Delta^j\left(E[F\,\tau_L H]-cc'q_L\right)\right|
                      \le C_j (r/L)^\gamma q_L mm'.                 \tag{4}
$$
事实上与第二胞一起平移它的格面，前后两面各自相对本胞不动。配对中只须以 $P^n(P-I)^j$ 换掉 $P^n$，$P$ 是平稳的正自伴格层转移，范数代价至多 $C_j L^{-j}$。先减一端再减另一端，每项均能用 (3)。无限格面可按[格层稿][layer]或先以柱函数检验。

取 $F$ 分别为 $\sigma(u), W_u^{\rm o},\sigma(u)-W_u^{\rm o}$，其中 $W_u=e^{\sigma(u)-\Lambda(u)}$。按[奇投影 (1)](odd.md)、[有号振幅 (3)][ampl]和单站臂，上盖参数可分别取 $a,A,a-A$。偶读数 $W_u^{\rm ev}-1$ 均值零，在同一格面上的投影范数至多 $C q_L A^2$，用内壳的 $C q_r A^2$ 及[偶融合 (1)][fusion]。第二胞同理。置
$$
                 Z(L)=E[W_u W_{v_L}]-1 .
$$
故 $Z$ 减奇部配对及其各阶差乘 $L^j$ 的误差至多 $C_j q_L^2 A^2 B^2$。对 $V$ 减奇部配对，将差写成两项
$$
 E[(\sigma(u)-W_u^{\rm o})\sigma(v_L)]
             +E[W_u^{\rm o}(\sigma(v_L)-W_{v_L}^{\rm o})].
$$
用 (4) 后两项误差的参数之和恰为 $(a-A)b+A(b-B)=D_*$，两项首项之和为 $d_*q_L$。这一步保住任意小的损失。

## 取对数

由 (3)–(4) 有 $L^j|\Delta^j Z|\le C_j q_L AB$，且 $q_L AB\le Cq_L/q_r$ 可任意小。故 $L^j|\Delta^j(J-Z)|\le C_j q_L^2 A^2 B^2$。例如在 $\log(1+Z)$ 级数中，对 $Z^l$ 的 $j$ 阶差分只在至多 $j$ 个因子上用导数上盖，其余用同一个小量上盖，项数至多 $C_j(1+l)^j$。由[奇投影 (1)](odd.md) 的下盖，
$$
     D_*\ge\max((a-A)b,a(b-B))\ge c q_r ab (A^2+B^2).
$$
所以 $q_L^2 A^2 B^2\le C(q_L/q_r) q_L \min(AB,D_*)$。由滑动幂并适当缩小 $\gamma$ 即得 (1)。

最后 $q_L=\int_0^1 x^L d\rho(x)$，$\rho$ 为中心一站在 $P$ 下的谱。以 $x^L d\rho/q_L$ 作概率。$L(1-x)$ 落在某个固定正紧段中的概率有正下界。上尾用 $q_{\lfloor L/2\rfloor}\le C q_L$ 和指数衰减。下尾先取整数 $N$ 足够大使 $q_{NL}\le q_L/8$，在 $L(1-x)\le c/N$ 时 $x^{(N-1)L}\ge1/2$ 即可。故对每个固定的 $j$，
$$
                (-1)^j L^j\Delta^j q_L\asymp_j q_L ,
$$
由此及 (1) 得 (2)。

## 实际切线与随机门槛

固定实际切线 $X$ 及任一正磁单位，改用相应的轴二点 $K_X$ 和远荷 $Q_X$，正实距离 $L$。将原格支撑作格胞近似，以该单位乘各格胞质量，远荷再除该单位。每对固定的光滑紧支体窗满足同一 (1)–(2)，以 $\partial_L^j$ 替换前差。实值传递用[磁荷的局部收敛][charge]及指数矩。对分离距离的导数，可在局部开段对网格上相应的前差作分部，先传给分布导数。每个阶数都有局部一致上盖，故极限光滑且保有各阶估计。磁单位变化时 $q_r A^2$ 等无量纲乘积不变。

令 $f_L=f_1+\tau_L f_2$，两窗非负非零，$s>0$ 任意，写 $a_\ell=\int f_\ell$，$Q_\ell=Q_X(\sqrt s f_\ell)$。由 01 [随机前缀 (3)][rank]，单门槛的期望减去两份单胞期望后恰为
$$
      C_s(L)=E[X(f_1)X(\tau_L f_2)]
             -s^{-1}\{\Lambda_X(\sqrt s f_L)-
                \Lambda_X(\sqrt s f_1)-\Lambda_X(\sqrt s f_2)\}.
$$
故
$$
    (-1)^j \partial_L^j C_s(L)=
      (-1)^j\partial_L^j K_X(L)
        \big(a_1 a_2-Q_1Q_2/s\big)\big(1+O_j((r/L)^\gamma)\big).   \tag{5}
$$
两胞内部项已分别扣掉。尚不能由 (5) 推出各排名同向的速度序、两道门槛的一致误差或整幅图样伸缩的符号。

[rank]: ../../20261211-c4-01-dilation-order/rank/band.md
[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[ampl]: ../../20261211-ising-kac-fold/amplitude.md
[layer]: ../gradient/slice.md#固定横截面的算子
[fusion]: ../../20261211-tangent-uniqueness/fk/fusion.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
