# 线段压力的竖线及相反光荷的远端符号

ising-max-10，Lacia。题定三维单位耦合、临界零场无限体积自由态。接[复热半平面 (1)](half.md)（dbe4d8e1）及其候选前提。另用 t16w [单条线段 (1)](../../20261211-conformal-locality/light/single.md) 和 07 [二次横移 (1)](../../20261211-ising-c4-07-radial-comparison/parabola/commutator.md)，Git blob a5fdb408、580ebda2。这里换用实际欧氏二点选择见证。03 的热高斯压力单调性沿用[该稿 (2)](../../20261211-ising-c4-03-even-channel/support/gaussian.md#一个单调量)（ae0c4044）。

## 远端的必要符号

写 $\mathcal P_X(y)=P_X(1,1/2+iy)$，$P_X(r,w)$ 为 t16w 的线段双原函数，勿与半平面稿的单个热波读数混淆。若完整 Comparator C 失败，则对任意预先指定的有限 $B>0$，有**同一枚非固定**切线满足
$$
 \boxed{\quad
       \log K_X(e^s)\le K_X'(1)s\quad (|s|\le B),\qquad
       \inf_{y\in\mathbb R}\frac{\mathcal P_X(y)}{1+|y|}>0.
            \quad}                                                   \tag{1}
$$
其中 $K_X(1)=1$。此处的见证与[复热半平面](half.md)的见证可以不同。

采用 07 的光坐标 $u=t_{\rm phys}-x,\ v=t_{\rm phys}+x$，$4ab=k^2+M^2$。令 $A,B_-$ 为两相反二次光荷，$\psi=\Psi(i e_0/2)$ 为实空间原点的磁点波，已作虚时间 $1/2$ 平移。对 $v(x,y)=e^{ix P_x+iy P_y}\psi$ 令
$$
   C(x,y)=\Im\langle A v(x,y),B_- v(x,y)\rangle,\qquad
           C_2(x)=C(x,1)-C(x,0).
$$
取 07 同序、第二槽线性。则 (1) 的切线上
$$
       \boxed{\qquad
             \limsup_{x\to+\infty} C_2(x)<0,\qquad
             \liminf_{x\to-\infty} C_2(x)>0 .
                   \qquad}                                         \tag{2}
$$
因 $C_2$ 为奇实解析函数，它的实零点至多有限个。这加强 07 在一枚见证上除离散集外非零的结论。这里不是把两荷在磁空间先分别压缩，亦未要求它们有共同乘积域。

## 按热时间混合

取正测度 $d\omega(l)=\frac{\sqrt\pi}{2} l^{-1/2}e^{-l}dl,\ \alpha=1/(4l)$。对每个 $l$ 用
$$
        H_l=\alpha H,\quad Q_l=\alpha^{-1}Q,\quad
            n_l(t)=n(\alpha t),\quad U_{l,z}=U_{\alpha z}.
$$
记
$$
   p_l(y)=-4|z|^2 n_l'(1)-\|Q_l^{1/2}U_{l,z}\|^2,\qquad z=1/2+iy.
$$
这等于 $\mathfrak d_X(e^{-\alpha z m^2})/\alpha$。由 t16w (1) 的积分和正轴内全纯延拓，以及二点的 Gaussian 积分，精确有
$$
 \boxed{\qquad
     \bar n(s)=\int n_l(s)d\omega(l)=\tfrac14\sqrt{s}\,K_X(\sqrt{s}),
            \qquad \mathcal P_X(y)=\int p_l(y)d\omega(l).
        \qquad}                                                      \tag{3}
$$
第一式也可直接用 $\int_0^\infty l^{-1/2}e^{-l-sm^2/(4l)}dl=\sqrt{\pi}e^{-\sqrt{s}m}$。对 $y$ 取任何有限紧段，$|p_l(y)|\le C n_l(1)$，只须在 $\sqrt\alpha$ 的单位上用共同的 Gaussian 分片。

在[小步长稿 (2)](small.md)取
$$
     f_X(s)=\log(\bar n(e^{2s})/\bar n(1))=s+\log K_X(e^s).
$$
$g$ 与导数连续由正距离的 Laplace 收敛。并用半平面稿的前三族取到同一枚非固定 $X$，得到 (1) 第一式。以下先证明在**任意**一枚非固定 $X$，对
$$
                 \ell_l(x)=\log(n_l(e^{2x})/n_l(1))
$$
有
$$
   p_l(y)+ n_l(1)\mathcal J_y(\ell_l)>0,\qquad
   \lim_{y\to\infty}\frac{p_l(y)}{4y}
              +\tfrac12 n_l(1)\mathcal J_\infty(\ell_l)>0 ,          \tag{4}
$$
其中每个 $\mathcal J$ 是居中正测量的极限，读零点取值为零的函数。

具体对第一式，令 $u=1/2+\epsilon+iy$，$w=1-1/\bar u$，$x$ 取[半平面稿 (3)](half.md#同时选出的尺度比较)的 Poisson 分布。取
$$
     \mathcal J_y(\ell)=
          2|z|^2\lim_{\epsilon\downarrow0}\epsilon^{-1}E\ell(x).
$$
只对 $\ell_l$ 和 $f_X$ 用。该极限存在，且对固定 $y$ 在 $l$ 上一致有界。确实圆周参数下边值函数在 $w$ 所趋的边点附近光滑，减去切向一次项后，对称 Poisson 差商由二阶导上盖控制。远处仅有同一对数奇性。细节为把 $\zeta=(w/|w|)e^{i\varphi}$ 用于小 $\epsilon$，$x(0)=O_y(\epsilon)$ 有导数极限，减去 $\ell(x(0))$ 及局部的奇一次项后，$|\varphi|$ 小处的余量至多 $C_y\varphi^2$，其余部分移回原 $\zeta$ 坐标作支配收敛。用到 $\ell_l$ 有一致的一二阶导数。第一式随即由半平面稿 (5) 的**第一步**及该稿边界导数证明得到，对每个 $l$ 都可用，因为换单位后仍非固定。

第二式取
$$
        \mathcal J_\infty(\ell)=\int_0^\infty
              (\ell(x)+\ell(-x))\frac{\cosh x}{\pi\sinh^2x}\,dx .
$$
由 03 严格性 (1) 和半平面稿 (4) 后的换算得到，极限允许正无穷。两式中的非固定严格性都没有用到这一枚切线上的同时符号。

## 取混合后保留严格性

置 $d\pi(l)=n_l(1)d\omega(l)/\bar n(1)$。由 Jensen，
$$
         \int \ell_l(x)d\pi(l)\le f_X(x).
$$
对取定的见证，右边在前三族下均值均非正。先用 $\epsilon>0$ 的概率，再除 $\epsilon$ 取极限，或对称删小段后去掉截断。由上述共同界，
$$
              \int \mathcal J_y(\ell_l)d\pi(l)\le0
                         \quad (y\in\mathbb R\cup\{\infty\}).
$$
故 $\mathcal P_X(y)>0$ 对每个有限 $y$ 成立。

对 $y>0$，03 单调性给
$$
        \frac{p_l(y)+ n_l'(1)}{4y}
                        \quad\text{随 }y\text{ 非减}.
$$
在 $y\ge1$ 上有可积下盖 $-C n_l(1)$。故 (4) 的无穷端严格性由单调收敛给
$$
  0<\lim_{y\to\infty}\frac{\mathcal P_X(y)}{4y}\le+\infty .
$$
再用偶性、实解析性，得 (1)。同一单调性表明
$$
      \mathcal P_X'(y)\ge
          \frac{\mathcal P_X(y)+\bar n'(1)}{y}
                                        \qquad(y>0).
$$
07 的 (1) 在 $t=1/2$ 给 $C_2(x)=i\partial_w P_X(1,1/2-ix)=-\mathcal P_X'(x)$。因此有 (2)，并且
$$
           -\int_0^x C_2(s)ds=\mathcal P_X(x)-\mathcal P_X(0).
$$

若对每一枚实际切线都有 $\limsup_{x\to+\infty} C_2(x)\ge0$，即足完整 C。反向固定时 $C_2=0$。没有证明该远端测量，题面量词见[全格距归约](../predict/single.md#对题面量词)。
