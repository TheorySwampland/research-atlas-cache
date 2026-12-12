# 任意递增读数给乘积场上的两枚正测度

本稿用独立的同律副本而不要求读数本身的自旋 Fourier 系数非负。沿用[单面稿](../plane/charge.md)和 t13s [体磁荷 (2)–(3)](../../20261211-tangent-uniqueness/transport/charge.md)的远端定标。实际三维体场还用[严格上幂](../../20261211-tangent-uniqueness/rigidity/upper.md)及其输入。有限图推导直接，切线版本为条件稿。

## 有限图的单边约束

取同顶点集上的两张独立零场图 $\sigma,\tau$，第一份耦合 $J$，第二份 $K$ 满足 $|K|\le J$。$F=F(\sigma,U)$ 对第一份逐坐标递增，$U$ 是独立于两图的任意额外资料。写 $\xi_i=\sigma_i\tau_i$。对任意根 $o$，下列是 $\xi,U$ 上的非负测度，
$$
  \boxed{\quad \mu^\pm(\Phi)
         =E[(\sigma_o\pm\tau_o) F\,\Phi(\xi,U)],\qquad
              \mu^\pm(1)=E[\sigma_o F].\quad}                      \tag{1}
$$
因为给定 $\xi,U$ 后，$\sigma$ 的条件键是 $J_{ij}+\xi_i\xi_j K_{ij}\ge0$。条件律零场，根插入是 $(1\pm\xi_o)\sigma_o$，故用 FKG 即得。可见 t13s [乘法分解 (4)](../../20261211-tangent-uniqueness/transport/dynamics-ratio.md)的条件律。若另有 $H-F$ 对第一份递增，上面两份正测度又分别被 $H$ 对应的正测度支配。

在两层同图时，令 $A\subset V$，$G(A)=E\prod_{i\in A}\sigma_i$，$m(A)=E[F\prod_{i\in A}\sigma_i]$。具体地，
$$
           \mu^+(\xi_A)=m(A\triangle\{o\})G(A)
                                      +m(A)G(A\triangle\{o\}).
$$
写 $m_i=m(\{i\})$，用 $\mu^+$ 对 $Z=\sum w_i\xi_i$ 用 Cauchy。有
$$
 \left(\sum_i w_i m_i G(o,i)\right)^2
       \le E[\sigma_o F]\sum_{i,j} w_i w_j G(i,j)
                                       E[\sigma_o F\sigma_i\sigma_j].
                                                                    \tag{2}
$$
不要求 $w_i$ 非负。取原格自由极限，再以 $G(0,o)^2$ 除并送远，得
$$
         \left(\sum_i w_i m_i\right)^2
               \le \ell(F) \sum_{i,j} w_i w_j
                                      G(i,j)\ell(F\sigma_i\sigma_j).
                                                                    \tag{3}
$$
特别地对任意递增 $F$，矩阵 $[G(i,j)\ell(F\sigma_i\sigma_j)]$ 半正定。对称地 $\mu^-$ 于奇次上翻号即可。式 (3) 不含[三访稿](third.md)的外图，代价是在二次式中留下了标记与对角项。

## 三维体场上的乘积

现在用同一条实际切线的两份独立体场 $X,Y$，用相同磁场单位。取有界紧支连续体窗 $w$。置
$$
               V(w)=\int w(x) X(x)Y(x)\,d^3x .
$$
右侧定义为先以半径 $h$ 的光滑概率窗分别平滑两场再作乘积积分的二次极限。由两层独立，两个平滑版本的配对等于各自二点的乘积所给的双积分。远离对角时逐点收敛，两点距离 $r$ 处的乘积上盖是 $C(1+r^{-4b_*})$，$b_*<3/4$，故为二次 Cauchy。确实单层卷积核在距两半径之和的两倍以外用滑动二点界，以内用较大半径的有界密度。原格采用同一格胞，在每胞内用两场的格胞值直接求积，与双平滑的混合配对也有相同可积上盖。故真格乘积连同两层场联合依律收敛到上述读数，二次矩收敛。对固定的偶数 $m$，乘积的 $m$ 次矩有统一上盖。对两层分别用 Wick，各对所给配对乘积用 Cauchy 分开，平方后每层是若干互不重合的二点平方，逐对可积。故也有所有固定阶联合矩收敛。这里说的是三维体的乘积，未对二维面作乘积。

