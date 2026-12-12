# 一次正位移与一次反向检验

ising-max-03，Lacia。固定题定任一实际切线，使用[射线零空间 (1)–(5)](ray.md)及所列候选输入，另用 02 [单波 (1)–(4)][eigen]（Git blob `43c43c829aaa`）、t16w [固定切线的长度交织][fixed]（`61be634f40e9`）、02 [单磁热波换元 (3)–(4)][tilt]（`9b308277c1b0`）和[全格距稿末节][family]（`5bb42d743053`）。沿用 $2ab=M^2+k^2$。两份物理荷为
$$
       Q_+=b(Y_+^2+\Lambda_+^2),\qquad
       Q_-=a(Y_-^2+\Lambda_-^2),
$$
各在相应标架写，$Y_+,Y_-$ 是分别保持 $b,a$ 对 $k$ 的 $i\partial_k$。$Q=\Lambda^2,\ H=M^2$ 是保持 $b$ 标架中的内部长度平方、质量平方。

## 判据

取**任意固定** $c,s>0$，记
$$
 \begin{aligned}
     G_{X,c}&=e^{-cQ_+}e^{-a}\Phi_X,\\
     D_{c,s}(X)&=\|e^{-b}(1-e^{-sQ_-})G_{X,c}\|,\qquad
     \xi_X=e^{-a-b}\Phi_X .
 \end{aligned}
$$
$G_{X,c}$ 先按有界 $b$ 带读，确在射线稿的 $\mathcal V^*$。$D_{c,s}$ 是普通范数。没有取单磁投影，没有以荷的一阶展开代替正时间。则
$$
 \boxed{\qquad
        D_{c,s}(X)=0
             \quad\Longleftrightarrow\quad
        X\text{ 的磁场全律伸缩协变}.
       \qquad}                                                      \tag{1}
$$
沿用 $g_X(R)=\sqrt{K_X(R)}$，$Y=\sigma_{\log R}X$。对 $R\ge1$，
$$
 \boxed{\quad
 \Big|
   \|e^{-R^2 b}(1-e^{-s Q_-/R^2}) e^{-c Q_+}\xi_X\|
                   -g_X(R)D_{c,s}(Y)
 \Big|\le C_s\,g_X(R) R^{\beta-1} .
       \quad}                                                       \tag{2}
$$
$D_{c,s}$ 有界。尤其左侧**内层范数**除以 $g_X(R)$ 在题定切线全族上的上确界趋于 $\sup_X D_{c,s}(X)$，其取零等价 C。只要在任一无界的 $R$ 列上得到一致的小量即可。顺序中最左的 $e^{-R^2 b}$ 不可随意越过反向荷。

## 一次正时间

$e^{-cQ_+}$ 在每个 $b$ 带内收缩，$e^{-a}\Phi$ 在 $b\le L^2$ 的范数至多 $C g_X(1/L)$，可用 $e^{-b/L^2}\ge e^{-1}$、两点函数及纵推进，亦可按 02 反向零旋转稿分带。故 $G_{X,c}$ 满足射线稿 (1)。$e^{-b}$ 从 $\mathcal V^*$ 到普通空间连续且单射。因此若 $D_{c,s}=0$，由射线稿存在可测标量 $F(a)$ 使 $G_{X,c}=F(a)\Phi_X$。这在另一标架中也是同一磁标量等式，因为磁嵌入是标量，$a$ 作物理动量的谱乘法。可先限到有界 $b$、正紧 $a$，再穷尽。

记 $j_t=e^{-tH}\Phi,\ n(t)=\langle\Phi,j_t\rangle$，$\theta=(1+2c)^{-1}$。固定 $b$，$t=1/(2b)$，做横向一维热核得到
$$
       G_{X,c}(b,k)
             =\sqrt\theta\,e^{-\theta t k^2}e^{-cQ/(2t)}j_t .
$$
右端内部方向与 $k$ 无关。上式同 $F(t(k^2+M^2))\Phi$ 相等，故 $F(a)e^{\theta a}$ 几乎处处为同一常数。确实任取一个良 $t$，内部波先投到单磁并按 $d\rho_X(m)$ 分解。对几乎每个 $m$，在 $a>t m^2$ 为常数，因为 $k>0$ 扫过此段。各半轴有交且有任意小的正质量，故覆盖 $a>0$。代回并由 $t$ 的连续性，存在常数 $\gamma$ 使
$$
                 e^{-cQ/(2t)}j_t=\gamma j_{\theta t}
                                     \qquad(t>0).
