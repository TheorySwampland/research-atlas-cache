# 一张留有空隙的平面上的逆向相对熵

这里回到三维**最近邻**临界零场自由态的 Comparator C。使用 t13s 的[全尺度比较][power]、[严格上幂][upper]、[有号混合][mix]与[单张平面重建][single]，均沿用各稿的核验状态。将[正核输运][bridge]的两份输入限制到同一张平面的一块 Cantor 集。给两个不同格宽使用同样的仪器，信噪比固定。这样能同时保留两点和一切高阶信息，每次分割两边都有正距，且小片内部即使只看一层，全部自旋对任何加噪统计量的最大相关系数也趋零。

**候选结论。** 如果两列的场律极限不同，那么存在固定的一个有限层数 $j$ 及常数 $c>0$，使一张表上**至少一个**第 $j$ 层分块的反向相对熵 $\ge c\lambda$，$\lambda$ 是桥强度。允许 $\lambda$ 与两格宽分母以任意相对速度趋于无穷。单层对应的正反两种相对熵都只有 $O_j(1)$。后者还不足以排除前者，见末节。关键是只需判别反向熵有无**线性项**，无需有界。

## 读数

令 $C_1\subset[0,1]$ 为两端各留 $9/20$ 比例的 Cantor 集，$C=C_1\times C_1\subset\{z=0\}$。$\omega$ 是等权自相似概率。第 $j$ 层的方块 $A$ 有边长 $h=(9/20)^j$，质量 $h^d$，个数 $h^{-d}$，其中
$$
              d=\log 4/\log(20/9)>3/2.
$$
不同方块相距至少 $c h$，且 $\omega(B_s(x))\le C_0s^d$。下文一切格场均在完整原格上抽样。以 $g_r=\sqrt{G(\lfloor r\rfloor e_1)}$，$u_R$ 为题面正高斯窗方差一的格胞磁化密度因子，故 $u_R\asymp 1/g_R$。对 $R,S\to\infty$ 用两份格场在 $C$ 上的限制
$$
       X(x)=u_R\sigma_{\lfloor Rx\rfloor},\qquad
       Y(x)=u_S\tau_{\lfloor Sx\rfloor}.
$$
两者均值为零，按物理点取格胞。令 $P,Q$ 为**分开**加噪后的边际
$$
                 U=X+W,\qquad V=Y+W',
$$
其中噪声各为本层独立的标准面上白噪声，控制测度是 $\omega$。先只用两套格胞在 $C$ 上共同细化的一切正质量原子，以归一指标作为 $L^2(\omega)$ 的正交坐标。可另将任意趋于无穷深度的 Cantor 分割加入细化，保证任一固定 $j$ 终会出现。每个坐标的无噪声部分仍是一个真实自旋乘确定数，平方固定。下文联合律不要求 $W,W'$ 彼此独立。

由[正核输运][bridge]对 $P,Q$ 作唯一缩放
$$
 d\pi=e^{\lambda U\cdot V}\,d\alpha(U)d\beta(V),\qquad
                   \pi_U=P,\quad\pi_V=Q,\quad \lambda>0.           \tag{1}
$$
$\alpha,\beta$ 表示缩放后的两份有限测度。以 $\pi_A$ 表 $(U_A,V_A)$ 的联合边际，$B=C\setminus A$。方向固定为
$$
              D_A=D(\pi_A\otimes\pi_B\,\Vert\,\pi).                 \tag{2}
$$
[空间熵稿 (5)](transport/section.md)涉及若干互信息，要区分这些量和 (2)。

## 固定单层的两个估计

对 $1\le r\le s$ 有 $c(r/s)^b\le g_s/g_r\le C(r/s)^a$，$1/2<a<b<3/4$。写 $k_R(l)=u_R^2g_{Rl}^2$，$g_t$ 在 $t\le1$ 时换为一。以下只有 $hR,hS\gg1$ 时才需估计，先固定 $h$。单个 $A$ 内 $X$ 的协方差算子范数及在 $A$ 上任意实场倾斜后的同一范数都至多
$$
                    e_R(h)=C h^d k_R(h)\le C' h^{d-2b}.             \tag{3}