设 $F=F(X,U)$ 为局部递增柱函数，允许将场用非负体窗或面窗读取，对这些有限坐标递增。$U$ 与两场独立，可为额外的一份场。假设所用柱坐标函数连续且至多多项式增长，外部随机性亦有足够的固定矩。则对 $V$ 和 $U$ 的有限维有界非负测试，
$$
       \boxed{\quad
           \mathcal L_X\big[F\Phi(V,U)\big]
               \ \ge\ \left|\mathcal L_Y\big[F\Phi(V,U)\big]\right|.
            \quad}                                                  \tag{4}
$$
这里 $\mathcal L_X$ 指先对另外的独立变量求期望。两边都可先作联合有界窗内的估计。事实上将 (1) 的根送远取原格磁荷，再按真实场单位除，有限组有界连续测试的极限由远端一致误差及联合收敛给出。对面窗用非负格权的平面迹近似。随后由正测度或单调类延到有界可测测试。若 $U$ 只有可测性，先对每个固定 $U$ 使用，再按其律积分即可。

两侧的和、差各给总质量 $p=\mathcal L_X F$ 的正测度，故对于任意有号或复测试有
$$
             |\mathcal L_Y[F\Phi(V,U)]|
                     \le p\|\Phi\|_\infty .                         \tag{5}
$$
例如 $\Phi=e^{iV(w)}$ 的上盖与频率、窗形无关。若 $H-F$ 对 $X$ 递增，(4) 的正测度也分别受 $H$ 的支配。

## 消失读数的一个后果

假定存在固定 $H$ 使 $F$ 及 $H-F$ 均递增于 $X$。令 $\Phi=V(w)$。 由上面的支配与 (5) 的正测度证明，对每个 $l>1$，
$$
 \boxed{\quad
   |E[F X(w)]|
        \le (\mathcal L_X F)^{1-1/l}
                       (\mathcal L_X[H|V(w)|^l])^{1/l}.
       \quad}                                                       \tag{6}
$$
事实上 $\mathcal L_Y[F V(w)]=E[F X(w)]$。可先用平滑积，给 $Y$ 的每枚质量一概率磁窗作远端配对，再用已证的二次与高矩逼近。正测度对 $|V(w)|^l$ 的两项在 $\mathcal L_Y$ 下都为零，因而 Hölder 后得到相同的右侧。若 $H=X(f)$，$f$ 非负，则对 $l=2$，(6) 右端的第二项平方等于
$$
         \iint w(x) w(y) K(x,y)\,
                  \mathcal L_X[X(f)X(x)X(y)]\,d^3x\,d^3y ,
$$
其中 $K$ 是体二点。$w$ 有号时保留整体二次式，非负时可用远端四点上盖将最后一项换成
$$
              \left(\int f\right) K(x,y)+(Kf)(x)+(Kf)(y).
$$
对固定紧支光滑窗，上盖有限。在一固定有界域内取 $F_j$ 及 $H-F_j$ 都递增，$\mathcal L_X F_j\to0$ 时，因而 (5) 中的全部固定有界测试配对均趋零，尤其 $E[F_j X(w)]\to0$。

这里的正性同时保留了整个额外记录 $U$。但 (6) 允许 $F_j(X,U)$ 逐渐只读 $U$，单独不能排除[保序拆分](../../20261211-tangent-uniqueness/rigidity/partition.md)，也未比较两份不同格宽下的梯度分配。
