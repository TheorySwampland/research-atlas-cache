# 在真实差表上读一个相容的有号测度

沿用[原站稿 (1)–(7)](station.md)、[两环稿 (1)–(2)](cycle.md)及 10 端[四系数独立性](../../20261211-ising-c4-10-replica-coupling/energy/plane.md)的候选输入。下文在原格上不使用任一站差表读数的实导数。若 C 失败，给出一列全表上严格正、有共同上下界的读数，在三种正律下都趋于一，有号泛函却至少按任意预定的小于 $1/2$ 的正幂发散。还缺排除这种发散的真实格估计。

## 固定局部自旋积

沿用[原站稿](station.md)的 $\ell_+,T_x^\sigma$。将原面上同一层的四个邻站记作 $y\sim_P x$。令
$$
     Z_x^\sigma=\tfrac12\sigma_x\left[
             1+\exp\left(-2\beta_c\sigma_x
                             \sum_{y\sim_P x}\sigma_y\right)\right].
$$
对于只用有限面站集 $U$ 的任意差表读数 $F$，置
$$
    \boxed{\qquad
       \nu(F)=-\tfrac12\ell_+\left[
            T_0^\sigma F(D)\sum_{x\in U}
                               |x|^2 T_x^\sigma Z_x^\sigma\right].
    \qquad}                                                        \tag{1}
$$
该式对扩大 $U$ 相容，$\nu(1)=0$，可等价地只读 $F$ 的翻号偶部。确实先在 $\ell_+$ 中用一枚面站 $o$ 作普通远端。给定 $\sigma_x$ 以外的自旋及第二层全表，若 $T_x^\sigma\ne0$，上下邻站对 $x$ 的磁场严格抵消，故
$$
       E[Z_x^\sigma F(D)\mid\sigma_{\neq x},\tau]
          =\tfrac12\big[F(D^{x,+})-F(D^{x,-})\big].
$$
$D^{x,\pm}$ 只把 $\sigma_x$ 改成 $\pm1$。$T_x^\sigma=0$ 的项本来为零，$T_0^\sigma$ 和远腿均不读 $\sigma_x$。于是可在 (1) 中把 $Z_x^\sigma F$ 换成右边的半差，无关站的项精确消失。再送 $o$ 至无穷即可。翻号与相容性都不要求 $F$ 递增。这里只用有限张差表的相容有号测度，不预设其在无限面上的总变差有限。

## 固定读数下的单环传递

用上引原站稿的 $H,H_R$，将 $F$ 取成任意固定的有限站偶差表读数。有
$$
            \boxed{\quad
    \nu(H_R F)\longrightarrow B_X(H)N(F)+M_X(H)\nu(F).
             \quad}                                                \tag{2}
$$
对足够大的 $R$，$F$ 与 $H_R$ 用站不交。半差作用在 $F$ 的部分，取固定内圈
$$
          A=-\tfrac12\sum_{x\in U}|x|^2
               (T_0^\sigma T_x^\sigma Z_x^\sigma+
                T_0^\tau T_x^\tau Z_x^\tau)F(D).
