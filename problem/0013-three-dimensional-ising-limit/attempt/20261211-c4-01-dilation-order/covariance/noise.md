# 虚磁化上水平集的高斯观测

ising-01 · Lacia。候选。沿用 09 端[实背景虚角 (1)–(2)][tube]和 t13t [双流删图 (2)–(3)][delete]。下文在原格使用 t13s [有号投影 (1)–(2)][signed]与[滑动幂 (2)][power]。清洁环的小磁荷情形已有 05 端[屏障 (1)–(2)][barrier]的全正钉扎及导数估计。本稿允许观测区穿过虚源，得到截断后的水平集估计。

## 结论

在任一有限铁磁 Ising 零场图上写 $Z(z)=E e^{z\cdot\sigma}$、$a_i(z)=\partial_i\log Z(z)$、$\Gamma_{ij}(z)=\partial_j a_i(z)$、$G_{ij}=\Gamma_{ij}(0)$。令 $v\ge0$ 在首根前，$q_i=\Im a_i(\mathrm i v)$。任取概率权 $\mu$，支在 $\{i:q_i\ge m\}$，$0<m\le1$。记
$$
 H(\mu)=\left(\sum_{i,j}\mu_i\mu_j G_{ij}^2\right)^{1/2}.
$$
若 $G_{iy}\asymp L>0$ 对 $\mu$ 支撑上的 $i$ 成立，则
$$
 \boxed{\qquad
          q_y\ \gtrsim\ L\,\frac{m}{H(\mu)+m^2} .
 \qquad}                                                            \tag{1}
$$
常数只用二点可比常数。原格上 $v$ 与 $\mu$ 均有限支撑时，令 $y$ 趋无穷得
$$
 \boxed{\quad
     J(v)\ \ge\ c\,\frac{m}{H(\mu)+m^2},\qquad
     \min\{m,\sqrt{H(\mu)}\}\ \le\ C H(\mu)J(v).
 \quad}                                                              \tag{2}
$$
第二式可在第一式把 $m$ 换成左侧，因 $H(\mu)\le1$，第二式也允许 $m>1$。这里 $J(v)=\ell(\sin(v\cdot\sigma))/Z(\mathrm i v)$，$\ell$ 用零场远端二点归一。无需比较磁荷与外区距离，不要求 $\mu$ 支撑与 $v$ 分离。

## 实背景任意时的复协方差

给定当前虚窗 $u$，下两节用 $p_i^0=\Im a_i(\mathrm i u)$。对任意实 $h$ 和 $p_j^0\le1$ 的站 $j$，有
$$
 \boxed{\quad
 |\Gamma_{ij}(h+\mathrm i u)|\le C(G_{ij}+p_i^0 p_j^0).
 \quad}                                                              \tag{3}
$$
先有 $0\le\Gamma_{ij}(\mathrm i u)\le G_{ij}+p_i^0 p_j^0$，因为[删图式][delete]给二阶截断非负、未截断二点不超过零场值。固定 $j$ 以外的场，$a_i=c a_j+d$，两常数与 $h_j+\mathrm i u_j$ 无关，由二值条件化得到。条件配分非零可对删 $j$ 后的图用[虚角 (1)][tube]。随 $h_j$ 从负无穷增到正无穷，$a_j=\tanh(x+\mathrm i\theta)$，$x$ 取遍实数，令 $x=0$，则 $a_j=\mathrm i p$，由虚角 (2) 有 $0\le p\le p_j^0$。任意 $x$ 时 $|\Re a_j|\le1$，用 $p\le1$ 及双曲正切公式即可。

先设 $q=p_j^0>0$。向 $j$ 加虚角 $t$，$\tan t=1/(2q)$，$0<t<\pi/2$。由单站展开 $Z(\mathrm i(u+t e_j))/Z(\mathrm i u)=\cos t-q\sin t$ 及 $p_j^0$ 的剂量单调，$u+t e_j$ 仍在首根前。所有实背景下，
$$
        0\le\Im a_i(h+\mathrm i(u+t e_j))
              \le p_i^0+\Gamma_{ij}(\mathrm i u)/q=:D_i .
