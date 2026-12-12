# Frobenius 原像与一维支撑

这里用整个 Frobenius 原像取代[先前](curve.md)的普通理想幂。原像理想在求导下不变。正规化后的贡献可直接拉回，因而不需要按奇点类型构造分支增厚。下文的曲线属界允许非约化、非 Gorenstein 及不连通的曲线。

设 $X,H,d,l,c,h,K$ 如[第三 Chern 数估计](chern.md)，即 $l$ 为素除子的最小 $H^2$ 次数，$c=c_2(X)H$，$K=2\sqrt{13}$，当 $H$ 自由时可改用 $K=4$。这些量都是特征零数据。

## 定理 1

若 $D\subset X$ 为任意一维闭子概形，$q=H[D]$ 按一维循环计重数，则
$$
 \boxed{p_a(D)-1=-\chi(\mathcal O_D)\le
      Kq\max\{\sqrt{q/l},q/l\}.}                              \tag{1}
$$
特别地 $p_a(D)\ge2$ 蕴含 $l\le K^2 q^3$。这里不要求 $e(X)\ne0$，也不要求 $c$ 小。

## 定理 2

若 $D$ 为整有理曲线（可奇异），或为法丛不半稳定的光滑椭圆曲线，则
$$
 \boxed{l\le K^2(c+q)^3.}                                    \tag{2}
