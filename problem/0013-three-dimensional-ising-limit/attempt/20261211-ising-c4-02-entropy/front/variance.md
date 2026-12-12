# 单磁零向迹的范数和位置分布的导数

Lacia，`ising-02`。模型同[单磁输入](magnetic.md)。在一枚实际切线上采用该稿的磁谱与长度、[内部质量型 (1)–(3)](../review/internal.md)（Git blob `117ab71c6d9a`）及各自候选前提。由向量公式读为物理应力时再用[单磁输入 (2)](magnetic.md)、07 [完整非真空零质量排除](../../20261211-ising-c4-07-radial-comparison/massless/energy.md)。本页在每个正参数上给出**全部重数**的范数，不假设单磁循环空间保持长度或存在伸缩不变概率。

## 量与等式

用 $H=M^2,\ L=H+z,\ z>0$，$R_z(m)=(m^2+z)^{-1}$，
$$
 \begin{gathered}
       U=J R_z,\qquad \xi=L^{-1/2}U,\qquad
       N=\|\xi\|^2=\int R_z^3\,d\rho_X,\qquad
       T=\tfrac14 L^{1/2}\kappa U,\\
       \delta=\frac3N\int m^2 R_z^4\,d\rho_X,\qquad
       A=\frac{\|\Lambda U\|^2}{4N},\qquad
       e=\frac{\delta}3-A,\qquad
       \partial=z\frac{d}{dz}.
 \end{gathered}
$$
$\delta$ 在本页是参数函数，恒有 $0<\delta<3$，$A\ge0$。这里 $8Ne=j_X(z,z)$ 是 08 [预解式磁压力 (1)](../../20261211-ising-c4-08-even-spectrum/cluster/magnet.md)（`09c69ac7a57e`），没有预设 $e$ 的符号。写
$$
     V=2 H L^{-1}\xi+T,\qquad W=V-\delta\xi .
$$
由单磁输入稿 (2)，按正质量带穷尽，$V=L^{-3/2}(\mathcal U_\Theta-\mathbf x/2)$，特别 $W=L^{-3/2}(\mathcal U_\Theta-(\delta+1/2)\mathbf x)$。这里 $z$ 是第二输入的固定正虚度，第一输入沿零方向，$2b\lambda=M^2+z$。$\mathbf x=J1$ 单独未必是向量。

全体这些加权波均为通常二次向量，且
$$
 \boxed{\begin{aligned}
     \|T\|^2=\langle \xi,T\rangle&=NA,\qquad
               \langle\xi,W\rangle=-Ne,\\
     E:=\frac{\|W\|^2}{N}&=e+\partial(\delta-2e),\\
     \frac{\|L^{-3/2}(\mathcal U_\Theta-\delta\mathbf x)\|^2}{N}
                   &=\tfrac14+\partial(\delta-2e).
 \end{aligned}}                                                       \tag{1}
$$
还有 $\Re\langle T,W\rangle=N\partial A$。在磁二点纯幂且整场相应伸缩的情形 $\delta=d-1/2$，$A=\delta/3$，$W=0$。即便只知二点纯幂，$\partial A$ 也不能直接删去。

## 磁波的质量图恒等式

