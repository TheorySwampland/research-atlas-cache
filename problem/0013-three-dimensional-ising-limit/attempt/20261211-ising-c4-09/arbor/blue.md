# 有实场的探针在任意正背景下的居中估计

Lacia，ising-max-09。候选。用[两色实标 (1)–(4)](color.md)（d9dba34c）、[实场屏 (1)](screen.md)（d09b7da1）及 01 [删图相位 (6)](../../20261211-c4-01-dilation-order/covariance/ghost.md)（7ccaed95）。以下的参考实场只收探针自己的一份费用。04 [局部二点 (1)–(2)](../../20261211-scale-information/potential/vacuum.md)（1038aa81）另用小复磁化作输入。

## 任意方向的模与居中读数

有限零场二体铁磁图 $G$。取首根前非负角 $v$，红色非负实场 $a$ 任意，蓝色非负实场 $b$，允许重叠。写
$$
    h=a+b,\qquad B=\phi_G(b)=\arg Z_G(b+i v),\qquad
    m=X+i Y=\nabla\log Z_G(h+i v),\qquad
    \Gamma=\nabla^2\log Z_G(h+i v) .
$$
$Z$ 采用两色稿的归一，$\nabla$ 对 Laplace 变量，提升相位沿 $v$ 从零开始。用 $G_{ij}$ 记真空二点。设 $w$ 为任意实表、$|w|\le b$。则
$$
 \boxed{\begin{aligned}
   \left|\frac{Z_G(h+i v+i r w)}{Z_G(h+i v)}\right|
     &\le \exp\!\left(\frac{2 B |r|}{1-|r|}\right)
                       && (r\in\mathbb R,\ |r|<1),\\
   0\le Y_b&\le B,\\
   -C(B+B^2)\le
     \Re \Gamma_{ww}&\le G_{|w|,|w|}+CB.
 \end{aligned}}                                                     \tag{1}
$$
更一般地，令 $V=G_{bb}$，则对 $|z|\le1/4$，
$$
 \boxed{\qquad
    \left|\log\frac{Z_G(h+i v+z w)}{Z_G(h+i v)}
               -z m_w\right|
           \le C(V+B)|z|^2 .
 \qquad}                                                           \tag{2}
$$
取在零为零的全纯对数。参数 $z$ 可复。特别 $|\Gamma_{ww}|\le C(V+B)$，任意固定 $n\ge2$ 有
$$
             |D_w^n\log Z_G(h+i v)|\le n!\,C^n(V+B).
$$
同一蓝色表下允许多个有号方向，固定阶混合形式可用极化。正实场 $a$ 的强度、位于何处、是否与 $v$ 相碰均不限，也没有给 $\Phi_{\operatorname{supp} a}$ 上盖。$X_w$ 仍留在一次项中。

## 在余图先减掉实真空

固定一份诱导余图 $D$，写
$$
           F_D(z)=\log\frac{Z_D(b+z w+i v)}{Z_D(b+z w)}
                        \qquad (|z|<1).
$$
取沿角提升的对数。因为实部至少为 $(1-|z|)b$，每个被 $b$ 碰到的连通分量有正实部，而在其它分量 $w=0$、虚角在该分量首根以前，故全纯。又
$$
    \Im F_D(z)=\int_0^1 \Re m_v^D(b+z w+i t v)\,dt\ge0,\qquad
           \Im F_D(0)=\phi_D(b)\le B.
$$
第一式用 Lee–Yang 实部性。第二式用 01 的逐键相位单调，不需要参考值小于 $\pi/2$。圆盘至上半平面的 Schwarz 引理给
$$
                 |F_D(z)-F_D(0)|
                           \le 2B |z|/(1-|z|).                    \tag{3}
$$
若虚部在原点为零则函数为实常数。真空比 $|Z_D(b+i r w)/Z_D(b)|\le1$。因此以任意 $v+r w$ 的实角代入两色实标 (1)，和原来的 $v$ 使用同一份内部权，逐项应用 (3)，得 (1) 首行。即使 $v+r w$ 在首根前域以外也成立。

以 $\pi$ 表两色稿 (1) 在 $(a,b,v)$ 的余图概率。对实角沿 $w$ 取一、二次导数得
$$
    Y_w=E_\pi Y^D_w,\qquad
          \Re\Gamma_{ww}
             =E_\pi \Re\Gamma^D_{ww}-2\operatorname{Var}_\pi(Y^D_w).
                                                                    \tag{4}
$$
余图的复读数在 $b+i v$。$Y^D$ 逐项非负，$Y^D_b\le B$ 用实方向 Schwarz，故 $|Y^D_w|\le B$。由 (3)，
$$
        |\Gamma^D_{ww}(b+i v)-\Gamma^D_{ww}(b)|\le C B .
