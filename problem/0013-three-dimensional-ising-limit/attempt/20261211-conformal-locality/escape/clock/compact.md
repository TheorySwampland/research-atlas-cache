# 外区能量消失的有号列强收敛

沿用[固定孔强局部性](hole.md)，以及 t16v [正时间位置恢复 (1)](../../../20261211-tangent-uniqueness/shell/ground/tail.md)、[全能量球平方尾 (2)](../../../20261211-tangent-uniqueness/harnack/rotation/count.md)、[远面矩阵比较 (1)](../../../20261211-tangent-uniqueness/harnack/rotation/exterior.md)及其候选输入。本页在 t16v [跨切线紧性 (1)–(4)](../../../20261211-tangent-uniqueness/shell/ground/compact.md)的几何内，改用局部能量假设，允许有号读数，不要求递增性或已知极限局部。

取 $X_j\to X$，$K$ 为固定闭圆盘或闭方片，$F_j$ 在相应物理型域内，二次范数一致有界，$F_j\rightharpoonup F$。设
$$
 \begin{aligned}
      &\lim_{t\downarrow0}\limsup_j\|(1-P_{j,t})F_j\|_2=0,\\
      &\sup_j\int\operatorname{dist}(y,K)^2 |D_jF_j|^2\,d\mu_j<\infty,\\
      &\int_{\xi\times V}|D_jF_j|^2\,d\mu_j\to0
                               \qquad(V\Subset K^c) .
 \end{aligned}                                                       \tag{1}
$$
则
$$
                \boxed{\quad F\in L^2(\xi_K),\qquad
                          F_j\to F\ \text{二次强收敛}.\quad}       \tag{2}
$$
第二行仅给统一上盖，未要求其积分趋零。证明中先作实值，实虚部分别成立。

## 消去远处的有号系数

局部性由[弱极限 (1)](weak.md)。按正时间恢复，任一固定 $s>0$ 的 $P_{j,s}F_j$ 有一致二次位置能量，故按平方尾界平方一致可积。由 (1) 第一行，$F_j$ 自身平方一致可积。对任意固定的有界连续真面柱 $g$，记 $O_R$ 为半宽 $R$ 的中心方片外部，则
$$
     \lim_{R\to\infty}\limsup_j
       \left\| E_j[F_jg\mid O_R]-E_j[F_jg]\right\|_2=0 .           \tag{3}
$$
先换成 $P_{j,s}F_j$ 和 $P_{j,s'}g$，$s,s'>0$ 固定，前者如上，后者有一致二次位置能量，由[法向平方标定 (8)](../../../20261211-ising-c4-05/energy/square.md)的远距六次幂费用。二者的矩阵外记录比较给出条件乘积的一次误差 $O_{s,s',g}(R^{1-p})$。乘积平方一致可积，因第二项有一致上确界。其条件均值在所有这些资料上亦平方一致可积，可先按共同高度截断再用二次压缩。于是 (3) 对平滑版本成立。在 $F_j$ 槽用短时间条件去平滑，在 $g$ 槽用有界性、$F_j$ 的平方尾及[真面半群强收敛](weak.md#物理时间的强收敛)得到原式。

## 由两面核去掉远侧

取固定方片 $S$ 将 $K$ 严格包在内。记
$$
       H_{j,R}=E_j[F_j\mid \xi_{S\cup O_R}] .
$$
对每个固定充分大的 $R$，由[去孔 (2)](hole.md)用于闭在 $K^c$ 内的方环，$\|H_{j,R}-F_j\|_2\to0$。用两时刻 $0,t$ 的联合律，$t>0$ 固定。记 $a,a'$ 为两时刻的 $S$ 记录，$b,b'$ 为两时刻的 $O_R$ 记录。由[两组记录的比较 (2)](../../../20261211-tangent-uniqueness/shell/stationary/exterior.md#在原格分开两组记录)，联合律对两组各自边际 $\mu_{2,j}(da,da'),\nu_{2,j,R}(db,db')$ 的积有 $1+O_{S,t}(R^{-\alpha})$ 的密度。两组分别的单时刻边际记作 $\mu_j,\nu_{j,R}$，此处 $\mu_j$ 不再指梯度测度。$H_{j,R}$ 在单时刻边际积下仍有共同二次上盖。

$\mu_{2,j}$ 对 $\mu_j^{\otimes2}$ 的密度 $K_{j,t}$ 在单面边际独立耦合下强收敛，按[分离核 (3)](../../../20261211-tangent-uniqueness/fk/projection.md#分离区域核的限制)，用顶面在两面之间、中心偏向一侧的立方分隔即可。对固定 $\epsilon>0$，可由固定有界连续柱函数的有限和
$$
                       \sum_{k=1}^N g_k(a)h_k(a')
$$
在这份二次空间内以误差 $\epsilon$ 逼近所有充分大的 $j$ 的 $K_{j,t}$。这份有限和只依赖 $S,t,\epsilon$，不依赖 $R$。因此计算 $\langle H_{j,R},P_{j,t}H_{j,R}\rangle$ 时，可先把两组拆成积，再用这份有限和，费用至多 $C_{S,t}R^{-\alpha}+C\epsilon$。第二项确实只需对固定 $b,b'$ 使用核的二次误差与两份按 $\mu_j$ 的函数二次范数，再对 $\nu_{2,j,R}$ 用 Cauchy。不要求 $b,b'$ 相互独立。

每个有限项于是使用
$$
           m_{j,R}(g;b)=\int g(a)H_{j,R}(a,b)\,\mu_j(da).
$$
它与 $E_j[g F_j\mid O_R]$ 在 $\nu_{j,R}$ 二次空间的距离为 $O_g(R^{-\alpha})$，由同一单时刻的相对密度上盖及塔式法则。因此按 (3)，每个 $m_{j,R}(g;\cdot)$ 都可先在 $j$ 的上极限、再在 $R\to\infty$ 时换成常数 $E_j[g F_j]$，最后该常数趋于 $E[g F]$。对 $h$ 槽也一样。按极限 $X$ 反向恢复两时刻内片核时，因 $F$ 只读 $S$，费用至多 $\epsilon\|F\|_2^2$。从而送 $\epsilon\to0$ 得
$$
                  \langle F_j,P_{j,t}F_j\rangle
                                \longrightarrow\langle F,P_tF\rangle .
$$
先固定 $t$ 选有限和，再送 $R$，避免把核逼近的维数或高度常数与远面幂余量一起取限。最后用 (1) 首行送 $t\downarrow0$，得到范数收敛。与弱收敛合并即证 (2)。