$$
对磁点配对，$e^{-cQ/(2t)}\Phi=\Phi$ 由射线稿末段，故 $\gamma=n(t)/n(\theta t)>0$。这里只用一个 $\theta$，尚不能由这个比例单独断定 $n$ 为纯幂。

## 消去离散尺度的自由度

固定 $t$，沿 $T=t\theta^{-l}$ 向大时间迭代。因 $2c\theta=1-\theta$，
$$
      \frac{j_t}{n(t)}
       =e^{-(1-\theta^l)Q/(4t)}
                            \frac{j_T}{n(T)}
       \ \longrightarrow\ e^{-Q/(4t)}Z_X .                         \tag{3}
$$
在任一固定有限长度带，$j_T/n(T)\to Z_X$ 由 02 两端稿 (2) 对偶式、$n(T)\asymp h_X(T^{-1/2})^2$ 及质量二幂段求和，正如[锥边 (4)](threshold.md)，改用高斯更直接。因此 (3) 在每个固定带为等式，对全轴亦为普通向量等式。

利用 $\partial_t j_t=-H j_t$，按 02 单波稿 (4) 的局部质量一阶型计算，
$$
 H e^{-Q/(4t)} Z_X =
    e^{-Q/(4t)}
       \left(-\frac{H Q Z_X}{4t}-\frac{Q Z_X}{4t^2}\right).
$$
比较 (3) 的导数得
$H Q Z_X=4t n'(t) Z_X/n(t)$ 于局部测试。负指数在每个有限长度带可逆，包含零端。于是同稿 (1) 给整场固定。

反之，在固定切线上，$n(t)=C t^{-\delta}$，$j_t=n(t)e^{-Q/(4t)}Z_X$，其中 $1/2+\delta$ 为该条维数。这时
$$
             G_{X,c}=\theta^{1/2+\delta} e^{-\theta a}\Phi_X .
$$
故射线稿给 $D_{c,s}=0$，即证 (1)。同时得到一个内部判据，**一个固定倍率**的 $e^{-cQ/(2t)}j_t$ 在每个热时与 $j_{\theta t}$ 共线就足够，无需假设比例与 $t$ 无关。

## 普通输入的误差

$X$ 换到 $Y$，合一次纵推进，旧变量按新变量代入
$$
       a=A,\qquad b=B/R^2,\qquad k=k'/R,\qquad M=M'/R .
$$
两组物理荷旧值分别等于 $Q_{+,Y}$ 和 $R^2 Q_{-,Y}$，由真实位置的换元和两套标架中的质心微分。点波振幅乘 $g_X(R)$，见 02 反向零旋转稿 (4)，这里不投单磁。故 (2) 的内层向量作酉换元后精确为
$$
      g_X(R)\, e^{-B}(1-e^{-s Q_{-,Y}}) e^{-B/R^2} G_{Y,c}.
$$
在 $Y$ 的 $\mathcal V^*$，由射线稿 (1)，
$$
        \|(1-e^{-B/R^2})G_{Y,c}\|_{\mathcal V^*}
                             \le C R^{\beta-1}.
$$
$B\le1$ 用 $R^{-2}$，$B\asymp L^2$、$L\ge1$ 的二幂段用
$C L^{\beta-1}\min(1,L^2/R^2)$。由射线稿 (3) 和 $e^{-B}$ 的上盖得 (2)。同样给出 $D_{c,s}$ 的一致有界。由于换单位是全族上的双射，(2) 的上确界结论成立。最后接 02 全格距步骤，同[有界横窗 (2)](ultraviolet.md)的量词。

**未决**　若能把一侧有限热演化后的波在另一侧的 $1-e^{-sQ_-/R^2}$ 增量压到 $o(g_X(R))$，就得到 C。本文未用两荷对易，也未证所需上盖。两侧单独对点波有指数矩并不直接给出交替作用的图。

[eigen]: ../../20261211-ising-c4-02-entropy/glancing/eigen.md
[fixed]: ../../20261211-conformal-locality/light/fixed.md
[tilt]: ../../20261211-ising-c4-02-entropy/vertex/tilt.md
[family]: ../../20261211-ising-c4-02-entropy/glancing/family.md
