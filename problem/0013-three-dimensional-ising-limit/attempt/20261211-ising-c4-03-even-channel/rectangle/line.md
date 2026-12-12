# 纵宽趋于无穷时只测一条零质量光线

ising-max-03，Lacia。2026-12-12 UTC。采用[横迹 (1)](trace.md)（`7fa54c06`），t16w [单轴存留 (1)–(8)][survive]、[标量纤维 (1)–(5)][scalar]（`404c3dde`）、[旋量提升 (1)–(2)][lift]（`0bd55484`，Git blob `ce1798d24418`）和各自候选前提。$\tau$ 是二点逆权，$d=1/2+\delta$，$B=\sup_j\int\|z_{1,j,X}\|^2d\tau(X)$ 为标量稿常数。外坐标为 $a,\eta=k/\sqrt a$，外测度 $da\,d\eta/\sqrt a$，位置 $x$ 取酉 Fourier。用 $a$ 标架的内部 $z_\rho$ 表示 $B<\infty$ 时真实长度不超过 $\rho$ 的标量磁系数代表，和[反向长度能量](energy.md)中整个物理真交上的向量分开。

## 单轴上的子空间

置
$$
      I_\delta=\int_{-1}^1(1-x^2)^\delta\,dx,\qquad
      \rho_r(a,x)=\sqrt{(r^2-x^2)/a}\quad (|x|<r).
$$
则 $p^a_{L,r}$ 在 $L\to\infty$ 时强收敛至正交投影 $p^a_{\infty,r}$。$B=\infty$ 时极限为零。$B<\infty$ 时
$$
 \boxed{\quad
   \operatorname{ran} p^a_{\infty,r}
      =\left\{\mathbf1_{|x|<r}\, g(a)z_{\rho_r(a,x)}:
                 g\in L^2(a^{-d}da)\right\}.
      \quad}                                                        \tag{1}
$$
这是全部方向的存留空间再要求系数不依赖 $x$。特别只取一个方向的全部次数仍然有同一个非零判据。

对任意 $v\in\mathcal S_{L_0,r}$，$B<\infty$ 时置 $F_v(a)=\sum_{j\ge0}a^j\ell_j(v)$。有
$$
    \boxed{\qquad
       \lim_{L\to\infty}\|p^a_{L,r}v\|^2
          = \frac{2\pi}{B I_\delta\, r^{2d}}\int_0^\infty
                                    |F_v(a)|^2 a^{d-1}\,da .
         \qquad}                                                    \tag{2}
$$
$B=\infty$ 时只说左端为零，不假设整级数收敛。左侧在 $L\ge L_0$ 递减。取[时间磁窗](../jet/scale.md)中的任一单磁波 $v$，非零 $g_0\in C_c^\infty(0,r^2)$，这时在两种情形下均可在右侧代
$F_v(a)=\int J_0(2\sqrt{sa})g_0(s)ds$ 并约定 $1/\infty=0$。积分有限且严格正。

## 核的闭包

在 $\mathcal S_{L,r}$ 上记全部 $\ell_j$ 的共同核为 $\mathcal N_L$，递增。按 t16w 反向预算稿或 12 单轴锐带，$\mathcal S_{L,r}$ 的递增闭包为 $\{\sqrt{Q_-}\le r\}$。两份投影相减得所称强收敛。记 $\mathcal N_\infty=\overline{\bigcup_L\mathcal N_L}$。它在该单轴中包含所有零质量方向全零的闭包，实际只需包含存留稿中的递增并即可，那里的每个波有有限的另一轴宽度。由标量稿，若 $B=\infty$ 则完成。若 $B<\infty$，正交补只可能是形如
$$
                       \mathbf1_{|x|<r}g(a,x)z_{\rho_r(a,x)}
$$
的向量，平方范数为 $\int |g|^2 B \rho_r^{2\delta}\,da\,dx/\sqrt a$。上述引用给 $r=1$，任意 $r$ 由几何换单位或直接改变门槛得到。