$$
在新虚角、$x=0$ 处，$a_j=\mathrm i A$，$A=(p+\tan t)/(1-p\tan t)$，有 $A-p\ge1/(2q)$。与原虚角 $x=0$ 比较给 $|\Re c|\le2qD_i$。若 $q<1/2$，有 $A>1$，在新虚角取 $\tanh x=\pm1/A$，$a_j$ 两值虚部相同，实部差为 $A+1/A$，故 $|\Im c|\le2qD_i$。若 $q\ge1/2$，在原虚角令 $x\to\pm\infty$ 即可。用 $\Gamma_{ij}=c(1-a_j^2)$ 得 (3)。$q=0$ 时可向 $j$ 加趋零的正虚角再取极限。

## 高斯实背景下的删图比

取非负权 $w_i$，假设 $p_i^0\le m\le1$ 对 $w_i>0$ 的站成立，且
$$
            m^2\sum_i w_i\le\delta,\qquad
            \sum_{i,j}w_i w_j G_{ij}^2\le\delta^2
                                                                    \tag{4}
$$
其中 $\delta$ 是充分小的绝对常数。令 $h_i=\sqrt{w_i}\,\xi_i$，$\xi_i$ 为独立标准正态，下文 $\mathbf E$ 只对高斯量平均。对任何自由删图 $D$，置
$$
 \log \frac{Z_D(h+\mathrm i u)}{Z_D(\mathrm i u)}
      =L_D+\mathrm i\phi_D,\qquad
      R_D=L_D-\tfrac12\sum_{i\in D} w_i .
$$
相位从零实场提升。删图上 $p_i^0$ 只减小。由[虚角 (2)][tube]，$\phi_D$ 是奇函数，关于 $\xi$ 的 Lipschitz 常数不超过 $m\sqrt{\sum_i w_i}$。由 (3)，$L_D$ 是偶函数，关于 $\xi$ 的 Hessian 的 Hilbert–Schmidt 范数逐点至多 $C\delta$。因此
$$
 \|\phi_D\|_4\le C m\sqrt{\sum_i w_i},\quad
 \|R_D\|_2\le C\delta,\quad
             \mathbf E e^{16|R_D|}\le C.                             \tag{5}
$$

核对指数界。对标准高斯向量 $\xi$ 及其独立副本 $\eta$，从 $\xi$ 到 $\eta$ 沿 $\xi\cos s+\eta\sin s$ 积分，位置与速度始终独立且同为标准高斯。Jensen 及对速度积分给
$$
       \mathbf E e^{t(f-\mathbf E f)}
          \le \mathbf E e^{\pi^2 t^2|\nabla f|^2/8}.
$$
二次矩也可直接用同一转动。对 $L_D$ 的各一阶导数用奇性和二次矩界，得 $\mathbf E|\nabla L_D|^2\le C\delta^2$。$|\nabla L_D|$ 的 Lipschitz 常数至多 $C\delta$，故由上式有高斯尾，给 $L_D-\mathbf E L_D$ 的二次矩及所需指数矩界。对方差换成 $s w$、$0\le s\le1$ 的同一 $L_D$，有
$$
    \partial_s\mathbf E L_D
     =\tfrac12\sum_{i\in D} w_i
        \mathbf E\Re(1-a_{i,D}^2).
$$
$\Im a_{i,D}$ 由 $m$ 控制，$\Re a_{i,D}$ 为奇函数，其高斯梯度由 (3) 控制，故
$$
    \sum_{i\in D}w_i\,\mathbf E|a_{i,D}|^2
         \le m^2\sum_i w_i+C\sum_{ij}w_iw_j(G_{ij}+m^2)^2
         \le C\delta .
$$
积分即得均值误差，证 (5)。

