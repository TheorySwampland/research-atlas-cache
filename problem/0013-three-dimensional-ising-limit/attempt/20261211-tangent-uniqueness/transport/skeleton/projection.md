# 在每个噪声槽中投去费用的法向

沿用[一次复制 (1)–(11)](decision.md)、[三槽对称化 (1)–(6)](symmetry.md)的全部零场候选输入。在本页把读数的磁荷标号和空间位置**一起**置换。它能把两种标记报告之差的每一阶有效部分放到一根报告方向上。只看位置的置换会留下两根方向。

## 一步下盖

旧表 $E$ 的原自旋磁荷函数为 $F=(F_X,F_Y)$，$J_0=E_\nu FF^{\mathsf T}$，新表记为 $E'$。各 $R$ 取真实报告矩阵及其两列
$$
   A=\sqrt N J_0^{1/2}\operatorname{diag}(b_R,b_{kR}),\quad
              H=A^{\mathsf T}A,\quad A_X,A_Y,\quad
               \lambda_R=b_{kR}/b_R .
$$
给定小参数 $\delta>0$，假设
$$
                   c_0\delta I\preceq H\preceq C_0\delta I         \tag{1}
$$
对充分大的本步半径成立。$c_0,C_0$ 可任意固定为正。用 $a,b\ge0$、$a+b>0$ 作为费用权，规定
$$
      r=\lambda_R a/b,\qquad D=a A_X-(b/\lambda_R)A_Y,\qquad
      \Pi=\operatorname{proj}_{D^\perp}.
$$
这里 $D$ 为二元向量，立方用 $D_0$。$b>0$ 时取单位向量 $e$ 使
$$
       \Pi A_X=\rho e,\qquad\Pi A_Y=r\rho e,\qquad
              \rho^2=\frac{\det H}{H_{YY}+r^2H_{XX}-2r H_{XY}} .
$$
$r=+\infty$ 用极限，$\rho=0$，$r\rho=\|\Pi A_Y\|$。两个投影列始终在同一射线上，且 $\rho\max(1,r)\asymp\sqrt\delta$。

令 $Z_X,Z_Y$ 是本步的两层归一格胞场拉回，$Q_X,Q_Y$ 为各自磁荷，$Q_{rY}(f)=Q_Y(rf)/r$，$r=0$ 取线性延拓。用一枚小源 $f$ 在 $D_0$ 上定义
$$
    \mathcal A_{r,k}
       =D^k\Big[(Q_X-Q_{rY})(f)\,
                             E e^{Z_X(f)+r Z_Y(f)}\Big]_{f=0}.     \tag{2}
$$
阶数下标 $k$ 仅在这里作导数次数，与固定网格倍率区别。约定不除阶乘。$\rho^{k-1}\mathcal A_{r,k}$ 在 $r=\infty$ 取有界连续延拓，因张量在 $r$ 上为至多 $k-1$ 次多项式。张量的帽号表示在所有槽上同取[一次复制稿](decision.md)所用的小区常数投影。

