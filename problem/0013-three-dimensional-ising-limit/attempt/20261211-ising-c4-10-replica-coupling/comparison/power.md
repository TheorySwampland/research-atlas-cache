# 三枚分离窗反复替换给梯度的幂次衰减

**结论**　采用[三次稿](cubic.md)相同的上游前提，再用 t13s [相对混合 (4)](../../20261211-tangent-uniqueness/fk/mixing.md)。给定任意两条**不同**的实际方差一切线，$X,Y$ 独立，$D=X-Y,F=X(f)+Y(f)$ 如三次稿。存在 $\eta_*>0$，仅依赖上游的一致常数，使任意充分小 $h$ 均有一个只读 $D$ 的实柱函数 $G_h$，满足
$$
     \boxed{\quad
   |E[F G_h(D)]|\ge c_{X,Y}>0,\qquad
            E\int |\nabla_z G_h(D)|^2\,dz\le C_{X,Y} h^{2\eta_*}.
        \quad}                                                      \tag{1}
$$
可用一张固定有限表中的宏观窗、最小宽度 $h$ 的平滑及三次多项式的复合，最后取正弦。支撑在只依赖这对切线的固定紧域。允许 Riemann 和逼近。下面的证明用确定的三个互离子窗，**沿一条求导路径，该层导数只用另两个子窗**。这个条件使梯度平方的加权平均能逐层计算。

## 局部读数与两种单位

推导中写 $Z=-Y$，故 $D=X+Z$。两层实际磁场在宽度 $r$ 的参考标准差记为 $A_X(r),A_Z(r)$，按真实单位，$A_X(1)=A_Z(1)=1$。在 $0<r\le s\le 1$，
$$
        c(s/r)^a\le A_X(r)/A_X(s)\le C(s/r)^b,
                \qquad 1/2<a\le b<3/4                               \tag{2}
$$
另一层同样。在 $B_r(0)$ 取一个翻号奇的平移族读数 $V$。写 $\alpha,\beta$ 为其分别在两份磁场上的远端磁系数，$P_X V=V-E[V\mid Z]$，$P_Z$ 同理。要求
$$
     \alpha,\beta>0,\quad
     \|P_X V\|_2\le C_0\alpha A_X(r),\quad
     \|P_Z V\|_2\le C_0\beta A_Z(r).                               \tag{3}
$$
初始 $V(z)=D(\rho_{h,z})$，$r=h$，两系数均为一。下文适用[两层相对平滑](../../20261211-tangent-uniqueness/transport/tree.md)的证明，那里 (2)–(4) 只用相应磁系数与二次范数，**无须**上一层读数单调。本页不要求最后的读数单调。

在单位球内固定三个光滑概率窗 $\phi_i\ge0$，支撑在三枚互相正距的小球内，离单位球边界也有正距。令 $s=L r\le1$，$L$ 充分大。以 $W_i$ 记用 $s^{-3}\phi_i(\cdot/s)$ 对 $V$ 的中心作平均，$W_i^0=\alpha X(\phi_{i,s})+\beta Z(\phi_{i,s})$。沿平移复制时移动全部窗。置
$$
        A=\alpha A_X(s),\quad B=\beta A_Z(s),\quad M^2=A^2+B^2 .
$$
由相对平滑，对 $E_i=W_i-W_i^0$ 有
$$
        \|P_X E_i\|_2\le\delta A,\qquad
        \|P_Z E_i\|_2\le\delta B,\qquad
             \delta=C C_0 L^{-\eta}.                              \tag{4}
$$
从而 $\|E_i\|_2\le2\delta M$，$\|W_i\|_2+\|W_i^0\|_2\le C M$，$\|P_X W_i\|_2\le C A$，$\|P_Z W_i\|_2\le C B$，取 $\delta\le1$。常数只依固定几何与前提。

## 单步替换

写 $c_{jk}=E W_j W_k$，每个 $i$ 的另外两标为 $j,k$。取小的固定 $\epsilon>0$，
$$
     V'=\sum_{i=1}^3\left(\frac13+\epsilon\frac{c_{jk}}{M^2}\right) W_i
                       -\epsilon\frac{W_1 W_2 W_3}{M^2}.          \tag{5}
$$
新支撑在 $B_s$ 内。写 $\alpha',\beta'$ 为新系数，$R_X(s)$ 为
$$
   R_X(s)=\sum_{j<k} E[X(\phi_{j,s})X(\phi_{k,s})]
                        -\mathcal L_X\left(\prod_i X(\phi_{i,s})\right).
$$
由[三近一远 (3)](../../20261211-tangent-uniqueness/quadratic/overlap.md)和概率窗的固定分离，
$R_X(s)\asymp A_X(s)^2$，$R_Z(s)\asymp A_Z(s)^2$。有
$$
 \begin{aligned}
  \alpha'/\alpha&=1+\epsilon\alpha^2 R_X(s)/M^2+O(\epsilon\delta),\\
  \beta'/\beta&=1+\epsilon\beta^2 R_Z(s)/M^2+O(\epsilon\delta).
 \end{aligned}                                                     \tag{6}
$$