母图下标写 $A$。对任一 $D$，删图比的高斯均值满足
$$
 \Re\mathbf E\left(\frac{Z_D(h+\mathrm i u)}{Z_A(h+\mathrm i u)}\right)^2
      =\left(\frac{Z_D(\mathrm i u)}{Z_A(\mathrm i u)}\right)^2
          e^{-\sum_{j\notin D} w_j}\,(1+O(\delta)).                 \tag{6}
$$
因为尾因子为 $\mathbf E e^{2(R_D-R_A)}\cos(2\phi_D-2\phi_A)$，用 (5)、$|e^z-1|\le |z|e^{|z|}$ 及 $1-\cos z\le z^2/2$ 即得。特别地，每一项的实部都非负，哪怕该删图去掉了大量观测站。由[双流删图式][delete]立得
$$
 \begin{aligned}
   \Re\mathbf E\Gamma_{iy}(h+\mathrm i u)
      &\ge0,\\
   \Re\mathbf E\Gamma_{iy}(h+\mathrm i u)
      &\ge (1-C\delta)G_{iy}-\sum_j w_j G_{ij}G_{jy}.
 \end{aligned}                                                      \tag{7}
$$
第二行先把 $Z_D(\mathrm i u)/Z_A(\mathrm i u)$ 下盖为一，再用 $e^{-z}\ge1-z$。双流删掉 $j$ 的概率乘 $G_{iy}$ 恰为 $G_{ij}G_{jy}$，在删图式于零场对 $h_j$ 求二阶导，利用 $\partial_j^2\Gamma_{iy}(0)=-2 G_{ij}G_{jy}$ 即可。


此外，由同一式的虚部，对 $i$ 满足 $p_i^0\le m$，任意 $y$ 有
$$
 \|\Im\Gamma_{iy}(h+\mathrm i u)\|_2
       \le C m\sqrt{\sum_j w_j}\,(G_{iy}+m p_y^0).                  \tag{8}
$$
对每一删图将 $e^{-\sum_{j\notin D}w_j}$ 上盖为一，$e^{2(R_D-R_A)}$ 用四次矩，$\sin(2\phi_D-2\phi_A)$ 用四次矩，再以三角不等式加总。未扰动的权和正是 $\Gamma_{iy}(\mathrm i u)$，由 (3) 前的上盖即得。

## 达到门槛才撤掉该站的噪声

证明 (1)。令 $B^2=H(\mu)+m^2$，$W_i=\delta\mu_i/B^2$，各观测方差 $0\le w_i\le W_i$。置
$$
 b_i=\frac1B\left(\sum_j\mu_j (G_{ij}+m^2)^2\right)^{1/2},
 \qquad \sum_i\mu_i b_i^2\le B^2 .
$$
当前剂量 $u=tv$ 下，假定 $p_i^0\le m$ 对所有有噪声的站成立，故 (4) 可用。写 $a_i(h+\mathrm i u)=r_i+\mathrm i p_i$。对任意 $p_i^0\le m$ 的站 $i$，有
$$
       \|r_i\|_2\le C\sqrt\delta\, b_i,\qquad
       0\le p_i^0-\mathbf E p_i\le C\delta\, m b_i/B.              \tag{9}
$$
第一项由奇性、(3) 及高斯二次矩界。第二项用 (5) 证明中的方差插值，记 $\mathbf E_s$ 表方差 $s w$。有
$$
 -\partial_s\mathbf E_s p_i
    =\sum_j w_j \mathbf E_s\big[p_j\Re\Gamma_{ij}
                                     +r_j\Im\Gamma_{ij}\big].
$$
这由 $\partial_j^2 a_i=-2a_j\Gamma_{ij}$ 得到。括号的均值绝对值由 (3)、(8) 与第一项上盖于
$$
       C\left(m+\delta\,m b_j/B\right)(G_{ij}+m^2).
$$
用 $\mu$ 作 Cauchy–Schwarz，积分得到上侧。下侧为[虚角 (2)][tube]。