$$
此量交换偶、同时翻号奇，$\ell_1 A=\nu(F)$。用[原站稿 (6)](station.md#远端与内圈)，得 $M_X(H)\nu(F)$。

在外圈把半差换回[原站稿 (1)](station.md)中对已声明的光滑表达式取的实导数。单站 $x$ 的误差在原站稿 (7) 所用的绝对级数中，比原来多一个 $O_H(R^{-2}/c_R)$。具体地，令 $u=(R^{-2}h_i(x/R)/c_R)_i$，将全部面窗读数组成 $z$。用 $\sigma_x$ 的当前值写半差为
$$
       \frac12\int_{-1}^1
          u\cdot\nabla H\big(z+(t-\sigma_x)u\big)\,dt .
$$
减 $u\cdot\nabla H(z)$ 后再作一次线段积分，至少有两枚 $u$，其余只多固定站 $\sigma_x$ 和有界平移。两枚反号腿的单流删除保留该面站，Wick 配对到它时最多付常数，因相应宏观窗的二点行和有界。远腿直接配到它也只付常数。因此按原站稿 (7) 同样求和，误差是 $O_{F,H}(R^{-2}/c_R)=o(1)$。这就证明 (2)。

## 任意小的四枚余弦

若 C 失败，则存在一枚无尺度律实际切线 $X$。可选光滑非负紧支面窗 $h_1,\ldots,h_4$，均支于同一固定开环内，任意给定的正质量上盖和正的一致范数上盖均可满足。再选实系数 $a_i$，$\sum |a_i|\le1$，置
$$
        U(d)=\sum_{i=1}^4 a_i \cos d(h_i).
$$
可使
$$
              O_X(U)=M_X(U)=N_X(U)=0,\qquad B_X(U)=b>0 .           \tag{3}
$$
若不能，四个泛函在上述全部余弦张成上的秩至多为三。取一组非零关系，按[两环稿](cycle.md)的射线展开、极化、位置平移和去小孔，关系延至所有偶柱多项式及其位置积分。施于精确梯度，得 10 端[四个系数](../../20261211-ising-c4-10-replica-coupling/energy/plane.md)间的非零关系，矛盾。因此可取四枚给出可逆矩阵，再解线性系统及作正倍数缩小。开环只须在选出四枚窗后固定。$X$ 的存在用到 07 端[固定点选择](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)。

## 一列一致有界的正读数

按[两环稿](cycle.md)约定在同一列半径内先外后内取极限 $\lim_{\mathrm{圈}}$。令 $0<\gamma<1/2$，$t_n=n^{\gamma-1}$，
$$
           P_n=\prod_{j=1}^n(1+i t_n U_{R_j}),\qquad
             H_n=1+\tfrac14\Im P_n .
$$
其中 $U_{R_j}$ 是上节同一个模板的原格差表读数。不论半径如何，
$$
           |P_n|\le e^{n t_n^2/2}\le\sqrt e,\qquad
                           \tfrac12\le H_n\le\tfrac32 .
$$
若各环不交，把其中一环的全部输入更改，$H_n$ 改变量上盖为 $\sqrt e\,t_n/2$。由 (2)、原站稿三种乘法及 (3)，
$$
 \boxed{\begin{aligned}
      \lim_{\mathrm{圈}}\mu(|P_n-1|^2)
          &=\big(1+t_n^2\mu_X(U^2)\big)^n-1
                           =O(n^{2\gamma-1}),\qquad \mu=O,M,N,\\
      \lim_{\mathrm{圈}}\nu(H_n)&=\tfrac14 b\, n^\gamma .
 \end{aligned}}                                                     \tag{4}
$$
第一行用 $\lim_{\mathrm{圈}}\mu(P_n)=1$。第二行中每枚乘法因子在 $N_X,M_X$ 下的均值都严格为一，有号项为 $i t_n b$，故 (2) 逐项相加。复数只用于两次实线性展开，(1) 的最终读数是实的。由一致有界性，$H_n\to1$ 也在任意预先固定的有限阶范数中成立。每个 $n$ 可从同一半径列选出足够分离的有限张实际格环，同时保留三种误差和有号下界。

反之若 C 成立，对任何有共同上下界的此型非负乘积读数，取完各个固定 $n$ 的先外后内极限后，(2) 按[两环稿 (3)](cycle.md)望远镜，得到 $\Delta$ 乘两种正读数极限之差。因此只要能对这一类模板证明
$$
    \liminf_{n\to\infty} n^{-\gamma}
                  \lim_{\mathrm{圈}}\nu(H_n)\le0
$$
就有完整 C。亦可要求 $\nu$ 在每一批此类读数上有共同上界。尚未得到这一界。

## 取掉全部有号乘积

还可只读非负点权。固定半径表以后，令 $\omega_R$ 是这些环所用全部站的差记录。由[式 (1)](#固定局部自旋积)，有号密度对有限表的总变差为
$$
  \frac12\lim_{|o|\to\infty}
     \frac{1}{G(0,o)}
     E\left|\,
       E\left[(\sigma_o+\tau_o)T_0^\sigma
                 \sum_{x\in U}|x|^2 T_x^\sigma Z_x^\sigma
                             \,\middle|\,\omega_R\right]\right|.
$$
用 $E|\cdot|$ 的全变差范数约定。因表有限，绝对值可在远端极限前计算。若 C 失败，由 (4) 可令该量至少为 $c\sqrt n$，在 (4) 的构造中直接取 $t_n=n^{-1/2}$ 即可，此时只用一致有界性，不再要求纯律二次误差趋零。没有声称 C 成立时全表总变差必有界，因为所有格站读数比 (4) 的固定模板范围更大。