对 $v\in\mathcal S_{L,r}$，有
$$
    F_v(a)=\frac1{\sqrt{2\pi}}\int_{-r}^r
                           \langle z_{\rho_r(a,x)},v^\vee(a,x)\rangle\,dx
                     \qquad\text{几乎处处 }a>0 .                     \tag{3}
$$
这是标量稿 (4) 的转轴版在 $\eta=0$ 处的读取。说明为何能取迹。左边的原锥上级数在 $a$ 正紧、$\eta$ 有界时逐阶是次数至多 $2j$ 的 $\eta$ 多项式。该稿所用 t16x [高斯筛阶 (2)–(6)][gauss] 在这样的矩形上按 $j$ 给 $C e^{-c j\log(2+j)}$ 量级的绝对二次范数尾，即使先加任意固定长度图权也成立。故取 $\eta=0$ 只多付一个多项式因子，可用区间上的归一 Legendre 展开和 $|P_n(0)|\le1$。右侧在整个 $\eta$ 变量是内支 $x$ 函数的 Fourier 变换，取值连续。由内部泛函在 $\Lambda_-\le r/\sqrt a$ 上连续，先换 $x$ 再用各点更短的 $\rho_r$ 正是 (3)。所有断言先在 $a$ 正紧窗内，随后穷尽。由此 (1) 右侧与 $\mathcal N_\infty$ 正交。

## 除去 $x$ 依赖

反向设上述 $g(a,x)$ 给出与 $\mathcal N_\infty$ 正交的波。取旋量提升稿的 $V(G)$，旋转标架使零质量锥为 $a=u^2,b=v_2^2,k=2uv_2$，$\widehat G$ 采用该稿的 $e^{-2i(x_1u+x_2v_2)}/\pi$。取同时翻号偶的 $G\in C_c^\infty(D_r)$。对任意实 $t$，
$$
                    \cos(t\sqrt a)\, k V(G)\in\mathcal N_\infty .
$$
确实 $k$ 微分不增加上端，消去整条 $a$ 方向，$\sqrt a$ 余弦只拓宽 $L$。$V(G)$ 在所有动量图内。故可先用 $\cos(t\sqrt a)$ 的唯一性在几乎处处 $a$ 逐纤维读取正交。$k$ 在锥上是 $\sqrt a\,\eta$，在 $x$ 上为常数乘导数。按旋量提升及标量纤维的锥公式，得到
$$
         \int_{-r}^r \overline{g(a,x)}
                      \partial_x(\mathcal F_1G)(\sqrt a,x)\,dx=0 ,
                  \qquad
      (\mathcal F_1G)(u,x)=\pi^{-1/2}\int e^{-2i z u}G(z,x)\,dz .
$$
无额外 $\rho_r$ 权，因为配对的是标量泛函本身。对每个 $a>0$，这些偏 Fourier 测试给出全部 $C_c^\infty(-r,r)$。事实上对任意内窗取第一变量足够窄的窗，在 $\sqrt a$ 和 $-\sqrt a$ 两处指定值为一和零，张上内窗再加同时反号项。两枚评价在任何开段上独立。先用可数稠密测试取共同满测集，再按每个 $a$ 延拓，$g(a,\cdot)$ 在每个内段局部可积。由分布导数为零得 $g(a,x)=g(a)$。这就证得 (1)。

最后每个 $a$ 的代表平方范数为 $\int_{-r}^r B\rho_r(a,x)^{2\delta}dx= B I_\delta r^{2d} a^{-\delta}$。由 (3) 作一维投影得 (2)。

[survive]: ../../20261211-conformal-locality/disk/survival.md
[scalar]: ../../20261211-conformal-locality/disk/scalar.md
[lift]: ../../20261211-conformal-locality/disk/spinor.md
[gauss]: ../../20261211-ising-kac-fold/generator/gaussian.md