$$
由 FKG 和 [Ding–Song–Sun][dss]，每项非负且不超过原零场二点。用真坐标的 $\omega$ 行和，在距离 $l\le2h$ 的二幂带以 $C l^d k_R(l)$ 求和即可。最内一格成本 $O(R^{-d}u_R^2)$ 也在所给界内。未加外场的整个 $C$ 上同样有统一算子范数。$Y$ 用 $S$ 代替 $R$。

**噪声后的局部最大相关。** 对 $U_A$ 的任意中心化平方可积函数 $F$，
$$
              \|E[F\mid X_A]\|_2\le \sqrt{e_R(h)}\,\|F\|_2.        \tag{4}
$$
对偶地取 $X_A$ 的中心化函数 $\Phi$，按 $tX_A+W_t$ 逐渐观测，$W_t$ 为标准 Brownian 运动。因每坐标的自旋平方固定，后验只是原格施加实场，仍有 (3)。条件均值鞅的系数是 $\operatorname{Cov}_t(\Phi,X_A)$，见[原格观测公式][signal]。故
$$
 \|E[\Phi\mid U_A]\|_2^2
   =\int_0^1 E\|\operatorname{Cov}_t(\Phi,X_A)\|^2\,dt
   \le e_R(h)\int_0^1 E\operatorname{Var}_t\Phi\,dt
   \le e_R(h)\|\Phi\|_2^2 .
$$
这不要求报告相对白噪声的整张似然有一致二阶矩，面上一般不能这样估计。