具体核对误差。三个子窗各自用到的两个场限制的联合律，相对于三个子窗各自边际的乘积有固定上盖。因为相隔固定比例的子窗可逐个剥离，用端点相对混合的固定几何版本，独立两层分别付费。若需要更大的几何间距，一开始将三枚小球半径取足够小即可。故各读数各自在所在子窗只用二范数，乘积的二范数仍由乘积上盖。若在 $W_1W_2W_3$ 中逐次换成 $W_i^0$，每项误差为一个 $E_i$ 乘另两枚不同窗读数。对某层例如 $X$，在三因子中分别减去各自给定 $Z$ 的条件均值，写成原乘积减去只读 $Z$ 的乘积的三项望远镜。由 (4)，若差分落在 $E_i$ 上，该项至多 $C\delta A M^2$，否则 $\|E_i\|_2$ 支付 $2\delta M$，相同上盖成立。条件均值仍只用本窗的 $Z$，条件 Jensen 不增二范数。于是误差的 $P_X$ 二范数至多 $C\delta A M^2$，用 $B_s$ 上远端磁荷的范数上盖给 $C\delta\alpha M^2$。$c_{jk}$ 改用 $W^0$ 的误差至多 $C\delta M^2$。现在只要在独立两层直接展开 (5)，混合项精确相消，得到 (6)。

相同的乘积估计给 $\|P_X V'\|_2\le C A,\ \|P_Z V'\|_2\le C B$。这些常数在 $0<\epsilon\le1,\ \delta\le1$ 时统一。先取 $C_0$ 足够大，后调 $L$，则 (3) 对半径 $s$ 的新读数仍成立，且
$$
         \alpha'\beta'\ge(1+c_1\epsilon)\alpha\beta .            \tag{7}
$$
这是因为 $A^2/M^2+B^2/M^2=1$。不能仅在每步说较大的一层增长，较大的层可以改变。(7) 不需要预选全程的同一层。

## 沿导数路径的二阶界

(5) 对 $W_i$ 的导数为 $P_i/3$，其中
$$
         P_i=1+3\epsilon(c_{jk}-W_j W_k)/M^2,\qquad
          E P_i=1,\qquad E P_i^2\le1+C\epsilon^2 .                \tag{8}
$$
最后一步仍用两个分离子窗。将 $V$ 从 $h$ 起反复替换 $m$ 层，$r_m=h L^m\le1$。对末层读数再以固定宏观窗 $g$ 作中心平均，记结果为 $B_m(g)$。沿求导的链式法则，在每个节点按 $1/3$ 选子窗，再按对应的平滑概率选取子中心。所有这些选择构成一个与场无关的辅助概率。固定一条相对位移路径，写 $z_0$ 为最细中心，$z_*$ 为最粗中心，位移 $z_*-z_0$ 由路径确定。该路径给梯度的贡献为
$$
    \int g(z_*)\prod_{l=1}^m P_{i_l}^{(l)}\ \rho_{h,z_0}(z)\,dz_0 .
$$
$P_{i_l}^{(l)}$ 在相应父位置计算。由 (8)，它只读第 $l$ 层的两个**未选**子窗。此前全部因子都读被选子树，支撑距其中心至多 $r_{l-1}=r_l/L$。两部分距离至少 $c r_l$，故 t13s [相对混合 (4)](../../20261211-tangent-uniqueness/fk/mixing.md)给
$$
      E\prod_{l=1}^m (P_{i_l}^{(l)})^2
           \le[(1+C L^{-a_0})(1+C\epsilon^2)]^m                   \tag{9}
$$
某个 $a_0>0$。这是逐层把**全部**较细因子视作内侧的一个非负读数，与当前因子平方分开。可先截断，故没有用每个高次多项式的统一高阶矩。最后在路径概率和 $\rho_{h,z_0}(z)dz_0$ 上用 Jensen，再积 $z$，得到
$$
      E\int |\nabla_z B_m(g)|^2 dz
                 \le \|g\|_2^2[(1+C L^{-a_0})(1+C\epsilon^2)]^m .
                                                                    \tag{10}
$$
先选 $\epsilon$ 充分小，再选 $L$ 充分大，使此处的每步因子小于 $1+c_1\epsilon/2$，同时满足 (6)–(7) 的要求。

## 同一读数的磁信号

取 $m=\lfloor\log(1/h)/(2\log L)\rfloor$，则 $r_m\le\sqrt h$。取 $M_* =\max(\alpha_m,\beta_m)$。由 (7)，$M_*^2\ge(1+c_1\epsilon)^m$。再用一次以 $g$ 为窗的相对平滑，
$$
   \left\|B_m(g)/M_*-
       [\alpha_m X(g)+\beta_m Z(g)]/M_*\right\|_2
                                      \le C_g r_m^\eta .            \tag{11}
$$
(10) 除以 $M_*^2$ 给固定正幂的梯度二矩上界。令 $G_h=\sin(B_m(g)/M_*)$，按[三次稿的有限检出表](cubic.md)在 $\max(\alpha_m,\beta_m)/M_*=1$ 的紧集上选 $g$，得 (1)。本页的幂次与两条不同切线之间的距离无关。若只要求读数在二范数中逼近 $rX(g)-sY(g)$，$\max(r,s)=1$，即使两条切线相同，(7)–(11) 仍有效。

这里没有得到 (1) 所需排除的反向有界性。特别是对固定 $h$，多项式的次数可达 $3^m$，本页不能直接用于只控制固定次数的估计。好处在于 (1) 的衰减幂是统一的。
