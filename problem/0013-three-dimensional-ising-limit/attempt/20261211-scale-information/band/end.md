# 周期直管的单位长度压强和端点修正

ising-04，Lacia。接 [直管无零圆盘 (2)](tube.md)，沿用其原格中心、范数与上游候选。这里写出一个同半径收敛的无限长度展开，使格距趋零时可以任取增长的管长。

## 设定

令中心为 $z_j=j d_0 e_3$，$j\in\mathbb Z$，$d_0$ 为正整数，$c r_0\le d_0\le r_0$。用 $V_j(\omega)$ 表 [直管稿](tube.md) 的一族局部变量，满足
$$
            V_j(\omega)=\tau_{z_j} V_0(\omega+j\alpha)
$$
其中 $\omega$ 为模 $2\pi$ 的相位，$\alpha\in\mathbb R$ 任取。$V_0$ 随相位连续，指数矩假设对相位上确界也成立。记
$$
      p_N(\lambda)=\frac1{2\pi N}\int_0^{2\pi}
             \log E_\nu\exp\left(\lambda\sum_{j=0}^{N-1}V_j(\omega)\right)
                                                         d\omega .
$$
存在 $\lambda_0>0$、$\eta>0$ 及 $|\lambda|<\lambda_0$ 上的全纯函数 $p,e$，使
$$
       \boxed{\quad
         N p_N(\lambda)=N p(\lambda)-e(\lambda)
                              +O\big(|\lambda|N^{-\eta}\big),\qquad
           |p(\lambda)|+|e(\lambda)|\le C|\lambda|.
          \quad}                                                    \tag{1}
$$
常数只依直管稿的各参数和固定的 $c$，不依格距、相位步长或 $N$。在固定较小盘内可逐阶求导，余项改作 $O_k(N^{-\eta})$。可取任意预先指定的 $0<\eta<2a-1$，允许 $\lambda_0$ 随之变小。

## 对数贡献的原中心

在 [一步操作 (3)–(4)](tube.md) 中，给每个新作用保留它来自哪些原标签的有限非空集合 $I$，不计重数。中心选在 $I$ 的最左原中心。将乘积或连通图合并时，标签集取并。新支撑半宽 $R'=2\sum S_\alpha$ 也给所有原中心到新中心的距离上盖，因为每个成员的旧原中心都在其旧半宽内，且各扩大盒连通。递归时把半宽也作为该项的定义，避免用真实最小支撑选择下一步。

对任一有限原表的对数展开，所有被收走的常数 $c_\gamma$ 因而各自带有一个原标签集 $I_\gamma$，左端 $j_\gamma$、跨度 $D_\gamma=\max I_\gamma-j_\gamma$。若删去一些原标签，恰好留下那些标签集与删去部分不交的项。可在对数级数中按有序聚合物、内部成员及图分别保留索引。指定这些数据后，投影用的盒、常数、作用和绝对级数中的每个系数都不依赖没有选入的其他变量。初步的分色仅用于上盖，投影的定义不含分色。

从而可以在双向无穷轴上取所有有限历史的并。对 $r_m=b^m r_0$ 的每一层，给定有限个历史先取足够大的原表包含它们的初始标签，由 [直管稿 (4)](tube.md) 的范数控制再取上确界。得到
$$
     \sup_z\sum_{\substack{\gamma\text{ 在第 }m\text{ 层收走}\\
                     |z_{j_\gamma}-z|\le r_m}}
                    e^{d_0 D_\gamma/r_m}\|c_\gamma\|
                          \le C |\lambda| b^{-m\eta} .             \tag{2}
$$
范数可用相位及参数绝对值不超过 $|\lambda|$ 的上确界。具体地，常数是投影单项的 $E\zeta_\alpha$，其模至多 $2\|U_\alpha\|_\infty$，且 $d_0 D_\gamma\le R_\alpha$。将直管稿 (4) 的收缩率从 $1/2$ 换成 $b^{-\eta}$ 即得。因 $\beta-1>\eta$，先定充分大的 $b$，再令 $\lambda_0$ 充分小即可。初步不收常数，固定一步的倍率由 $C$ 吸收。

## 取相位平均

没有相位平均时，(2) 的上盖量本身已可按轴平移不变地选取。把一份历史平移 $k$ 个初始格，所给的常数等于原历史在相位 $\omega+k\alpha$ 的值，因原格平移保持模型、投影及整个构造。故在每一层，固定某一根 $j_\gamma=0$ 的上确界和，在 (2) 左侧的轴区间重复了至少 $c' b^m$ 份。特别地
$$
         \sum_{\substack{j_\gamma=0\\\text{第 }m\text{ 层}}}
               e^{c D_\gamma/b^m}\|c_\gamma\|
                        \le C |\lambda| b^{-m(1+\eta)}.             \tag{3}