**分开的两块。** 两个第 $j$ 层方块 $A,A'$ 中心距 $l\ge C_1' h$，分别读取 $U$ 的两个中心化函数 $F_A,F_{A'}$。独立噪声先条件掉，每个余下函数都是格自旋的局部记录。对两张相隔 $lR$ 的 $O(hR)$ 方片用[双缓冲相对混合][mix]或在各自 $(lR)/4$ 盒内给定外部，条件均值的绝对值各至多一次范数乘 $C g_{lR}/g_{hR}$。两盒内条件独立。代入 (4) 得
$$
 \boxed{\quad
       |E_P F_A F_{A'}|
       \le C h^d k_R(l)\|F_A\|_2\|F_{A'}\|_2 .
       \quad}                                                       \tag{5}
$$
两份 $g_{hR}$ 精确消去。近邻只用 Cauchy。特别对任意这类 $F_A$，
$$
          \left\|\sum_A F_A\right\|_2^2
                      \le C\sum_A\|F_A\|_2^2 .                      \tag{6}
$$
这里 $C$ 独立于 $j$。确实每行远处系数和至多 $C\sum_{h\lesssim l\lesssim1} l^d k_R(l)\le C'$，近邻数有界。此外对一个**固定**块 $A$ 及余部 $B$，分离赔率的两向上界给
$$
          d(P_A\otimes P_B)/dP\le C_j,\qquad
          dP/d(P_A\otimes P_B)\le C_j.                              \tag{7}
$$
两边都是关于 $U$ 的单层律。可先对真正格点用[实场赔率 (3)][odds]，再加独立噪声。$Q$ 也一样。

## 单个方向的共同噪声

写 $m(u)=E_\pi[V\mid U=u]$，$n(v)=E_\pi[U\mid V=v]$。$m=\lambda^{-1}\nabla L$，$L(u)=\log\int e^{\lambda u\cdot v}\,d\beta(v)$。对单位向量 $f$ 记 $V_f=V\cdot f$，其它向量同。令 $v_P=E_P U_f^2$，$v_Q=E_Q V_f^2$。用 (1) 抽样后可按 $U$ 的原后验补抽 $X,W$，给定 $U$ 后与 $V$ 独立。于是
$$
 b_f=E_\pi[V_f W_f]
     =E_P\,\partial_f m_f=\lambda E_\pi\operatorname{Var}(V_f\mid U)
     \le\sqrt{v_Q}.                                                 \tag{8}
$$
第二式是对 $W_f$ 分部积分。交换两层得相应的 $\tilde b_f\le\sqrt{v_P}$。下面一步给下界。设 $q$ 是 $Q$ 的密度，给定 $U$ 后 $V$ 的条件对数密度在 $f$ 方向的导数为
$$
                  S_f=\partial_f\log q(V)+\lambda(U_f-n_f(V)).
$$
两项正交，第一项为 $-E[W'_f\mid V]$，第二项方差为 $\lambda\tilde b_f$。故 $E S_f^2\le1+\lambda\sqrt{v_P}$。另一方面，$E[(V_f-m_f(U)) S_f]=-1$，对条件密度作一次分部积分即可。有限高斯混合可先插入光滑截断，以上量有二阶矩保证边界项消失。于是
$$
 b_f\ge\frac1{\lambda^{-1}+\sqrt{v_P}},\qquad
 E_\pi|V_f-W_f|^2\le(v_Q-1)+(v_P-1)+2/\lambda .
$$
对支在单个 $A$ 内的单位方向，
$$
             \|V_f-U_f\|_2\le C(h^{d/2-b}+\lambda^{-1/2}).         \tag{9}
$$
没有用凸输运的正则性定理，亦不需先假定两层二点相等。

## 反向熵次线性时的局部预测

固定一块 $A$，在 $\tilde\pi=\pi_A\otimes\pi_B$ 下比较预测，假设 $D_A/\lambda\to0$。对 $f$ 如上，按 $U$ 条件化，熵不等式给任意 $0<s\le1$ 有
$$
 E_{\tilde\pi}|V_f-m_f(U)|
 \le\frac{D_A+\log2}{s\lambda}
       +\frac1{s\lambda}E_{\tilde P}
                [L(U+s f)+L(U-s f)-2L(U)] ,                        \tag{10}
$$
其中 $\tilde P=P_A\otimes P_B$。因为条件相对熵平均不超过 $D_A$，而绝对值的指数用两符号指数之和上盖。两种条件对数矩母函数均非负，其最大值不大于和，线性项正好抵消。

右端最后一项至多 $C_j s$。由凸性可先用 (7) 将期望换成 $P$，再写成
$$
    E_P\int_0^s [m_f(U+t f)-m_f(U-t f)]\,dt\,/s .
$$
保留外部因子 $C_j$。将 $W$ 平移 $\pm tf$ 的密度差在 $L^2$ 为 $O(t)$，且 $\|m_f\|_2\le\sqrt{v_Q}\le C$，得到所称上界。选择 $s$，并由两边四阶矩有界插值，在固定 $j$ 下有
$$
             \|V_f-E_\pi[V_f\mid U_A]\|_{2,\pi}
                   \le C_j\big[(1+D_A)/\lambda\big]^{1/6}.         \tag{11}
$$
具体在乘积律下 $U_B$ 与 $(U_A,V_A)$ 独立，所以投影到 $U_A$ 的误差不超过 (10) 左侧所对应的二范数，且投影及其误差只用 $\pi_A$。$m_f$ 的四阶矩由 Jensen、(7)、Wick 及高斯噪声给出。比值大时直接用原方差。

## 逐层收回全律

令 $f$ 是 $C$ 上某一固定深度的层片常值函数，$j$ 更大。对第 $j$ 层每一块 $A$ 写 $f^A=f{\bf1}_A$，令
$$
                F_A=E_\pi[V_{f^A}\mid U_A]-U_{f^A}.
$$
由 (9) 及 (6)，
$$
 \|V_f-U_f\|_{2,\pi}
  \le C(h^{d/2-b}+\lambda^{-1/2})\|f\|_2
     +C'_j\,\|f\|_2
            \max_{A\text{ 第 }j\text{ 层}}[(1+D_A)/\lambda]^{1/6}.
                                                                    \tag{12}
$$
最后一项由 (11) 逐块三角上盖。无需 $C'_j$ 对 $j$ 一致。对任一趋于两条不同切线的格宽列，若沿同列 $\lambda\to\infty$ 且每个固定 $j$ 的反向熵都为 $o(\lambda)$，则先送格距极限再增大 $j$，得到两边在 $C$ 上的所有报告联合律相同。对这组测试的特征函数约去同一高斯因子，即得到无噪声的联合律相同。

说明为何这已恢复题面整场。对每个固定块以平面内邻域的平滑平均逼近 $f\,d\omega$，在 $R\to\infty$ 后误差的平方由对角 $\epsilon$ 邻域的 $O(\epsilon^{d-2b})$ 和离对角连续性控制。也可直接对每个混合矩在各格胞作积分，分离区用原格点矩的局部一致收敛，见[线源稿][defect]，近对角由 Wick、(3) 及一致可积性处理。于是沿场收敛列的真实格胞迹确定全部切线点矩在 $C$ 上的限制。相同律给出两张面上各阶分离点核在 $C$ 上一致，由互不相交缩小方块的归一平均即可。对 $n$ 个互异点，局部取各自互不交的小乘积矩形，每个坐标方向的 Cantor 片都有内部聚点。面上核在此矩形实解析，一次对一个实变量用恒等原理，得到开集相同。平面上有序异点配置空间连通，故在全部平面分离点相同。可积包络排除面迹接触项，指数矩给整张面律相同。再用[单面重建][single]即得整场律相同。

反过来说，若两条切线不同，就有一枚固定的层片测试使报告特征函数相差正数。先固定足够大的 $j$ 使 (12) 首项中的 $h^{d/2-b}$ 小于该差所需的常数，再取充分大格宽分母与 $\lambda$。这时 (12) 强制 $\max_A D_A\ge c\lambda$，证明开头所述的定量结论。

## 缩放势必须出现的负贡献

记 $L'(v)$ 为交换两边的对数配分，这一节的撇号为对侧记号。以 $\tilde Q=Q_A\otimes Q_B$，$J(P)=D(P\Vert\tilde P)+D(\tilde P\Vert P)$，同样定义 $J(Q)$。取 $\pi,\tilde\pi$ 对数密度之差再求两边期望差，(1) 的接触项在本块切割下严格抵消，得
$$
 D_A+I_\pi((U_A,V_A);(U_B,V_B))
    = J(P)+J(Q)
       -(E_P-E_{\tilde P})L -(E_Q-E_{\tilde Q})L'.                  \tag{13}
$$
(7) 使 $J(P)+J(Q)\le C_j$。因此，若 C 失败，必有上述固定层上的某块让最后**两个配分差的和**低至 $-c\lambda$。例如若两势在跨块坐标中均超模，两个差都非负。可用单层 FKG 或下面的二副本公式。

令 $U,U'$ 为独立的同层样本。令 $u_{s,t}$ 的两组坐标分别按 $s,t\in[0,1]$ 在 $U',U$ 之间线性插值，则
$$
   2(E_P-E_{\tilde P})L
   =E\int_0^1\!\!\int_0^1
        (U-U')_A^{\mathsf T}\,\nabla^2_{AB}L(u_{s,t})\,
                                  (U-U')_B\,ds\,dt.
$$
要从超模得到符号，可在积分前按两份格自旋的分歧簇和噪声的无序对分别揭示。给定这些资料，上下两份输入是独立公平的各簇取向（噪声逐坐标），$L(U)$ 用同一取向，$L(U_A,U_B')$ 把跨块取向分开。逐簇从相反符号换成相同符号时，改变期望的正是两块同向增加的混合差的四分之一，计入同时交换的副本时按二分之一计。分歧簇构造见[分区稿][sector]。这项符号只是充分条件。$L$ 的 Hessian 为另一端在**缩放测度**下的条件协方差乘 $\lambda^2$，已知铁磁性不能直接传给该条件律。

[power]: ../20261211-tangent-uniqueness/higher/bootstrap.md
[upper]: ../20261211-tangent-uniqueness/rigidity/upper.md
[mix]: ../20261211-tangent-uniqueness/fk/mixing.md
[single]: ../20261211-tangent-uniqueness/fk/single.md
[bridge]: ../20261211-tangent-uniqueness/higher/sinkhorn.md
[signal]: ../20261211-tangent-uniqueness/entropy/density.md
[odds]: ../20261211-tangent-uniqueness/box/posterior.md
[sector]: ../20261211-tangent-uniqueness/box/sector.md
[defect]: ../20261211-tangent-uniqueness/fk/defect.md
[dss]: https://arxiv.org/abs/2107.09243