从 $t=0$ 到 $t=1$，每一观测站 $i$ 初始方差 $W_i$，在 $\Im a_i(\mathrm i tv)$ 首次达到 $m$ 时把其方差减到零，以后保持为零。并列时逐一撤去。考察
$$
                       Y(t,w)=\mathbf E p_y.
$$
固定方差的每段由 (7) 有 $\partial_t Y=\sum_j v_j\Re\mathbf E\Gamma_{yj}\ge0$。撤去第 $i$ 站时 $p_i^0=m$。由 (7)–(9)、(3) 及 $p_y^0\le q_y$，整个撤去过程中
$$
 \begin{aligned}
 -\partial_{w_i}Y
    &= \mathbf E[p_i\Re\Gamma_{iy}+r_i\Im\Gamma_{iy}]\\
    &\ge m\big((1-C\delta)G_{iy}-\sum_jW_jG_{ij}G_{jy}\big)
               -C\delta\,\frac{m b_i}{B}\,(G_{iy}+m q_y).
 \end{aligned}                                                      \tag{10}
$$
这里以 $m$ 代 $p_i$ 时，用 $p_i\le m$、(9) 的均值误差及 (3) 的逐点界。所有微分均先在有限图上进行。固定首根前闭段，任意实背景下的归一条件配分模有严格正下界，故取高斯均值与所用微分可交换。

起始 $Y=0$，终点所有噪声已撤，$Y=q_y$。将 (10) 各乘 $W_i$ 后求和，用 $\sum\mu_i b_i\le B$、$\sum_{ij}\mu_i\mu_jG_{ij}\le H(\mu)$ 得
$$
             q_y\ge \frac{\delta m}{B^2}
                    \big(c_0 L-C\delta(L+m q_y)\big).
$$
取 $\delta$ 足够小，因 $m^2/B^2\le1$，移项即得 (1)。自由耗尽传到原格时可先将门槛略减，保持有限支撑的严格不等式再取极限。固定支撑送 $y$ 趋无穷，$G_{iy}/G_{0y}\to1$，故有 (2)。

## 含源区的截断体积界

在三维原格一个 $Q_R$ 内任取
$$
        S_\tau=\{i\in Q_R:q_i\ge\tau g_R\},\quad
        f_\tau=|S_\tau|/|Q_R|,\quad
        \epsilon=g_R J(v).
$$
记 $\beta<3/4$ 为滑动上幂。若 $f_\tau>0$，对 $S_\tau$ 取均匀权，按距任一站最近的 $|S_\tau|$ 个位置上盖，得
$$
               H(\mu)\le C g_R^2 f_\tau^{-2\beta/3}.
$$
确实在半径 $|S_\tau|^{1/3}$ 内用 $G_{ij}^2\lesssim g_R^4(R/(1+|i-j|))^{4\beta}$，外部同一上盖可直接取该半径的值。由 (2)，分 $\tau g_R\le\sqrt{H(\mu)}$ 与相反两种，得
$$
 \boxed{\qquad
             f_\tau\ \le\
             C\left[(\epsilon/\tau)^{3/(2\beta)}
                            +\epsilon^{3/\beta}\right] .
 \qquad}                                                            \tag{11}
$$
特别地对 $1\le p<3/(2\beta)$，当 $0<\epsilon\le1$，
$$
        \left(\frac1{|Q_R|}\sum_{i\in Q_R}
              \min\{q_i/g_R,\epsilon^{-1}\}^p\right)^{1/p}
                          \lesssim_p \epsilon .
                                                                    \tag{12}
$$
在 $[\epsilon,\epsilon^{-1}]$ 上 (11) 的第二项可被第一项吸收，再积分即可。对布满观测区的虚窗同样适用。若 $\epsilon=0$，(2) 的单站版给 $q_i=0$。

[tube]: ../../20261211-ising-c4-09/tube.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[barrier]: ../../20261211-ising-c4-05/zero/barrier.md