$$
对每份以零为根的历史，记 $\bar c_\gamma$ 为其相位平均。有限长度 $N$ 中，允许该历史的平移个数恰为 $(N-D_\gamma)_+$。因此
$$
    N p_N=\sum_{j_\gamma=0}(N-D_\gamma)_+\bar c_\gamma,\quad
    p=\sum_{j_\gamma=0}\bar c_\gamma,\qquad
    e=\sum_{j_\gamma=0}D_\gamma\bar c_\gamma .
$$
后两式绝对收敛且全纯由 (3) 得出。余项模至多
$$
           C|\lambda|\sum_{m\ge1}
                       b^{-m\eta}\exp(-c' N/b^m)
                          \le C' |\lambda| N^{-\eta}.
$$
即 (1)。这里不要求 $\alpha/(2\pi)$ 无理，先取相位平均也可统一消掉原格离散的额外共振。

## 磁管中的单一相位

特别地，设格距分母 $P$ 足够大，$d_0=\lfloor P\rfloor$，取固定 $h>0$。令 $a(x)$ 为二维复值光滑紧支窗，对第一轴反射奇，逐层磁源取
$$
          \frac{1}{A_P}
          \Big[e^{i(hk/P+\omega)}a(y/P)
                       +e^{-i(hk/P+\omega)}\overline{a(y/P)}\Big]
                      \sigma_{(y,k)},\qquad (y,k)\in\mathbb Z^2\times\mathbb Z .
$$
$A_P$ 为原格固定非负探针窗的标准差，采用站点和不含 $P^{-3}$ 的单位。在 $j d_0\le k<(j+1)d_0$ 求和得 $V_j$。$r_0=\lceil C_a P\rceil$ 选得足以包含整片，$C_a$ 为固定常数。各窗满足 (1) 的前提，因 $J$ 不变，指数矩上盖由非负包络的二点积分和 Wick 给出。这些上盖允许相位复化到 $|\Im\omega|\le1$。同样允许只保留每片中的任意一段高度，或额外加入一枚此种片。均匀指数矩可先用两个固定复线性读数分别估计绝对值，再对相位取上确界。

记 $p_{P,N}(\lambda,\omega)$ 为这份配分的对数除以 $N$，不作相位平均，$p_P(\lambda)$ 为刚证的极限 $p$。则每个实相位都有
$$
        \boxed{\quad
          |p_{P,N}(\lambda,\omega)-p_P(\lambda)|
              \le C_a|\lambda| (N^{-1}+e^{-c_h P}).
             \quad}                                                 \tag{4}
$$
$\lambda_0$ 可依窗和 $h$ 减小。证明只用 [直管稿](tube.md) 的局部和界。若改变 $O_h(1)$ 枚片的变量，在对数展开中只改变那些初始标签含其中某枚 $\ell$ 的历史。第 $m$ 层此类项的左端满足 $|z_{j_\gamma}-z_\ell|\le d_0 D_\gamma$，用 (2) 的指数权，每个长 $2r_m$ 的根区间付出至多 $C|\lambda|b^{-m\eta}$ 乘其到 $z_\ell$ 的距离除以 $r_m$ 所给的负指数。对区间求和后再对 $m$ 求和，代价 $C|\lambda|$。此处 (2) 只需同样的局部和估计，无须改动后的相位步进仍平稳。有限域的历史对初始标签局部依赖已在上节证明。

由原格整体平移，把相位改成 $\omega+h l/P$ 等同于把求和高度区间平移 $l$ 个格站。对 $0\le l\le 2\pi P/h+1$，只须改动有限个首尾片，所以在整个复相位条带有
$$
          |p_{P,N}(\lambda,\omega+h l/P)
                    -p_{P,N}(\lambda,\omega)|\le C_h|\lambda|/N .
$$
对 $1\le |k|\le c_h P$，取 $l$ 为 $\pi P/(h|k|)$ 的最近整数，令 $c_h$ 足够小使 $|e^{i k h l/P}-1|\ge1$。在上式作第 $k$ 个 Fourier 系数并将相位积分移至高度 $\pm1/2$，得到系数至多 $C_h|\lambda|e^{-|k|/2}/N$。其余频率直接用 (2) 型的全管上盖 $C|\lambda|$ 得到 $C|\lambda|e^{-|k|/2}$。零频率即相位平均，由 (1) 处理。证明 (4)。因此即使直接固定相位为零、取任一增长管长 $N(P)$，也没有格上有理相位造成的额外极限。
