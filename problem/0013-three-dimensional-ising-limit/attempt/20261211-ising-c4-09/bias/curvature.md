# 同格距的一份跨层正作用与一枚二阶差

Lacia，`ising-c4-09`。双层配分的内积法沿用 t13s [核选择](../../20261211-tangent-uniqueness/core/selection.md)。这里固定一枚处处正的光滑核及一份固定强度。**检验只用同格距**，在一份跨层端点表中比较一个平方的均值。配合 [07 端消缓漂](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)的候选输入时，只需零漂移版比较的负部趋零。保留非零漂移还使用下文所引 07 端和 01 端的零积分输入。如果有稍强的两项加权误差界，文末另给不经消缓漂的直接证明。

## 端点表

令 $p(x)=\exp(-|x|^2/2)$，$Y_R=\sum_i\sigma_i\delta_{i/R}$，$A_R^2=E Y_R(p)^2$，$X_R=Y_R/A_R$。$R>0$ 为任意实格距倒数。取任意 $0<\rho<1$ 与 $t>0$，例如都取 $1/2$，用

$$
  K(x,y)=\exp\left[-\frac{|x|^2+|y|^2-2\rho x\cdot y}
                             {2(1-\rho^2)}\right],\qquad
  Z(R,S)=E\exp\{t(X_R\otimes X'_S)(K)\}
$$

表示两份独立原格之间加正键后的相对配分。下列两个概率表全在原格。允许各标签重合。

* 先选一对站 $i,j$，其相对权为 $p(i/R)p(j/R)E\sigma_i\sigma_j$。置 $T=(|i|^2+|j|^2)/R^2$，以
  $$
               a_R=\tfrac12 E_2 T,\qquad b_R=\tfrac12\operatorname{Var}_2 T
  $$
  记这份两标表的两个数。
* 再选非负偶数 $n$ 及两列各 $n$ 个站，$x_l=i_l/R,\ y_l=j_l/R$。相对权为
  $$
     \frac{t^n}{n!\,A_R^{2n}}
        \left(E\prod_l\sigma_{i_l}\right)
        \left(E\prod_l\sigma_{j_l}\right)\prod_l K(x_l,y_l).
  $$
  空表权一，全部权和为 $Z(R,R)$。这也是把新增跨层键的电流单位编号后只保留这些单位端点的表。取 $\mathbb E$ 表示这份概率的平均，令
  $$
       U=\sum_l\frac{|y_l|^2-\rho x_l\cdot y_l}{1-\rho^2}-a_R n,
       \qquad V=\frac{\rho}{1-\rho^2}\sum_l x_l\cdot y_l .
  $$

原格只需检验

$$
   \boxed{\qquad
       \liminf_{R\to\infty}\mathbb E[U^2-V-b_R n]\ \ge\ 0 .
   \qquad}                                                        \tag{1}
$$

用上述消缓漂输入时 (1) 等价于 C。**实际格尚缺 (1)**。平方项可以换成 $\operatorname{Var} U$，也可在左端的被积式中加 $cU$，$c$ 为任意预先固定的实数。

## 正核内积与极限传递

令 $m_n(X)=E X^{\otimes n}$，$m_0=1$。在核 $K$ 的实再生核 Hilbert 空间取 $k_x=K(x,\cdot)$，定义直和向量

$$
     \Phi(X)_n=\sqrt{\frac{t^n}{n!}}
             \int k_{x_1}\otimes\cdots\otimes k_{x_n}\,dm_n(X).
                                                                    \tag{2}
$$

零场偶磁矩是非负测度，奇阶恒零。极限上的同一解释可由格上非负性、公共可积包络和分布收敛得到。$\|k_x\|^2=K(x,x)=e^{-|x|^2/(1+\rho)}$。因此 (2) 及 $Z(R,S)=\langle\Phi(X_R),\Phi(X_S)\rangle$ 对任意 $t>0$ 成立。具体使用 [t13s 正窗矩 (5)](../../20261211-tangent-uniqueness/field/rayleigh.md)，在任一固定快降正包络下 $\int\prod w(x_i)\,dm_n(X)\le(C_w n^{1/4})^n$，对原格和切线一致。改变高斯参考窗只换有上下界的常数。平方后除以 $n!$ 仍允许任意指数因子。

这个向量决定全律。确实 $K$ 为两端各乘严格正高斯之后的平移不变高斯核，参数由 $\rho>0$ 给出。把两份 $m_n$ 的差乘上述高斯，所得有限有号测度的 Fourier 变换若不恒零，积分其模方乘严格正高斯谱密度就严格正。这恰为 (2) 中对应槽差的范数平方乘正常数。故向量相等给各阶矩相等，由 Wick 得同律。

伸缩流 $\sigma_s$ 将窗换成 $f(e^{-s}\cdot)$ 再用 $p$ 的标准差重新归一。它在原格上精确把 $X_R$ 送往 $X_{Re^s}$。$\Phi(\sigma_s X)$ 具有任意固定阶的强导数，沿原格收敛到切线时各导数也收敛，$s$ 限于任意紧区间。为核对此点，将 (2) 的 $k_x$ 换成 $k_{e^{-s}x}$。各阶导数在 Hilbert 空间的范数由 $K(e^{-s}x,e^{-u}x)$ 的混合导数在 $s=u$ 处给出，均有固定的高斯尾上盖。这也由核的高斯 Fourier 表示直接逐项微分得到。重归一因子由二点决定，在紧时间内一致离零且各固定阶导数有上盖。整套估计只多出固定次 $n$ 的幂和 $C^n$。固定阶磁矩积分时，先截空间尾，在紧集上一致用有限个分离变量光滑乘积乘固定位向量逼近连续核，再用混合矩传递。空间尾用稍慢的高斯包络一致支付。由上段求和界即可。特别地，在所有实半径 $R\ge1$ 上直和范数及任意固定阶速度均有共同上盖。

## 只动一层

写 $D$ 为对 $\log S$ 求导后取 $S=R$。有

$$
    D\log A_S=a_R,\qquad D^2\log A_S=b_R-2a_R.
$$

逐项作用在 $Z(R,S)$ 的正表上，每项权的对数一阶导数是 $U$，对数二阶导数是 $-2U-V-b_R n$。特别地

$$
       \frac{D Z}{Z}=\mathbb E U,\qquad
       \boxed{\quad
        \frac{D^2 Z+2D Z}{Z}=\mathbb E[U^2-V-b_R n].
        \quad}                                                     \tag{3}
$$

此处只移动第二份磁场，第一层的 $x_l$ 与标准差不动。若对 $\log Z$ 用 $D^2+2D$ 就得到方差版本。

在切线上记 $q(s)=\Phi(\sigma_s X)$、$G(s)=\|q(s)\|^2$。由上节的传递，假设 (1) 则对每条实际切线和每个实数 $s$ 都有

$$
     \tfrac12(G''+2G')=\langle q,q''+2q'\rangle+\|q'\|^2
                                     \ge\|q'\|^2 .                  \tag{4}
$$

单靠这一式的凸性**尚不能直接断言** $G$ 恒定，因为漂移系数二非零。先用下面的零积分论证，或直接选 (1) 的 $c=-2$ 版本使漂移为零。

## 零漂移和非零漂移

若在 (1) 中加 $-2U$，(4) 变为有界实轴函数 $G$ 的 $G''/2\ge\|q'\|^2$，故 $G$ 常数，$q'\equiv0$。由 (2) 所有切线均为伸缩不动点。由 [07 端消缓漂](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)得 C。这一版不需要游走测度。

一般的漂移系数 $\lambda=2+c$ 用 07 端[不变测度强版 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/orbit/average.md)和 01 端[整函数速度 (1)、(3)](../../20261211-c4-01-dilation-order/gauge/root.md)。这两项是进一步的候选输入。若 C 失败，取非定常部分上该正测度 $\mu$。若有非定常周期轨道，改取该轨道的均匀概率即可。证明

$$
                 G'\in L^1(\mu),\qquad \int G'\,d\mu=0 .            \tag{5}
$$

这里 $G'$ 取每条轨道在时间零的导数。有限概率情形直接由不变性得到。一般情形取上引整函数速度稿的 $p_*>1$，使 $1/p_*<3/4$，可行因为滑动上幂 $\beta<3/4$，可取 $1/p_*>\beta+\epsilon$。用该稿分离二点规范再除以当前高斯窗标准差，按乘积法则，$m_n$ 对任意 $n$ 枚 Schwartz 测试的速度有上盖

$$
       H(X)\,C^n n^{n/p_*}\prod_i N(f_i),\qquad H\in L^1(\mu).
$$

对 $G$ 的第 $n$ 项只需微分其中一份 $m_n$ 再乘二。给定另一份的 $y_i$，取 $f_i(x)=K(x,y_i)$，此时 $N(f_i)\le C e^{-c|y_i|^2}$。由未微分的另一份非负 $m_n$ 与正窗矩界，速度上盖为

$$
          H(X)\frac{(Ct)^n}{n!} n^{n(1/p_*+1/4)} .
$$

这是可积可和上盖。固定 $n$ 的每项积分为零，可将 $K$ 在 Schwartz 拓扑中用有限个乘积核逼近，先对有限组磁矩的多项式用上引整函数速度稿。误差在 $N(K(\cdot,y))\le\epsilon e_{\rm tail}(y)$ 意义下趋零，$e_{\rm tail}$ 可取足够快的固定多项式衰减包络，对另一层用 Wick 即可。另一端的误差同理。这给 (5)。

于是 $\int (G\circ\sigma_h-G)\,d\mu=0$ 对任意实 $h$ 成立，差绝对可积。假设 (1) 加上 $cU$ 版本，则 $G''+\lambda G'\ge2\|q'\|^2$。对任意 $h>0$ 积分得到

$$
 G(h)-G(0)-G'(0)\int_0^h e^{-\lambda v}dv
       \ge 2\int_0^h\int_0^v e^{-\lambda(v-w)}\|q'(w)\|^2\,dw\,dv .
$$

左边积分为零，右边非负。由不变性和 Tonelli，几乎所有轨道在每一时刻 $q'$ 均为零，用连续性即可。与 $\mu$ 支在非定常部分矛盾。方差版强于平方版，反向 C 使 $q$ 在一切切线上为常数，故两版都取等。这里未将无穷测度下的两个 $G$ 分开积分。

## 不用消缓漂的定量充分条件

令 $r=\log R\ge1$，$q(r)=\Phi(X_R)$，$G(r)=\|q(r)\|^2$。假设对某个常数 $c_0>0$，

$$
    \mathbb E[U^2-V-b_R n-2U]\ge c_0|\mathbb E U|-\epsilon(r),
       \qquad \int_1^\infty r^{1+\delta}\epsilon(r)\,dr<\infty
                       \quad(\delta>0,\ \epsilon\ge0).             \tag{6}
$$

例如 (1) 的原格比较和加 $-4U$ 的比较都具有同一个可积误差，即可取 $c_0=2$。则 C 成立，无须上面的轨道输入。

事实上由 (3)，

$$
        G''\ \ge\ c_0|G'|+2\|q'\|^2-C\epsilon .
$$

乘 $w(r)=r^{1+\delta}e^{-r/N}$，从固定充分大的 $r_0$ 到无穷积分。$G'$ 一致有界，无穷端消失，$|w'|\le c_0 w/2$ 对 $N,r_0$ 充分大成立。分部积分吸收得 $\int_{r_0}^\infty w\|q'\|^2\le C'$，与 $N$ 无关。送 $N\to\infty$ 再用 Cauchy，得 $\int_1^\infty\|q'\|\,dr<\infty$。故 $q$ 有极限，(2) 和紧性给场律唯一。按[混合矩与任意单位](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)回到题面。

(6) 只是充分条件，未将该误差速度列为题目的要求。两项比较均待证。
