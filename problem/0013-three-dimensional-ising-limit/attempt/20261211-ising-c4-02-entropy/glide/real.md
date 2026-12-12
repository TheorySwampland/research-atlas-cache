# 实线段的一次上盖与中点复邻域

Lacia，`ising-02`。固定题定临界自由态的单枚实际切线 $X$，单位距离二点为一。采用[余弦平台 (5)](../../20261211-conformal-locality/midpoint/arc.md#余弦平台)、[双磁点负阶图 (2)](../../20261211-conformal-locality/shellflux/pair.md)、[迹质量分段](../balance/mixed.md#有一个迹标签的配对)、[单条线段公式 (1)](../../20261211-conformal-locality/light/single.md)及其候选前提。本页前两项不需要小于一次的可积幂。

## 结论

令 $b(X)=\langle\Theta(0)\Theta(e_1)\rangle_X$。固定 $0<\delta<1/2$，用[逐条包络](../infinite/weight.md#逐条切线的包络)
$$
                   W(X)=\sum_{n\in\mathbb Z}
                       e^{-\delta|n|}\sqrt{b(\sigma_n X)} .
$$
令 $P_X(r,w)$ 为线段双原函数。有
$$
     \boxed{\quad
        \sup_{0\le w\le1}
         \left(\int_{1/2}^2 |P_X(r,w)|^2 dr\right)^{1/2}
                            \le C W(X).
              \quad}                                               \tag{1}
$$
因而对任一不变 Radon 测度 $m$ 满足 $\int\sqrt b\,dm<\infty$，
$$
     \sup_{0\le w\le1}\int|P_X(1,w)|\,dm(X)
                         \le C'\int \sqrt b\,dm .                  \tag{2}
$$
对[小幂回归 (1)](../infinite/weight.md)所选的 $m$，还有 $s_0>0$ 使
$$
     \boxed{\qquad
          \int \sup_{|z-1/2|\le s_0}|P_X(1,z)|\,dm(X)<\infty .
                 \qquad}                                          \tag{3}
$$
特别，[有限竖线 (3)](finite.md)在 $0\le s\le s_0$ 上为有限严格正数。若 $m$ 只有[原格回归 (1)](../balance/return.md)的输入，实中点仍已绝对可积，因此[中点回归 (4)](../../20261211-conformal-locality/escape/length/README.md#平衡平均)的正负部同时无穷分支不存在。

## 端点处的 Green 核

记
$$
        b_X(r,w)=-\partial_w^2P_X(r,w),\qquad
        G(a,w)=w(1-a)-(w-a)_+ .
$$
这里 $b_X(r,w)$ 表线段密度，和上面 $b(X)$ 的迹二点不同。两端为零给
$$
       P_X(r,a)=\int_0^1 G(a,w)b_X(r,w)dw .
$$
实端点的分部和绝对收敛由[单条线段式](../../20261211-conformal-locality/light/single.md#可逆性)的正幂零点与扇区 Cauchy 估计。具体在 $r\in[1/2,2]$，$w$ 落在靠近零端的固定小扇区时有 $|P_X(r,w)|\le C |w|^\epsilon$，某个 $\epsilon>0$，由[Gaussian 图界 (3)](../../20261211-conformal-locality/light/scalar.md#Gaussian-的图上盖)代入线段公式。另一端用反射，故实端点前两阶 $w$ 导数至多各多付一份逆距离。

只估 $w<2/3$ 上的光滑分割，另一份用 $w\mapsto1-w$、$a\mapsto1-a$。取二幂窗 $\chi_d(w)$，$d\le1$，支在 $w\asymp d$，在 $w/d$ 变量各阶上盖一致。对 $2\beta-1<\sigma<1/2$，我们将证
$$
   \left|\int h(r)\int \chi_d(w) G(a,w)b_X(r,w)dw\,dr\right|
       \le C d^{3/4-\sigma-\delta/2} W(X)\|h\|_{L^2} .              \tag{4}
$$
其中 $h\in C_c^\infty((1/2,2))$，所有常数与 $a\in[0,1]$ 无关。指数严格为正，二幂求和及对偶给 (1)。

## 平台与分盒

写 $z=y+r$，取积分为一的固定紧支光滑 $\psi(y)$。在 (4) 左端积分中插入 $\int \psi(y)dy$。用[余弦平台 (5)](../../20261211-conformal-locality/midpoint/arc.md#余弦平台)，对 $y<Y<z$ 的分离支撑，若 $Y-y\asymp d$，$z-Y\gtrsim1$，则
$$
 \int\!\!\int\eta(y,z)
       \int_0^1 f(y+w(z-y)) b_X(z-y,w)dw\,dy\,dz
              =-\langle \bar f(Y)J_\ell H_d,\zeta_\eta\rangle.     \tag{5}
$$
这里 $H_d(M)=H(c\sqrt d\,M)$，$H$ 为实偶 Schwartz 函数，$H(0)=1$，余弦原像支在 $[-1,1]$，$c>0$ 取充分小。确实允许的半径为 $\inf\sqrt{(Y-y)(z-Y)}\gtrsim\sqrt d$。第一槽共轭，对实测试的等式按复线性延拓。

以固定小常数 $c_0$ 作分割。将 $y$ 分在宽 $c_0d$ 的盒上，总数 $O(1/d)$，$r$ 分在宽 $c_0$ 的有限个盒上。每盒的 $y,z$ 分别落在独立的两个相距一致正距离的区间中。对每个这样的盒，可取 $Y$ 的光滑截断 $f_0$，在所需 $Y=y+w(z-y)$ 上为一，支在宽 $C d$ 的区间，且在与该盒 $y,z$ 的支撑积上仍有 $Y-y\asymp d$ 和 $z-Y\gtrsim1$。确实 $w\asymp d,w\le2/3$，$r\in[1/2,2]$，先取 $c_0$ 小于上述两处下界常数的固定小倍数，再在各盒上加余量即可。$f_0$ 在 $Y/d$ 变量中的各阶导数有共同上盖。

用 $D=(1-\partial_Y^2+M^2)^{1/2}$。按[双磁点负阶界](../../20261211-conformal-locality/shellflux/pair.md)，
$$
                    \|D^{-\sigma}\zeta_\eta\|\le C\|\eta\|_2 .
$$
此处的常数只需两枚原始磁横窗有固定正距，所有小盒可由有限个分离的大盒覆盖，不依赖 $f_0$ 与 $y$ 的小间隔。另一方面[迹分段式](../balance/mixed.md#有一个迹标签的配对)给
$$
  \rho_{\ell,X}([T,2T])^{1/2}\le
     C T^{1/2}\sqrt{b(\sigma_{-\log T}X)}
           \le C T^{1/2}\max(T^\delta,T^{-\delta}) W(X).
$$
按二幂段求和，$j=0,1$ 时
$$
          \|M^j J_\ell H_d\|\le C d^{-1/4-\delta/2-j/2} W(X).
$$
故对 $f(Y)=f_0(Y)e^{i\xi Y/d}$，先估零阶和一阶再插值，得
$$
    \|D^\sigma(\bar f J_\ell H_d)\|
      \le C d^{1/2} d^{-1/4-\delta/2-\sigma}
                                  (1+|\xi|)^\sigma W(X) .          \tag{6}
$$

## 分开折点

置 $u=(Y-y)/d$，则 $w=du/r$。在上面每个盒上，须把
$$
   \chi_d(w)\frac{G(a,w)}d=
       \chi_d(du/r)\frac{(1-a)u-(u-ar/d)_+}{r}                     \tag{7}
$$
展开为 $Y$ 与 $(y,z)$ 的乘积和。$u,r$ 都在固定紧段，$r$ 离零。除正部外的平滑因子在稍大紧盒内各阶上盖一致，可乘紧截断并作二维 Fourier 展开。每一项的相位均由 $u,r$ 的线性组合给出。若 $a/d$ 大于固定常数，正部恒零。否则 $u-ar/d$ 有固定上盖，故可将 $t_+$ 乘紧截断后在其变量作 Fourier 展开。系数为 $O((1+|n|)^{-2})$，因二阶分布导数是有限测度。新相位仍是 $u,r$ 的线性组合。由此所得项均形如 $e^{i\xi Y/d}$ 乘一份 $y,z$ 的单位模因子，系数以 $(1+|\xi|)^\sigma$ 为权的绝对和一致有限。对展开的取极限，左侧在本段固定 $d$ 时有连续密度，右侧按 (6) 绝对收敛。

每项在 (5) 置 $f=f_0 e^{i\xi Y/d}$，$\eta$ 取 $\psi(y)h(z-y)$ 乘该盒的分割和余下相位，故 $\|\eta\|_2\le C d^{1/2}\|h\|_2$。乘回 (7) 的 $d$，用 (6)，再加总 $O(1/d)$ 个盒，恰得 (4)。

## 回归和复变量

伸缩协变为 $P_{\sigma_{\log r}X}(1,w)=P_X(r,w)/K_X(r)$，由单条式换元或同一切口的缩放直接得到。用不变性先按 $r\in[1/2,2]$ 作平均。因 $K_X(r)$ 有一致正下界，Cauchy 和 (1) 给 (2)，其中 $\int W\,dm\le C_\delta\int\sqrt b\,dm$。只对非负函数换序。

另有对任意 $0<\theta<1$，
$$
             \sup_{0\le w\le1}|P_X(1,w)|
                                   \le C_\theta W(X)^\theta .       \tag{8}
$$
事实上 $P_X(r,w)$ 在当前实紧段上有全部固定阶 $r$ 导数的一致界，在线段公式的 $l$ 积分上求导，使用同一 Gaussian 界即可。以宽 $\epsilon$、前 $N-1$ 阶矩消去、积分为一的光滑有号窗在 $r=1$ 近似，误差 $O_N(\epsilon^N)$，主项由 (1) 至多 $C_N\epsilon^{-1/2}W(X)$。优化后令 $N$ 足够大即得 (8)，$W=0$ 用连续性。

现取[小幂回归测度 (1)](../infinite/weight.md)，$\int W^qdm<\infty$，$0<q<1$。在圆心 $1/2$、半径 $1/4$ 的圆盘上 $P_X(1,z)$ 全纯一致有界。取 $q<\theta<1$，在上下半盘的直径用 (8)。取两常数定理，靠近圆心时直径的调和测度一致趋于一，故可取 $s_0>0$ 使小圆盘内的上盖为 $C W(X)^q$。这给 (3)，也使该圆盘内部的 $m$ 平均全纯。未推导任意高竖线位置都有这样的上盖。