取任意固定整数 $m\ge1$ 和固定有限幂 $p\ge4$。存在关于 $dz\,d\Gamma$ 的两个概率密度 $P_X,P_Y$，$z$ 为均匀位置，$\Gamma$ 为两份独立白噪声的基准律，它们可依赖 $a,b$，同时有
$$
 \boxed{\begin{aligned}
 \mathfrak J_{E'}(a,b)
       &\ge\int \mathfrak J_E(aP_X,bP_Y)\,dz\,d\Gamma
                         -(a+b)\big[C\delta^{m+1}+o_R(1)\big],\\
 \|P_i-1\|_p &\le C\delta,\\
 P_X-P_Y
       &=\sum_{l=1}^{m}\frac{\rho^{2l}}{(2l+1)!}
           I_{2l}\big[e^{\otimes 2l}\widehat{\mathcal A}_{r,2l+1}
                                              (z,\cdot)\big]
                                    +O_{L^p}(\delta^{m+1}) .
 \end{aligned}}                                                     \tag{3}
$$
$o_R(1)$ 在给定旧表和本步参数以后趋零，对全部 $a,b$ 一致。其余常数依立方、$m,p,c_0,C_0$ 及固定倍率，不依赖旧表。可把 $m$ 先选得任意大，再按需把差的级数截短。特别地，
$$
 \boxed{\quad
       \int(P_X-P_Y)^2\,dz\,d\Gamma
         =\frac{\rho^4}{18}\|\widehat T_X-r^2\widehat T_Y\|_2^2
                          +O(\delta^3),
             \qquad T_i=-D^3 Q_i(0).
 \quad}                                                            \tag{4}
$$
若前 $l-1$ 项张量为零，首个可能项的平方为
$\rho^{4l}\|\widehat{\mathcal A}_{r,2l+1}\|_2^2/[(2l+1)(2l+1)!]$。
这里须区分某一组固定费用权给出零张量，和与报告一起变化的权在许多步都给出零张量。

## 所有槽之间的对称性

先把 $a+b$ 调成一。仍用[一次复制 (9)](decision.md)的基准耦合，将每个候选读数记为 $g'$。在原格每个旧表的位置 $l$，令 $g_l$ 是固定其它读数后按旧预算放大的同一函数。定义
$$
     u_i(z)=\frac{1}{N|C(z)|}\sum_{l\in C(z)}\ell_i(g_l),
                        \qquad 0\le u_i\le1,\quad i=X,Y .
$$
它们在每小区为常数，只读基准耦合的表坐标。切记这里两个 $u_i$ 都用 $g_l$，第二个未取互补。原下盖在任一固定允许读数上的积分为
$$
          b+\int(a\,u_X p_X-b\,u_Y p_Y)\,dz\,d\mathbb P_{\rm base}.
$$
$p_i$ 为[一次复制稿](decision.md)的原标记高斯密度，预先对 $z$ 所在区取平均。$u_i$ 与 $p_i$ 在基准耦合下不独立。

取任意固定 $n\ge1$，下面使用偶数 $n$。给出两个核 $B_i(z;z_1,\ldots,z_n)$，对后 $n$ 个位置各带一个二元报告分量，按该分量与空间变量一起对称。首个 $z$ 暂无报告分量。记
$$
       A_X^0=A_X,\qquad A_Y^0=A_Y/\lambda_R.
$$
若核满足
$$
   \operatorname{Sym}\left[
                  a A_X^0\otimes B_X-b A_Y^0\otimes B_Y\right]=0,  \tag{5}
$$
其中 $\operatorname{Sym}$ 对全部 $n+1$ 个位置及其报告分量**同时**平均置换，那么在本节下述有界条件下
$$
 \int\big(a\,u_X I_n(B_X)-b\,u_Y I_n(B_Y)\big)
                            dz\,d\mathbb P_{\rm base}=o_R(1).       \tag{6}
$$
用到的核为小区常数，二范数一致有界，并且在任两位置同属一小区的集合上，二范数趋零，对所有所用权一致。一个充分条件是它们由有限组普通 Wick 配对乘积的非负上盖投影到小区常数，再作固定有界的线性组合及对称化。确实每个配对有 $C|x-y|^{-2b_{\rm mag}}$ 上盖，$4b_{\rm mag}<3$，每个位置至多在一条配对中出现，故各乘积平方可积。用投影 Jensen 可一致去掉碰撞小区。

证明 (6)。先去掉任两位置同区的部分，$u_i$ 有界，Wiener 等距即给误差。留下的多重积分只用不同小区的独立高斯坐标 $W_C$ 的乘积。在每区用本步的基准耦合将其换成
$$
        \widetilde W_C=(N|C|)^{-1/2}J_0^{-1/2}
                                      \sum_{l\in C}F(Y_l).
$$
$J_0$ 可逆由 (1)，本步极限中旧表固定。按[整表等价 (9)](../../../20261211-ising-kac-fold/experiment.md)二者平方差期望为 $o_R(1)$，固定旧表时对于各区一致。换元误差在全部多重积分的二范数内仍为 $o_R(1)$。事实上用同一组不同小区的项可先按排列求和，两个不同的小区集合之间正交，因为某个区只在一侧出现且均值零。每一项内各槽依次替换，用不同区的独立性及每个坐标的二阶上盖即可。乘 $u_i$ 在这一步之后。

对不同小区 $C_0,\ldots,C_n$，$z\in C_0$，在第零槽上有
$$
   \ell_i(g_l)
       = N E_\nu\big[F_i(Y_l)g'(Y)\mid (Y_t)_{t\ne l}\big].
$$
其余 $n$ 个区已换到基准表坐标且都不读 $C_0$。因此这一项的积分等于
$$
   |C_0|^{n/2}\sqrt{N|C_0|}\,
     E\!\left[g'(Y)
       \left\langle (J_0^{1/2}e_i)\otimes B_i(C_0;C_1,\ldots,C_n),
                         \bigotimes_{l=0}^n\widetilde W_{C_l}
       \right\rangle\right],
$$
$e_i$ 是二元标准基。所有区体积都相同，$J_0^{1/2}e_i=A_i^0/(\sqrt N b_R)$，前面的系数与 $i$ 无关。按所有不同区序列求和后只留 (5) 的对称部分，恰为零。这里是在**误差估计完成后**才用这条含 $N$ 的等式，因而没有要求基准耦合误差优于 $N^{-1/2}$。这证明 (6)。

## 共同校正项

按原来的标记先验，$p_i$ 的 $n$ 阶 Hermite 张量为
$$
        M_i(z;\cdot)=
       E_{i,z}\big[(A Z)^{\otimes n}\big]
$$
再在所有位置投影到小区常数。$Z=(Z_X,Z_Y)$，只把对应层换为给定 $z$ 的第一张路径表，另层不变。原密度的该项为 $I_n(M_i)/n!$。奇阶为零。依[三槽对称化 (3)](symmetry.md)的估计和路径矩上盖，在 $L^p$ 下截到 $n=2m$ 的误差为 $O(\delta^{m+1})$，对任意固定较高有限幂也成立。张量的各分量由 $C_n\delta^{n/2}$ 乘前述 Wick 核上盖。

先在后 $n$ 个报告槽都作用 $\Pi$，把得到的
$e^{\otimes n}$ 乘一枚标量空间核，再将标量空间核按包括 $z$ 在内的全部 $n+1$ 个位置对称，所得记为 $M_i'$. 置
$$
        B=\operatorname{Sym}\big[
           a A_X^0\otimes(M_X-M_X')
                    -b A_Y^0\otimes(M_Y-M_Y')\big].
$$
当每个报告分量都沿 $e$ 时，核 $B$ 为零，因投影不改变该项，随后的空间对称已包含在外层对称内。设 $\hat D=D/\|D\|$，$\mathcal P_l$ 是将全部 $n+1$ 个分量展开在 $(e,\hat D)$ 上后只留恰有 $l$ 个 $\hat D$ 的正交投影。于是
$$
        C_n=\frac{n+1}{\|D\|}\sum_{l=1}^{n+1}\frac1l
                   \operatorname{contr}^{(0)}_{\hat D}\mathcal P_l B,
             \qquad B=\operatorname{Sym}(D\otimes C_n).             \tag{7}
$$
$\operatorname{contr}^{(0)}$ 只缩并第零槽的报告指标，保留其位置。第二式因为对称以后，某枚恰有 $l$ 个指定分量的单项式在第零槽成为其中一个的比例是 $l/(n+1)$。由 (1) 及 $a+b=1$，$\|D\|\ge c\sqrt\delta$。所以 $C_n$ 仍由相同量级 $C_n'\delta^{n/2}$ 的 Wick 核有限和上盖，允许重排位置。这正是投影时所用的条件数要求。

将 $M_i$ 换成 $M_i'+C_n$，其中 $C_n$ 对两种标记取**同一份**。由 (7)，原来与换后之差满足 (5)，故按 (6) 费用积分只差 $o_R(1)$。共同项无需单独有正号，它对两种报告密度之差没有贡献。

## 从对称空间核读出磁荷

令 $U=Z_X(f)+r Z_Y(f)$，用 (7) 所引的[路径一次导数](decision.md#正的远端标记)作用于 $U^{n+1}$，再极化。则 $M_X'$ 的标量核在 $f^{\otimes(n+1)}$ 上的值，先不写位置小区投影，为
$$
          \frac{\rho^n}{n+1}\mathcal L_X(U^{n+1}),
$$
$M_Y'$ 为 $\rho^n\mathcal L_Y(U^{n+1})/((n+1)r)$。对 $r=0$ 或 $\infty$ 时取连续延拓。两式之差的分子母函数恰是
$$
       (\mathcal L_X-r^{-1}\mathcal L_Y)(e^U)
                =(Q_X(f)-Q_{rY}(f))\, E e^U .
$$
因此 $M_X'-M_Y'=e^{\otimes n}\rho^n\widehat{\mathcal A}_{r,n+1}/(n+1)$，其中对所有位置的共同小区投影与极化及置换可交换。这给 (3) 的各项，包括首项的阶乘。

最后对每一侧把 $1+\sum_{n=2,4,\ldots,2m} I_n(M_i'+C_n)/n!$ 取正部并按总积分归一。其与一之差在任意预定有限幂下为 $O(\delta)$，故裁负所损在 $L^p$ 下至多 $C\delta^{m+1}$，只须先取充分高的固定幂估计。所得为 (3) 的 $P_i$。取 $\mathfrak J_E$ 的下确界前，可把各个 $u_i$ 仍视作基准耦合中的读数，逐样本用旧表允许类即可。按正齐次性撤去 $a+b=1$。关于费用权的所有操作都可取 Borel 可测，包括两个端点的延拓。$T_X,T_Y$ 的三次差是 (2) 在一次项已消去后的首项，按 $I_2$ 的平方规范得到 (4)。

## 边界

* (1) 未从所有早期复制中得到。若两份配平后磁荷有任一固定的不同阶，[乘积稿末节](product.md#固定失配时两个修正项的大小)给出经过 $O(\delta^{-1}\log(1/\delta))$ 步后所需的上、下盖。在这之前仍可直接用[无投影的乘积下盖](product.md)。
* (3) 中 $a,b$ 的改变会改变报告方向，故不能在迭代中强行固定 $r$。后文[主值上盖](principal.md)在该非线性递推上使用固定的正齐次比较函数。
* 条件 (1) 和本页的线性代数在换成不同的固定非相似坐标变换时仍可满足。这里没有从投影本身推出实际两格同律。