$$
因此在 $l>8K^2(c+Q)^3$、$Q\ge1$ 的区域，所有 $H$ 次数至多 $Q$ 的整曲线都是两两不交、法丛半稳定的光滑椭圆曲线。事实上，算术属至少二已由 (1) 排除，算术属一的奇异整曲线为有理曲线，两条相交的光滑椭圆曲线之并的算术属至少二。Picard 数一时按[有限性论证](curve.md#椭圆曲线)这些曲线只有有限条。

## 用相同的理想控制全部导数

先假定 $D$ 纯一维，故为 Cohen–Macaulay。对固定的 $D$ 及以下各辅助层作展布，取大素特征 $p$，使用[原估计](chern.md#消没)的记号。令 $B$ 为局部自由的半稳定丛，$c_1(B)=0$，$b=c_2(B)H$，$z_B=\int_X\operatorname{ch}_3(B)$。只需 $B=\mathcal O_X,T_X$ 或 $\Omega_X^1$。置
$$
 M=b+q,\quad t>K\max\{\sqrt{M/l},M/l\},\qquad
 U=X\setminus D,\quad G_j=F^*B((-\lfloor pt\rfloor+hj)H).
$$
这里 $B$ 取平凡行列式，$F$ 为绝对 Frobenius。令 $J=I_D^{[p]}$ 是各局部元素的 $p$ 次幂生成的理想。则
$$
 u\in H^1(U,G_0),\quad J\operatorname{loc}(u)=0
                 \quad\Longrightarrow\quad u=0 .              \tag{3}
$$

这里只有两处需检查。其一，$F$ 平坦，$V(J)$ 的一维循环为 $p^2[D]$。在每支泛点的二维正则局部环上，有限长模作 Frobenius 拉回后长度乘 $p^2$，由组成列和正则参数的 $p$ 次幂直接得到。因此自反扩张中的像理想 $I_Z\supset J$ 给 $H[Z]_1\le p^2q$，足以得到[式 (6)](chern.md#消没)。其二，每个一阶算子与局部函数 $f^p$ 的乘法交换，故局部上同调中被 $J$ 消去的条件对全部导数不变。极点界和逐次比较保持原样，从而得到 (3)，不需要 $J$ 包含固定的某个普通幂 $I_D^p$。

因局部上同调在二次以下消失，$J$ 零化子正是 $\mathcal E xt^2_X(\mathcal O_X/J,G_0)$。由支撑正合列和 (3)，此层的全局截面注入 $H^2(X,G_0)$。应用[式 (9)](chern.md#顶次截面计数)，得到

$$
 \limsup_{p\to\infty} p^{-3}
 h^0\left(\mathcal E xt_X^2(F^*\mathcal O_D,G_0)\right)
       \le z_B+tb.                                           \tag{4}
$$

这里确实有 $H^1(X,G_0)=0$，因为它单射到 $H^1(U,G_0)$，且局部像为零。所有大特征步骤均对固定的 $X,H,D,B,t$ 进行。

## 欧拉数下界

任一纯一维层 $\mathcal T$ 的 $\operatorname{ch}_2$ 是其循环，$\int_X\operatorname{ch}_3(\mathcal T)=\chi(\mathcal T)$，后者使用 $c_1(X)=0$。于是
$$
 \chi(F^*\mathcal T(-\lfloor pt\rfloor H))
 =p^3\chi(\mathcal T)-p^2\lfloor pt\rfloor H[\mathcal T].     \tag{5}
$$
这些恒等式在约化后由 Riemann–Roch 和 Frobenius 对 Chern 特征的作用得到。平坦拉回与有限局部自由分解的对偶交换，所以
$$
 \mathcal E xt_X^2(F^*\mathcal O_D,G_0)
  =F^*(\omega_D\otimes B)(-\lfloor pt\rfloor H).
$$
等式右侧视为 $X$ 上的层。取 $B=\mathcal O_X$，用 $\chi(\omega_D)=-\chi(\mathcal O_D)$ 和一维支撑层的截面数至少为欧拉数，(4)–(5) 给 $p_a(D)-1\le tq$。令 $t$ 降至阈值，得到 (1)。若有零维嵌入点或孤立点，先把 $\mathcal O_D$ 中的最大有限长子模除去，所得纯部分的 $q$ 不变而 $-\chi$ 只会增加。因此原 $D$ 也满足 (1)。

## 正规化与正次数线丛

设 $\nu:C\to D$ 为正规化，并用 $f:C\to X$ 表示复合。将该有限双有理态射与光滑源一并展布，缩小底使 $0\to\mathcal O_D\to f_*\mathcal O_C\to T\to0$ 正合，$T$ 仍为零维。由有限态射对偶或正规化的对偶化模描述，
$$
 f_*\omega_C=\mathcal E xt_X^2(f_*\mathcal O_C,\mathcal O_X)
       \ \hookrightarrow\ \mathcal E xt_X^2(\mathcal O_D,\mathcal O_X)
       =\omega_D.
$$
该单射也直接来自 $\mathcal E xt_X^2(T,\mathcal O_X)=0$。因此只要有一条线丛 $A\hookrightarrow\omega_C\otimes f^*B$，则 $f_* A$ 注入 $\omega_D\otimes B$，且在 Frobenius 拉回后仍然单射。用它在 (5) 中取下界，得到
$$
 \chi(C,A)-t q \le z_B+tb .                                 \tag{6}
$$
这里 $f_*A$ 的一维循环为 $[D]$。此法允许分支只在正规化后出现，不需每个 $p$ 次增厚本身带到 $C$ 的态射。

反设 $l>K^2(c+q)^3$，则由[第三 Chern 数估计](chern.md#结论)有 $e(X)=0$。对 $B=T_X$，$b=c$ 且 $z_B=0$，可选 $t$ 使 $t(c+q)<1$。若 $C=\mathbf P^1$，在特征零用非零微分 $T_C\to f^*T_X$，取 $A=\mathcal O_C$。若 $D$ 光滑椭圆且法丛不半稳定，改用 $B=\Omega_X^1$。余法丛有一条正次数线子丛，它嵌入 $\Omega_X^1|_D$，可取为 $A$；$b=c$、$z_B=0$ 未变。两种情形都先在特征零固定这一单射，再令其余核在展布上平坦。于是 $\chi(C,A)\ge1$，与 (6) 矛盾。这证明 (2)。

## 最小面积的含义

对于 $\rho=1$、$H$ 原始，设 $q_{\mathrm{cov}}$ 为覆盖 $X$ 的整曲线族的一般成员的最小 $H$ 次数。由完全交族知其存在。上面直接给出
$$
 H^3\le8K^2(c_2(X)H+q_{\mathrm{cov}})^3 .
$$
故若 $c_2H$ 一致有界，原始立方逃逸强迫最小覆盖次数至少按立方根增长。单个孤立椭圆曲线的存在并不足以给这样的上界。尚未产生所有 $X$ 上统一小的覆盖族。
