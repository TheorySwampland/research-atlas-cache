# 只用一张同格端点表的方差与均值

Lacia，`ising-c4-09`。更简单的固定配分版本见[空表稿](empty.md)。本篇沿用[曲率稿](curvature.md)的候选输入，尤其 07 端[游走测度强版](../../20261211-ising-c4-07-radial-comparison/orbit/average.md)、[消缓漂](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)与 01 端[速度 (1)、(3)](../../20261211-c4-01-dilation-order/gauge/root.md)。改用一份标记参数并按跨层电流的平均标记数调节作用。这就**删去曲率稿中的两标表、混合项和参考窗单位**。结论只用一个条件，实际下界待证。

## 方差检验

$\nu$ 取三阶实对称矩阵空间内 $\|Q-I\|_{\rm HS}\le1/4$ 上的均匀概率。写

$$
   p_Q(x)=e^{-x^{\mathsf T}Qx},\qquad
   K(x,y)=\int p_Q(x)p_Q(y)\,d\nu(Q).
$$

固定任意正实半径 $R$。用以下正表选一枚非负偶数 $n$、两列各 $n$ 个原格站 $i_l,j_l$ 及 $n$ 个矩阵 $Q_l$。允许重合。令 $x_l=i_l/R,\ y_l=j_l/R$。相对权为

$$
  \frac{e^{un}}{n!}
        \left(E\prod_l\sigma_{i_l}\right)
        \left(E\prod_l\sigma_{j_l}\right)
        \prod_l p_{Q_l}(x_l)p_{Q_l}(y_l)\,d\nu(Q_l).
                                                                    \tag{1}
$$

空表权一。$u=u_R$ 由 $\mathbb E n=1$ 唯一确定。这里 $\mathbb E$ 为这张正表的归一平均，$E$ 为题定的临界自由态。即两份副本加键 $e^u K(x,y)$，对跨层无源电流的各个单位另保留 $Q_l$。**只在一侧读出**

$$
          T=\sum_l y_l^{\mathsf T}Q_l y_l,\qquad
          a=\frac{\operatorname{Cov}(T,n)}{\operatorname{Var}n}.
$$

则有条件等价

$$
 \boxed{\quad
      \text{Comparator C}\quad\Longleftrightarrow\quad
       \liminf_{R\to\infty}
                  [\,\operatorname{Var}(T-a n)-\mathbb E T\,]\ge0 .
       \quad}                                                       \tag{2}
$$

方差版的标记平均一可换成任何预定正常数。平均一时还可将方差替为 $\min_{h\in\mathbb R}\mathbb E(T-hn)^2$。点在格上直接采样，无须格胞交集。

## 固定平均数的微分

设 $r=\log R^2$，$Z(r,u)$ 为 (1) 权和，$L=\log Z$，$u(r)=u_R$。对每枚正实 $R$ 全部有限，因格上高斯权可和且自旋有界。$L_u=\mathbb E n$ 从零严格增加到无穷，由 $L_{uu}=\operatorname{Var} n>0$ 及各偶数项均非零。取另一层 $T'=\sum_l x_l^{\mathsf T}Q_l x_l$。给定 $\mathcal B=(n,Q_1,\ldots,Q_n)$，两层独立同律。置 $m=\mathbb E[T\mid\mathcal B]$，定义

$$
             F(r)=L(r,u(r))-u(r),\qquad
             D=\operatorname{Var}(m-a n)\ge0 .
$$

权对 $r$ 的对数导数是 $T+T'$，二阶是 $-T-T'$。$u'=-2a$。故

