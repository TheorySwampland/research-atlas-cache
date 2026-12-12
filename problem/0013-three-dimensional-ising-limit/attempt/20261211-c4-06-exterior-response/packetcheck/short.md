# 短长度处的剪切波与真迹角矩的端点

Lacia，ising-06。使用[剪切波的自旋图 (1)–(6)](angular.md)、07 [近单点零质量列 (1)–(6)](../../20261211-ising-c4-07-radial-comparison/commutator/low.md)的候选前件及本端[一次密度](density.md)。末节对可无穷不变测度另用 02 [真迹角尾的中心分层](../../20261211-ising-c4-02-entropy/infinite/tail.md)及其前件。本页将其中的 $7/3$ 阶角矩取到端点，并允许任意固定次的正对数权。没有用 $Cd=0$ 或联络有普通向量代表的附加假设。

## 结论

$\Lambda^2=\mu_X(x^2)$，$M$ 为质量，$J=Mj$，$v_p$ 见[自旋图](angular.md#结论)。存在绝对常数 $C,c>0$，对每枚实际切线 $X$，$0<h\le1/2$ 有
$$
 \boxed{\quad
     \|\mathbf1_{\Lambda\le h}(2v_1-v_2)\|
            +\|\mathbf1_{\Lambda\le h}v_1\|
           \le C\exp(-c\sqrt{\log(1/h)}).
       \quad}                                                       \tag{1}
$$
这也包括负参数的反射式。没有假设单枚切线有伸缩律。

按 02 [真迹角尾稿](../../20261211-ising-c4-02-entropy/infinite/tail.md#结论)以 $m$ 表示回归平衡测度，$\int\sqrt b\,dm<\infty$，允许 $m(S)=\infty$。在以 $Z$ 平方为权的正长度表示，令 $\lambda=\Lambda$，实际位置 $x=\lambda y$，边际写成 $\lambda^{-2}d\lambda\,d\rho(y)$。则有某个 $c'>0$，
$$
  \boxed{\quad
       \int |y|^{7/3}\exp\!\big(c'\sqrt{\log_+|y|}\big)\,d\rho(y)<\infty .
       \quad}                                                       \tag{2}
$$
对伸缩不变概率成立同一结论，该情形不需中心分层。

## 一个统一的严格收缩

取 $0\le g\le1$ 实光滑偶窗，支在 $[-2,2]$，在 $[-1,1]$ 上为一，沿正半轴单调不增。记
$$
       T_a=G(g(x/a)),\qquad
       Q_{a,\delta}=\mathbf1_{\{T_a>1-\delta\}},\qquad
       P_L=\mathbf1_{\{M\le L,\ |J|\le L\}}.
$$
$T_a$ 随 $a$ 增大而增大，$Q_{a,\delta}$ 均为同一交换谱的投影。存在固定的 $0<\delta,\theta,\eta<1$，使
$$
          \boxed{\qquad
             \sup_X\|Q_{\theta,\delta} P_1\|\le\eta .
                  \qquad}                                         \tag{3}
$$
这里需要的 07 [低质量稿](../../20261211-ising-c4-07-radial-comparison/commutator/low.md#命题)有如下直接变体。若内部单位向量 $c_i$ 集中在 $M_i\to0$，并且对每个 $\epsilon>0$ 有
$$
              \langle c_i,\mu_i(|x|\ge\epsilon)c_i\rangle\to0,     \tag{4}
$$
则其在任一固定 $|J_i|$ 带中的部分趋零。该稿所列的 $\Lambda_i\to0$ 在证明中只用于以下两步。

* 在光向外波 $z(b,k)$ 上，对固定有界光滑窗 $f$，共同谱点的概率 $\rho_0$ 满足
$$
   \left|\int(f(Y+x)-f(Y))\,\rho_0(dx)\right|^2
       \le \epsilon^2\|f'\|_\infty^2
                     +4\|f\|_\infty^2\rho_0(|x|\ge\epsilon).
$$
    先送 $i$ 再送 $\epsilon$ 到零，因而 07 稿 (3) 的 $H_f j z=j(bf(Y)z)$ 仍成立。这里 $j$ 在该式表示外波嵌入。该稿[单轴降能](../../20261211-ising-c4-07-radial-comparison/commutator/low.md#一条固定轴上的降能)随后的磁点、磁乘积和应力夹取只用这一等式及质量集中。
* 在其[小角矛盾](../../20261211-ising-c4-07-radial-comparison/commutator/low.md#小角转移的矛盾)末段，$\mu_i(f)c_i-c_i\to0$ 对近零为一的非负紧窗同样由 (4) 得到。中间的窄角旋转只依赖质量和 $J$ 截断。特别若 $|J_i|$ 本来一致有界，07 稿 (5) 中取 $c_{\rm r}=c$，两侧旋转均能在小角中直接去掉。

如 (3) 失败，可取 $\theta_i,\delta_i\downarrow0$、切线 $X_i$ 及 $P_1$ 内单位向量 $w_i$，使 $\|Q_{\theta_i,\delta_i}w_i\|\to1$。于是 $\langle w_i,T_{\theta_i}w_i\rangle\to1$，故在 $|x|>2\theta_i$ 的位置质量趋零。改用 $a_i=\sqrt{\theta_i}$ 作单位，到 $\sigma_{\log a_i}X_i$ 上。此时 $M,J$ 的谱均在模至多 $a_i$ 的带上，位置读数换成 $x/a_i$，遂有 (4)。与上述变体矛盾。注意 (4) 本身未排除一份极小的概率承担很大二阶矩。

由相同换单位，(3) 在每一条切线上给
$$
             \|Q_{\theta/L,\delta}P_L\|\le\eta
                                      \qquad(L>0).                 \tag{5}
$$
只要求用新的切线时常数保持，未在同一切线上假设伸缩酉。

## 沿位置窗迭代

固定 $\delta$ 为 (3) 中的值，令
$$
      \Phi(u)=\delta^{-4}(u-1+\delta)_+^4,\qquad
      F_a=\Phi(T_a),\qquad U=2v_1-v_2,\qquad
      a_X(h)=\|F_h U\| .
$$
$\Phi$ 有三阶连续导数，$0\le F_a\le1$。若 $h'\le h$，则
$$
         0\le F_{h'}\le Q_{h',\delta}F_h,\qquad
             a_X(h')\le\|Q_{h',\delta} F_h U\| .
$$
这是同一谱上的点态次序。两步之间不需要对任何锐投影估计质量或自旋导数。

以 $h$ 为单位把 $X$ 上的 $F_h U$ 搬到 $X_h=\sigma_{\log h}X$，得到
$$
        w_h=F_1 u_h,\qquad u_h=h^{-1/2}(2v_{h,X_h}-v_{2h,X_h}) .
$$
确实按[换单位](../limit/fiber.md#变更单位)，从 $X_h$ 到 $X$ 的酉把 $v_{h,X_h}$ 送到 $\sqrt h\,v_{1,X}$，把 $G_{X_h}(g)$ 送到 $G_X(g(\cdot/h))$。记 $n=\log(1/h)\ge1$。由[自旋图 (1)](angular.md#结论)，在 $X_h$ 上
$$
             \|D w_h\|\le C,\qquad
             \|D^{-1}J w_h\|\le C(1+n)^B,
                  \qquad D=(1+M^2)^{1/2}.
$$
故对 $L\ge1$，
$$
          \|(1-P_L)w_h\|\le C(1+n)^B L^{-1/2}.
$$
先去 $M>\sqrt L$，再在剩余带去 $|J|>L$ 即可。取 $L=e^{\sqrt n}$、$h'=h\theta/L$。将 $Q_{h',\delta}$ 同样搬到 $X_h$，恰好能用 (5)。记 $b_0=\log(1/\theta)$ 和 $A_X(n)=a_X(e^{-n})$，得到
$$
            A_X(n+\sqrt n+b_0)
                 \le \eta A_X(n)+C(1+n)^B e^{-\sqrt n/2}.          \tag{6}
$$
取 $0<c<1/2$ 足够小，使 $\eta e^{c(1+b_0)}<1$。因
$\sqrt{n+\sqrt n+b_0}-\sqrt n\le1+b_0$，乘上指数权后，(6) 在 $n_{j+1}=n_j+\sqrt{n_j}+b_0,\ n_0=1$ 上迭代，给 $e^{c\sqrt{n_j}}A_X(n_j)$ 一致有界。$A_X$ 单调不增，故在全部 $n\ge1$ 成立。

在 $\Lambda\le h\sqrt{\delta/2}$ 的谱片上，$1-T_h\le \Lambda^2/h^2\le\delta/2$，于是 $F_h\ge1/16$。这证明 (1) 第一项。对第二项用
$$
         v_1=\sum_{j\ge0}2^{-j-1}
                              (2v_{2^j}-v_{2^{j+1}})
$$
的普通范数收敛，因 $\|v_{2^j}\|\le C2^{j/2}$。以 $2^{-j}$ 作单位，$j$ 项在 $\Lambda\le h$ 的范数至多
$$
         C 2^{-j/2}\exp\!\big(-c\sqrt{\log_+(1/(2^j h))}\big).
$$
在 $2^j\le h^{-1/2}$ 及其补集分别求和，至多改变 $c$ 和前置常数。得 (1) 第二项。反射保持 $\Lambda$，故负参数也成立。

## 真迹方向的三次以下尾

固定 $I=[1,2)$，$R\ge2$，依 02 [真迹尾稿](../../20261211-ising-c4-02-entropy/infinite/tail.md)写
$$
       B_R=\mathbf1_I(\Lambda)
                   \mu_X(x^2\mathbf1_{|x|>R})^{1/2},
             \qquad t_R(X)=\|B_R Z_X\|.
$$
对 $0<p\le1/4$，$pR\ge2$，有
$$
 \begin{aligned}
      \|B_R Z_p\|&\le C p^{-1}R^{-1/2},\\
      \|B_R v_p\|&\le C \sqrt p
                              \exp(-c\sqrt{\log(1/p)}).
 \end{aligned}
$$
第一式直接以[一次密度](density.md#结论)的 $C|x|^{-4}$ 上盖积分 $p^{-2}x^2$。第二式用 $\|B_R\|\le2$，以 $1/p$ 作单位，把 $v_p$ 及 $\Lambda\in I$ 换成 $\sqrt p$ 倍的 $v_1$ 及新长度在 $p I$，再用 (1)。在正长度上 $Z=Z_p+v_p$。取 $p=R^{-1/3}\exp(\delta_1\sqrt{\log R})$，$\delta_1>0$ 充分小，则对某 $c_1>0$
$$
      \boxed{\qquad
            \sup_X t_R(X)\le C R^{-1/6}
                                      e^{-c_1\sqrt{\log R}} .
            \qquad}                                                 \tag{7}
$$
上述选取先对充分大的 $R$，固定过渡段再用正长度尾即可。

总质量有限时直接平方积分。可无穷的情形，用 02 [中心分层 (7) 后的末段](../../20261211-ising-c4-02-entropy/infinite/tail.md#按单条读数分层)，取 $s=7/4$，有 $\|t_R\|_{L^{7/4}(m)}\le C_m R^{-1/6}$。故
$$
     \int t_R^2dm\le
          \big(\sup_X t_R\big)^{1/4}\int t_R^{7/4}dm
                 \le C_m R^{-1/3} e^{-(c_1/4)\sqrt{\log R}} .
$$
最后按 $\lambda\in I$ 的定义及边际规约，
$$
      R^2\rho(|y|>R)
           \le\int_1^2\!\int_{|\lambda y|>R}y^2 d\rho(y)d\lambda
           =\int t_R^2dm.
$$
取 $0<c'<c_1/4$，对 $R=2^n$ 分段求和得 (2)。没有在无穷中心上分开取两枚剪切波的无权平方积分。

**界限。** (1) 给的是对数尺度平方根的指数衰减。它在 (2) 中足以给出 $7/3$ 次矩及正权，尚未把幂指数提高到 $7/3+\epsilon$，也没有证明真迹方向为零。