$$
$\Gamma^D_{ww}(b)$ 是实概率的方差，介于零和 $G_{|w|,|w|}$，由 FKG、GHS、零场补图。代入 (4) 得 (1) 其余部分。特别地实部上盖没有 $B^2$ 项。

## 先取实段，再看垂直方向

为证 (2)，取 $-\tfrac12\le d\le\tfrac12$，在实点 $h+d w$ 令蓝色表为 $b_d=b+d w$、红色仍为 $a$。有 $|w|/2\le b_d$ 和
$$
       \phi_G(b_d)\le\phi_G(3b/2)\le(3/2)B ,
$$
分别用正实增量单调及实场屏 (1) 的 $t\phi'(t)\le\phi(t)$。由 (1) 的实二阶上盖，在实段上两次积分得
$$
    \log\left|\frac{Z_G(h+d w+i v)}{Z_G(h+i v)}\right|
                             -d X_w\le C(V+B)d^2.
$$
再沿 $d+i r$，$d^2+r^2\le(3/8)^2$，用 (1) 首行取蓝色 $b_d$、方向 $w/2$、参数 $2r$。$|Y_w|\le B$，所以对数减一次项后实部在这张盘至多 $C(V+B)$。中心的值及一阶导数均为零，由正实部函数系数界或 Borel–Carathéodory 再取小盘即得 (2)。这里采用实部单侧上盖，未在不同实点间求导余图概率。

## 大剂量时对一次项的限制

设 $f\ge0$、$\Phi_{\operatorname{supp} f}\le B_*$，$V_f=G_{ff}$。用 $b=t f$ 和 $w=t f$，由 (4) 精确保留真空，得到
$$
 \left|\frac{d}{dt}X_f(a+t f+i v)
                  - E_{\pi_t}\Gamma^D_{ff}(t f)\right|
       \le C(B_*+B_*^2)t^{-2}.                                    \tag{5}
$$
$\pi_t$ 是该时刻先揭红标分量后的余图概率。因 $0\le \Gamma^D_{ff}(t f)\le m_f^D(t f)/t\le m_f^G(t f)/t$（GHS 与补图），有
$$
    X_f(1)-C(B_*+B_*^2)
      \le X_f(t)
      \le X_f(1)+C B_*+\int_1^t m_f^G(r f)\,\frac{dr}{r}
                                             \qquad(t\ge1) .       \tag{6}
$$
此处 $X_f(t)=X_f(a+t f+i v)$。上盖只用 (4) 中方差的符号。对任一固定有限图，$X_f(t)$ 与 $m_f^G(a+t f)$ 在无穷都趋 $|f|$，由全正条件配分非零。故
$$
 \boxed{\quad
   X_f(1)-m_f^G(a+f)
        =\int_1^\infty
           \big[\Gamma^G_{ff}(a+t f)-E_{\pi_t}\Gamma^D_{ff}(t f)\big]\,dt
                       +O(B_*+B_*^2).
 \quad}                                                            \tag{7}
$$
这里只对固定图先作积分。若再传格，要对方括号的差估计，不能把两项分别送到无穷。$a=0$ 时 $D=G$，式 (7) 右侧主项恰为零。

(1)–(2) 对题定原格的有限支撑可先自由耗尽，(6) 对各固定 $t$ 同理。极限中蓝色相位只需实现格的共同上盖。对按 $g_R$ 归一的常规非负体窗，(6) 最后的代价至多 $C t^{1/3}$，用 01 [体窗 (4) 证明](../../20261211-c4-01-dilation-order/rank/schur.md)（c5b2b5a4）的压强上盖和同号实场的凸性。在 (2) 中把 $m_w$ 直接换成真空磁化将另需 (7) 的积分上盖，本页未作此替换。

## 混合方向

对同一份 $a,b$，(4) 由实极化给两表 $w,w'$ 的混合公式。若 $|w|,|w'|\le b$，在 (3) 中先取 $(w\pm w')/2$，方差项用 Cauchy，得
$$
 \boxed{\quad
   \left|\Re\Gamma^G_{ww'}(a+b+i v)
          -E_\pi\Gamma^D_{ww'}(b)\right|
                                   \le C(B+B^2).
 \quad}                                                            \tag{8}
$$
特别对两份非负实表 $f,k$ 及正数 $s,t$，取 $b=sf+tk$，$w=sf,w'=tk$。余图真空的混合二点非负，故
$$
 \partial_s\partial_t\log
        \left|E_{a+sf+tk}e^{i\sigma(v)}\right|
 \ \ge\ -\Gamma^G_{fk}(a+sf+tk)
                         -\frac{C(B+B^2)}{st}.
$$
04 提出将此式用于两张同心分离实环的相对模。$B$ 不含外来 $a$，可直接用同时包住两环的局部硬钉相位上盖。