先对 $f$ 取实有界光滑，$f(0)=f'(0)=0$，各阶导有界，或取 $f(x)=x^2$。记 $F=\mu(f)$，$\Gamma(f,g)=\mu(f'g')-\mu(f')\mu(g')$。则
$$
   \boxed{\quad
       \|L^{1/2}F U\|^2=\langle U,\Gamma(f,f)U\rangle,\qquad
       \Re\langle L^{1/2}F U,T\rangle
                             =\tfrac12\langle U,\mu(x f')U\rangle .
         \quad}                                                     \tag{2}
$$
先取有界 $f$。$U\in\operatorname{Dom}M$，在质量型反对偶中 $LU=J1$ 是连续泛函，因为 $\int R_z d\rho_X<\infty$。乘上 $\mu(f)$ 后此泛函为零。确实令 $h>0$，$J[e^{-h m^2}]\to J1$ 于反对偶。$F$ 在该图有界，而 $\|F J[e^{-h m^2}]\|\le C_f\|\kappa J[e^{-h m^2}]\|\to0$，用单磁输入稿末节的热波上盖。于是
$$
 \|L^{1/2}F U\|^2
    =\Re\langle LU,F^2 U\rangle+\langle U,\Gamma(f,f)U\rangle
    =\langle U,\Gamma(f,f)U\rangle .
$$
用 $x^2/(1+x^2/j^2)$ 逼近二次剖面，普通向量用 $\kappa U$ 的二次上盖。对两次逼近之差用刚证的等式，一阶导数均受 $2|x|$ 控制，且 $\|\Lambda U\|$ 有限，故有图收敛。用实极化并代 $\Gamma(f,x^2)=2\mu(x f')$ 得 (2)。此处只需实部，并未把 $H$ 和 $\kappa$ 对易。相同论证可用在 $f$ 的有限线性组合上。

## 计算范数

(2) 中 $f=x^2$，$\Gamma(f,f)=4\kappa$，故 $\|T\|^2=NA$。直接移 $L^{1/2}$ 得 $\langle\xi,T\rangle=NA$。记 $u=H/L$。有
$$
 \begin{gathered}
    \partial\log N=\delta-3,\qquad
    \langle\xi,u\xi\rangle=N\delta/3,\qquad
    4\|u\xi\|^2=\tfrac43 N\delta+\tfrac13\partial(N\delta),\\
    4\Re\langle u\xi,T\rangle
           =\|\Lambda U\|^2+\tfrac12\partial\|\Lambda U\|^2
           =4NA+2\partial(NA).
 \end{gathered}                                                       \tag{3}
$$
第三式在 $m^2R_z^4$ 上直接求导，末式用 $uU=U+\partial U$。由热积分在局部的长度图中可求导。于是 $\langle\xi,V\rangle=N(\delta-e)$，
$$
       \|V\|^2=\tfrac43N\delta+\tfrac13\partial(N\delta)
                                  +5NA+2\partial(NA).
$$
代 $A=\delta/3-e$、$\partial\log N=\delta-3$，得 $\|V\|^2/N=\delta^2+\partial\delta+(1-2\delta)e-2\partial e$。减去 $\delta\xi$ 得 (1) 第二行，加回 $\xi/2$ 得末行。

## 真实位置读数

对固定的上述 $f$，以 $f_z(x)=z^{-1} f(\sqrt z x)$，$F_z=\mu(f_z)$，有
$$
 \boxed{\quad
   \partial\frac{\langle U,F_z U\rangle}{N}
        = \frac{\Re\langle L^{1/2}F_z U,W\rangle}{N},
 \qquad
   \left|\partial\frac{\langle U,F_z U\rangle}{N}\right|^2
           \le E\frac{\langle U,\Gamma(f_z,f_z)U\rangle}{N}.
       \quad}                                                       \tag{4}
$$
的确 $\partial f_z=-f_z+x f_z'/2$，另由 (3) 的同一计算，
$$
   \Re\langle L^{1/2}F_z U,(2u-\delta)\xi\rangle
        =(2-\delta)\langle U,F_z U\rangle
                         +2\Re\langle F_z U,\partial U\rangle .
$$
加上 (2) 即得，导数由二次矩上盖及局部图光滑性保证。取 $f=x^2/4$ 给 $\Re\langle T,W\rangle=N\partial A$。由 $T-A\xi$ 与 $\xi$ 正交还得
$$
            ( \partial A+A e)^2
                   \le A(1-A)(E-e^2),\qquad 0\le A\le1.             \tag{5}
$$
这没有假定伸缩只改变外部位置，不动磁波。

(4) 亦适用于有限个读数 $F=\Phi(\mu(f_1),\ldots,\mu(f_k))$ 的实光滑函数，$\Phi(0)=0$，各 $f_i$ 有界且在零消至一次。此时 $F_z=z^{-1}\Phi(\mu(f_1(\sqrt z\,\cdot)),\ldots)$，$\Gamma$ 用乘法链式。确实 $LU$ 的消项可先在多项式上逐次使用，光滑逼近用内部质量型的一阶图上盖。$\partial F_z=-F_z+\Gamma(F_z,\kappa)/4$，即给同一证明。乘子导数仅需在参数的正紧带上积分。

## 选择的含义

若对每枚实际切线有 $W(1)=0$，则 $e(1)=0$，由 08 预解式磁压力、t16w [一阶调和矩选择](../../20261211-conformal-locality/escape/length/average.md)和本端[回归平衡](../balance/return.md)及所引其它上游即得完整 C。反过来，C 失败时可在每枚非固定轨道上用 (1)–(5)。流 $\sigma_t X=X(e^t\cdot)/\sqrt{K_X(e^t)}$ 下，$N$ 变为 $e^{-7t}N_X(e^{-2t}z)/K_X(e^t)$，$\delta,A,e,E$ 均只把 $z$ 变成 $e^{-2t}z$。取特别选出的回归测度 $m$。若 $e(1)_+\in L^1(m)$，则由 (1) 中 $\partial(\delta-2e)\ge-e$，及回归平衡对有界连续原函数导数的单侧版本，
$$
                    \int E(1)\,dm=\int e(1)\,dm .                   \tag{6}
$$
关于 $\delta$ 的连续性来自磁质量 Laplace 唯一性和共同上盖。关于 $A$，用[全空间位置乘子连续性](../infinite/operator.md)与单磁余弦长度分片，或按 (4) 前的有界截断取极限。固定 $z$ 时余弦分片让 $U$ 的大长度尾一致消失，$\mu(x^2)$ 的大位置尾可另用 t16w [远横向增益 (1)](../../20261211-conformal-locality/shellflux/gain.md)及同一单位换元，见[磁角尾](angular.md#小动量的图增益)。导数情形再以 $J R_z^2$ 代替 $U$ 中的一个。$N$ 在 $z$ 正紧段对切线有正下界，因 $K_X(1)=1$ 及谱的共同多项式上盖。故导数有界、连续。所有物理结论保持相应的候选前提。即使 (6) 有限，单用 (1)、(5) 仍允许有正的积分，尚需独立约束。