$$
 \begin{aligned}
   F'&=2\mathbb E T,\\
   F''&=L_{rr}-\frac{L_{ru}^2}{L_{uu}}\\
      &=\operatorname{Var}(T+T'-2a n)-2\mathbb E T\\
      &=2[\,\operatorname{Var}(T-a n)-\mathbb E T+D\,] .
 \end{aligned}                                                       \tag{3}
$$

最后一项是给定所有共同参数后保留的差异。若改用未中心化的最小二次矩，展开平方并利用 $\operatorname{Cov}(T-an,n)=0$，得到

$$
 \begin{aligned}
  \min_h\mathbb E(T-h n)^2-\operatorname{Var}(T-a n)
          &=\frac{\operatorname{Var} n}{\mathbb E n^2}\,
                              (\mathbb E m-a\mathbb E n)^2 .
 \end{aligned}                                                       \tag{4}
$$

## 未中心化的版本

式 (4) 中 $\mathbb E n^2$ 指 $\mathbb E[n^2]$。当标记平均为一时，空表的概率提供下述严格余量。

对方差版本，(3) 已足够。也可把 (2) 右边的方差换成

$$
  \operatorname{Var}(T-a n)+
      \theta\,\frac{\Pr(n=0)}{1-\Pr(n=0)}
                            (\mathbb E T-a\mathbb E n)^2,
                           \qquad 0\le\theta<1 .                    \tag{5}
$$

这是因为 $m-an$ 在空表上为零，其方差至少是 $\Pr(n=0)(\mathbb E T-a\mathbb E n)^2/(1-\Pr(n=0))$。若 $\mathbb E n=1$，非空表有 $n\ge2$，且 $n=4$ 概率严格正，故 $\Pr(n=0)>1/2$。而 (4) 的系数严格小于一。因此在每枚切线上，(4) 右侧确实被某个 $\theta<1$ 的 (5) 修正项上盖。于是 (2) 中的最小二次矩版本在平均一时也成立。对于一般平均数只主张方差版及 (5)。

## 实际切线传递与零积分

用高斯窗 $p_I$ 方差一的 $X$。写 $A_R^2=E(\sum_i p_I(i/R)\sigma_i)^2$。将 (1) 换为按 $X_R$ 归一的两层磁矩，同步把参数换成 $v=u+2\log A_R$，整张概率不变。极限定义同此，用 $m_n(X)=E X^{\otimes n}$ 代替两份磁矩。由[曲率稿 (2) 的证明](curvature.md#正核内积与极限传递)，各个有限阶的 $n,T,T'$ 矩和权和沿场收敛列收敛，在 $v$ 紧集上一致。各 $Q$ 一致的高斯尾可以支付位置导数或任何固定次位置幂，正窗矩至多 $(C n^{1/4})^n$。极限上每个偶数阶的权也严格正，因各 $p_Q$ 一致下盖另一枚固定正高斯，GKS 与二阶矩即可。故平均数方程的解 $v$ 收敛并有统一紧值域。相应 $L_{uu}$ 一致离零。在 (3) 中 $D$ 也可写成 $\operatorname{Cov}(T-an,T'-an)$，无须对变化中的表传递条件期望。

切线流现在记为 $\sigma_{h/2}$，将各窗 $f$ 替为 $f(e^{-h/2}\cdot)$ 再以 $p_I$ 方差一重归一。使用这条流时

$$
    J(X)=2\mathbb E T,\qquad
    \dot J(X)=2[\,\operatorname{Var}(T-a n)-\mathbb E T+D\,] .        \tag{6}
$$

因为过程中的标准差可完全吸收到 $v$ 中，(3) 在任意切线原始单位下直接计算即可。$J$ 及其导数都是切线上的连续有界读数。

假设 C 失败。若有非定常周期轨道，取其不变概率，否则用本页所引 07 端和 01 端的强版输入，在非定常部分取非零不变正 Radon 测度 $\mu$。有

$$
                       \int|\dot J|\,d\mu<\infty,\qquad
                       \int\dot J\,d\mu=0 .                          \tag{7}
$$

有限概率情形直接由不变性。一般情形按[曲率稿 (5)](curvature.md#零漂移和非零漂移)的估计，固定 $v$ 紧集，(1) 的权和及插入 $n,T$ 后的和，沿规范化流的速度有可积上盖。具体地，在给定 $Q_l$ 后，速度只动一层时该层上盖为 $H C^n n^{n/p_*}$，另一层用 $(C n^{1/4})^n$，$1/p_*<3/4$，$H\in L^1(\mu)$。插入 $T$ 只需逐一把一枚窗换成 $(y^\mathsf T Qy)p_Q(y)$，各半范数上盖统一，多付因子 $n$。再插入任意固定个 $n$ 仍可求和。

为核验 (7) 的零积分，先截至有限 $n$ 并用有限求积逼近每个 $\nu$，在同一参数区间解平均数方程。有限张表的解是有限磁矩的 $C^1$ 函数，因 $L_{uu}$ 一致离零。故这些近似的 $\dot J$ 各有零积分。求积逼近对固定 $n$ 的速度误差由 $o(1)H$ 控制，因 $Q\mapsto p_Q$ 和加二次权的窗在所需半范数连续，由多线性逐项相减即可。上盖允许对参数微分，隐函数求导给近似解及其速度收敛，速度误差同样由 $o(1)H$ 控制。这证明 (7)，没有对两个无穷积分做差。

## 为什么零速度恢复全部场律

若 (2) 右端成立，则 (6) 给 $\dot J\ge 2D\ge0$。用 (5) 时系数改成 $2(1-\theta)>0$，最小二次矩版在平均一时也有逐点严格正系数。故 (7) 给 $D=0$ 于几乎每个 $X$。由空表正权，必须有

$$
                          m=a n .
$$

在每个固定偶数 $n$ 上，给出 $Q_1,\ldots,Q_n$ 后 $m$ 是一份单层磁矩在伸缩下的对数导数。该磁矩严格正，参数依赖连续，故等式在矩阵球上处处成立。在 $n=2,Q_1=Q_2=I$ 得恢复方差规范后所扣去的每腿导数恰为 $a$。于是对每个 $n$ 与每个矩阵表，

$$
   \left.\partial_h E\!\left[\prod_{l=1}^n
                (\sigma_{h/2}X)(p_{Q_l})\right]\right|_{h=0}=0.
$$

在有理时刻用不变性和可数交，再用连续性，几乎每个 $X$ 的整条轨道在这些矩上恒定。

$p_Q$ 的线性张成稠密于中心反演偶的 Schwartz 窗。在 $I$ 处沿矩阵各方向取有限差分，得到高斯乘任意总次数为偶数的单项式，伸缩过的 Hermite 展开即给稠密性。也可把任意湮灭这些窗的偶温和分布乘上 $p_I$，所得 Fourier 变换是整函数，在零处的全部导数为零，故原分布为零。于是各时刻在全部反演偶窗上同律。对非对称的紧支窗，将其远移后加上关于原点反演的副本，所得窗为偶。由原格反演不变和[远隔解耦](../../20261211-tangent-uniqueness/field/mirror.md)，该偶窗读数趋于两份独立同律读数之和，实矩母函数的正平方根恢复单窗律。对任意实线性组合都可如此，得到全场同律。故几乎每条轨道恒定，矛盾。

## 取等校验

若 C 成立，任意切线有伸缩律，存在 $H>0$ 使不重归一时每腿倍率为 $e^{H h/2}$。在固定 $\mathcal B$ 下对 $T$ 取 Laplace 变换，给每个 $Q_l$ 乘 $1+s$ 等价于取 $e^{-h}=1+s$，故

$$
        \mathbb E[e^{-sT}\mid\mathcal B]=(1+s)^{-nH/2}
                  \qquad(s\ge0).
$$

所以 $T$ 条件律在 $n>0$ 时为单位率、形状参数 $nH/2$ 的 Gamma 分布，空表为零。条件均值与方差相等且都为 $nH/2$，$a=H/2$，(2) 的差趋零。此处只用极限伸缩律，不要求原格单位没有慢变因子。其余量词用[单位稿](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)。本稿没有证明 (2) 要求的原格方差下界。
