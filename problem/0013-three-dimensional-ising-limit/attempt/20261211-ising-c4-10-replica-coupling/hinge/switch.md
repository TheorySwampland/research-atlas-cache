# 一枚固定外点与独立的开关

**接线检验。** 在三维整数格的每个非零格点独立抛一枚公平硬币。保留成功点周围边长 $1/8$ 的闭立方，轴向不转，全部几何同时放大 $P$ 倍。将所有命中原站接为同一枚自由站，只读原点至该站的 FK 连通概率。两次放大使用同一张硬币表。若放大后的两个读数在硬币概率空间中的归一化内积沿下面的顺序趋于一，则有完整 C。反之 C 也推出此极限。

本页沿用[固定几何稿](geometry.md)的候选输入，另用 GHS 和正边界一臂。**不需**[单立方链](chain.md)的横向解析延拓或[离轴软源](tube.md)的可和柱尾。这里还可只用有限枚硬币，边长和概率也可换成任意固定 $0<d<1/2$ 与 $0<p<1$。

## 远尾与归一化

写 $B=[-d/2,d/2]^3$，$\omega=(\omega_i)_{i\in\mathbb Z^3\setminus\{0\}}$ 是独立 Bernoulli 表，参数为 $p$。设
$$
    F_{P,L}(\omega)=
      \bigcup_{\substack{0<|i|_\infty\le L\\ \omega_i=1}}
                  \big(P(i+B)\cap\mathbb Z^3\big),\qquad
    a_{P,L}(\omega)=E_\nu[\sigma_0\mid\sigma|_{F_{P,L}}=+] .
$$
空集时读数为零。$a_{P,\infty}$ 按有限前缀的单调极限定义，无需指定无限钉点的条件事件。与[硬钉稿](pin.md)一样，$a_{P,L}$ 是接线概率。以下 $u_P$ 为固定正高斯体窗的单层标准差一所用的密度乘数，$g_n^2=G(\lfloor n\rfloor e_1)$。

对全部硬币表、$P$ 充分大、$1\le L\le L'\le\infty$，
$$
    0\le u_P(a_{P,L'}-a_{P,L})\le C L^{-a},\qquad
                0\le u_P a_{P,L}\le C,\qquad
              c_p\le u_P\|a_{P,L}\|_{2,\omega}\le C .
 \tag{1}
$$
第一项由 GHS 将增量用仅保留新钉的磁化上盖。新钉都在半径 $c PL$ 以外，用 FKG 和 Markov 性改成此半径的整张全正边界即得 $C u_P g_{c PL}\lesssim L^{-a}$。同理全部钉距原点至少 $c P$，给第二项。保留 $e_1$ 处单个字母，用[接线稿的子列传递](../../20261211-tangent-uniqueness/field/wired.md#子列传递)和紧性给一致正下盖。只要 $\omega_{e_1}=1$ 就可用此下盖，概率为 $p$。

因此每枚实际切线 $X$ 都给出一个连续的非负函数
$$
              A_X(\omega)=\lim_{P\to X}u_P a_{P,\infty}(\omega).
$$
该极限对 $\omega$ 一致。先留有限 $L$，图样只有有限种，分别有极限；再用 (1)。沿同一列任意 $L(P)\to\infty$ 可代替无穷。对角论证还给 $X\mapsto A_X$ 在一致范数下连续。

## 读数的同一直线确定场律

设全部切线的 $A_X$ 在 $L^2(\omega)$ 中都位于同一条直线上。由 (1) 和非负性，两两成严格正比例。每个有限字都有严格正概率，故连续性把几乎处处的关系传到每一张硬币表，特别是所有只保留有限多个立方的表。

固定两条切线 $X,Y$。对每个 $s>0$，同时把两条切线换成方差一伸缩 $D_sX,D_sY$，仍然有同一比例关系。换回原单位后得某个 $\gamma_s>0$，只依赖 $s,X,Y$，使对任意有限 $I\subset\mathbb Z^3\setminus\{0\}$，
$$
             r_X\left(\bigcup_{i\in I}s(i+B)\right)=
       \gamma_s r_Y\left(\bigcup_{i\in I}s(i+B)\right).
 \tag{2}
$$
$r_Z$ 仍指固定外点的方差一磁化。此换元先固定 $s$，在给出 $D_sX$ 的原格上用同一批站，故不曾假设未知的尺度律。

对任意固定 $n$ 及互异非零 $x_1,\ldots,x_n$，取最近的 $s\mathbb Z^3$ 中心。在 (2) 中对全部子组容斥，使用[小立方公式 (2)](geometry.md#小立方的容斥)。如[单立方链的最后一步](chain.md#同时缩小单位)，记 $c_Z=c_Z(sd)$，得到
$$
       \kappa_{n+1,X}(0,x_1,\ldots,x_n)+o(1)
       =\gamma_s(c_Y/c_X)^n
          [\kappa_{n+1,Y}(0,x_1,\ldots,x_n)+o(1)] .
$$
$n=1$ 给两份二点相同、$\gamma_s c_Y/c_X\to1$。$n=3$ 的[短对极限](../../20261211-tangent-uniqueness/defect/thermal-slope.md)给 $\gamma_s(c_Y/c_X)^3\to1$，所以所有阶数前的因子都趋于一。全部分离累积量相同，平移、Wick 可积及矩确定性给全律相同。这个三维版本可以直接用任意分离点组，不再需要核的实解析唯一延拓。

## 一个标量

取 $L=L(R)\to\infty$ 任意慢，也可恒为 $\infty$。定义
$$
     J(R,k)=\frac{E_\omega[a_{R,L}a_{kR,L}]}
                {\|a_{R,L}\|_{2,\omega}\,\|a_{kR,L}\|_{2,\omega}},
          \qquad R,k\in\mathbb N .
$$
则
$$
       \boxed{\quad
          \text{C}\quad\Longleftrightarrow\quad
                  \limsup_{R\to\infty}\liminf_{k\to\infty}
                                     J(R,k)=1 .
          \quad}
 \tag{3}
$$
正向即使内层取全部 $k$ 的下确界也成立，由 (1) 的紧性和全部格距极限相同。反向沿外层成功列抽取一枚粗格聚点 $X$。另给任意切线 $Y$，在每个已固定的 $R$ 后都可挑任意大的整数 $k$ 使 $\mu_{kR}$ 任意逼近 $Y$，使用实半径的相对取整。故 $A_X,A_Y$ 在 $L^2(\omega)$ 中的归一内积为一，全体读数同一直线。由 (2) 的论证得方差一全律唯一，再用[格胞换算与量词](../../20261211-tangent-uniqueness/transport/mesh.md)得题面 C。

(3) 的计算不含 $u_P$。$L$ 有限时只需有限几何上的接线概率及硬币平均，格模型仍为原来的无限体积自由态。由 Cauchy 只有 $J\le1$；未证反向逼近一。若所有硬币换成同一枚硬币，支撑不再是全部有限表，上述推导中从 (1) 到 (2) 就会失效。
