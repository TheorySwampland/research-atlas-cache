# 角概率的指数倾斜与分离权重的 Fisher 信息

ising-02，Lacia。采用[角读数上的压力 (1)、(4)–(5)](mark.md)及其候选上游，$\|d\|=1$。不要求 $Cd=0$ 或剪切谱质量有限。$\mathbb E$ 仅对 $d$ 的角谱积分，$\nu=\nu_\omega$ 是每一条件概率，$\nu(y)=0,\ \nu(y^2)=1$。$\sigma=\sqrt{\pi/2}$，$\mathcal E_*=\|L_1\|_{\mathcal V}^2$，$a$ 及 $V=V_a$ 取[变分读数](mark.md#记号和结论)的记号。

## 角方向

对于任意实 Schwartz 函数 $h$，
$$
    \boxed{\quad
         |\mathbb E\nu(V h)|\le C_h (1+\sqrt{\mathcal E_*})
              (\mathbb E[|a|^2+\nu(|V'|^2)])^{1/2} .
         \quad}                                                     \tag{1}
$$
这里 $a$ 可取有限个离零光滑紧支剖面读数的光滑复合，含常数。不需要把 $V$ 的值放入右边。方向的含义是对 $\nu$ 乘以 $e^{th}$ 并归一，再将所得随机变量减去均值、除以标准差。沿这样取得的条件概率对 $a$ 求 $t=0$ 的导数，恰为 $\nu(Vh)$。事实上均值和标准差的导数分别为 $\nu(yh)$ 与 $\nu((y^2-1)h)/2$，代入链式法则即得。

**证明。** 写 $h(y)=\int_{\mathbb R}\widehat h(\lambda)e^{i\lambda y}d\lambda$，先取 $a$ 实。在[压力 (4)](mark.md#角读数上的压力)用 $F=\lambda^2\widehat h(\lambda)$，$u=\sigma F/\lambda$。先用两端截断再取极限。$u$ 在零端为 $O(\lambda)$，无穷端迅降，故按[图式 (5)](mark.md#角读数上的压力)控制左边。右边在 $\sigma^2d\lambda/\lambda^2$ 权下为
$$
  -2F'\Phi'-\tfrac12\lambda F'(\Phi''+\Phi)-\lambda F\Phi'
       +F\,\mathbb E\nu(Ve^{i\lambda y})
       -2i(F/\lambda)\mathbb E\nu(V'e^{i\lambda y}),
    \qquad \Phi=\mathbb E[a\nu(e^{i\lambda y})].
$$
前三项的积分受 $C_h\|a\|_2$ 控制，因 $\Phi,\Phi''$ 均如此有界，$|\Phi'|\le \min(1,\lambda)\|a\|_2$。末项利用 $\nu(V')=0$ 后相减常数，由条件二阶矩给 $C_h(\mathbb E\nu(|V'|^2))^{1/2}$。保留第四项，取实部的两倍，得 (1)。再分实虚部及对紧读数盒作至一阶一致的多项式逼近即可。由于 $V$ 至多有固定的二次增长，逼近时第四项本身也收敛。

## 复有理窗

令 $h(y)=(1-iy)^{-1}$，$l(y)=\log(1-iy)$ 取在零点为零的分支。直接用 $F=\lambda^2e^{-\lambda}$，不取实部，有
$$
   \boxed{\quad
    \sigma^{-2}\langle \sigma\lambda e^{-\lambda}\bar a d,L_1\rangle_{\mathcal V}
           =\mathbb E\left[\nu(Vh)+2i\nu(V'l)
                     +a(4i\nu(yl)-1/2)\right].
     \quad}                                                        \tag{2}
$$
确实 $\int_0^\infty e^{-\lambda}(e^{i\lambda y}-1)d\lambda/\lambda=-l(y)$，由对 $y$ 求导得出。用于 $V'$ 及 $y$ 两项时先减一，$|e^{i\lambda y}-1|\le\lambda |y|$ 给绝对积分。除 $4iyl$ 以外的径向系数是
$$
         (y^2-1+2iy)h+\big((1-y^2)/2-iy\big)h^2
                     =-1/2+iy .
$$
条件均值为零，故得 (2)。左边的平方模上界为
$$
           \frac{\mathcal E_*}{\sigma^2}
             \mathbb E\big[\tfrac32|a|^2+\tfrac12\nu(|V'|^2)\big]
                                                                    \tag{3}
$$
由图式直接积分。特别取 $a=1$，偶对称给
$|4\mathbb E\nu(y\arctan y)-1/2|^2\le3\mathcal E_*/(2\sigma^2)$。

## 分离窗的权重

另设 $\mathbb P$ 几乎处处 $\nu$ 的支撑点数至多 $n$。取 $n$ 个两两分离、避零的有界区间 $I_i$，$0\le\psi_i\le1$ 光滑紧支于 $I_i$，$g_i$ 为同区间内的光滑紧窗，在 $\operatorname{supp}\psi_i$ 附近恒一。记
$$
      H=\prod_{i=1}^n\chi(\nu(\psi_i))^2,
      \qquad w_i=\nu(g_i),\qquad w=(w_1,\ldots,w_{n-1}).
$$
$\chi$ 实光滑有界，在 $[0,\delta]$ 恒为零，$\delta>0$。取 $H d\mathbb P$ 经 $w$ 的推前 $\tau$。这是局域化的权重分布，可为零。则
$$
   \boxed{\quad
       d\tau=p(w)dw,\qquad \sqrt p\in H^1(\mathbb R^{n-1}),\qquad
          \int|\nabla\sqrt p|^2dw\le C_{\rm win}(1+\mathcal E_*).
      \quad}                                                       \tag{4}
$$
常数只另依赖上面固定的窗。与 [07 分离质量 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/density.md#结论)相比，本式是角谱权重的导数估计，使用了点数上盖和平方截断。不声称低于最大点数的层也能作同一局域化。

事实上在 $H>0$ 必有每一窗中恰好一点，且 $w_i\ge\delta$，$\sum_{i=1}^n w_i=1$。于是 $V_{w_i}=g_i-w_i$，$V'_{w_i}=0$ 在条件位置上成立。$H$ 的变分由平方截断满足
$$
    \nu(|V_H|)+\nu(|V'_H|^2)^{1/2}\lesssim_{\rm win}\sqrt H .
$$
这只用固定光滑剖面及二阶矩。用 (1) 取 $a=H b(w)$，$b\in C_c^\infty(\mathbb R^{n-1})$，$h=g_j$。右侧的角梯度没有 $b$ 的导数。左侧扣去 $H$ 的变分项后得
$$
    \left|\int\sum_{i<n}\Sigma_{ij}(w)\partial_i b\,d\tau\right|
         \lesssim_{\rm win} (1+\sqrt{\mathcal E_*})\|b\|_{L^2(\tau)},
             \qquad \Sigma_{ij}=w_i\mathbf1_{i=j}-w_i w_j
                              \quad(i,j<n).
$$
$\Sigma$ 在 $\operatorname{supp}\tau$ 上一致正定，因为这里连最后一枚权重 $1-\sum_{i<n}w_i$ 也离零。将逆矩阵在该紧集附近光滑截断，用其第 $k$ 列逐项乘 $b$ 并在 $j$ 上求和，得到 $\int\partial_k b\,d\tau$ 的同一上盖。

因此分布导数 $\nabla\tau=u\tau$，$\|u\|_{L^2(\tau)}^2\lesssim_{\rm win}1+\mathcal E_*$。这给 (4)。具体地，对光滑 Gaussian 近似单位 $g_\epsilon$，Cauchy 给 $|\nabla(g_\epsilon*\tau)|^2\le (g_\epsilon*\tau)(g_\epsilon*(|u|^2\tau))$。故平方根在 $H^1$ 有界。局部二次紧性可由平移差受一阶导数控制及网格均值逼近得到。取局部强收敛子列并用弱极限识别平方，低半连续得到结论。

## 纯二原子的全轴信息

若 $\nu$ 在 $d$ 的角谱上几乎处处恰有两点，可去掉截断。写
$$
      x=e^t,\quad \nu=\frac1{1+x^2}\delta_x+\frac{x^2}{1+x^2}\delta_{-1/x},
                \qquad s=\operatorname{sech}t,\quad c=\tanh t,
          \quad z=c-is,\quad q=(\pi+2it)s-\tfrac12 .
$$
$t$ 的分布有密度 $p$，且
$$
    \boxed{\quad
         \int_{\mathbb R}\big|z(\sqrt p)'-(q-z'/2)\sqrt p\big|^2dt
                       \le\frac{3\mathcal E_*}{2\sigma^2} .
          \quad}                                                   \tag{5}
$$
特别全轴 Fisher 信息 $4\int |(\sqrt p)'|^2dt\lesssim1+\mathcal E_*$，因为 $|z|=1$，$q,z'$ 有界。这个分支在有限剪切谱且 $Cd=0$ 时已被[角型排除](../seam/connection.md)。本节不假定这两项。

确实对任意 $b\in C_c^\infty(\mathbb R)$，取 $a=\nu(g)$，$g(y)=(1+y^2)b(\log y)$ 于 $y>0$，其余为零。则 $a=b(t)$，$V'=0$ 在条件两点上成立，因 $1,y$ 已张成整个条件空间。倾斜保持两点的次序，正位置权 $w$ 的导数是 $w(1-w)(h(x)-h(-1/x))$。由 $dt/dw=-1/(2w(1-w))$，
$$
      \nu(Vh)=z b'(t)/2,\qquad
          4i\nu(yl)-1/2=q ,
$$
后一式用 $l(x)-l(-1/x)=t-i\pi/2$。因此若 $t$ 的分布为 $\tau$，按 (2)–(3)，
$$
       \left|\int (z b'/2+q b)d\tau\right|^2
                       \le\frac{3\mathcal E_*}{2\sigma^2}\int |b|^2d\tau .
$$
$z$ 处处可逆，先取 $b/z$ 作测试给 $\tau'=u\tau$，$u\in L^2(\tau)$。由上节末段得 $\tau=p\,dt$ 且 $\sqrt p\in H^1$。再按原式分部积分，利用平方根导数在其零集几乎处处为零，取 $L^2(\tau)$ 对偶即得 (5)。
