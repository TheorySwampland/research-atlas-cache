# 直读一阶调和矩的加权方差

本页用[同一团的方差 (1)](cluster.md)、[二次矩上盖 (2)–(6)](variance.md)和[全段标定 (1)、(4)–(5)](../global/line.md)及其候选前提。仍对任一实际切线 $X$，两点核以 $K_X(1)=1$ 归一。只固定两个有正距的横窗和实 $\eta\in C_c^\infty(I\times J)$。$i,j$ 表两端，$j\ne i$，$r=z-y$，$w=w_z=(Y-y)/r$。

## 第三个位置

写 $T=b a e^{-\epsilon a}Z$，$m_i,V_i$ 取前稿定义。对 $\xi=b^2\xi_*$，$\xi_*$ 为前稿的推进 Gaussian 测试或闭楔应力测试，有
$$
 \boxed{\quad
      \langle\xi,m_j V_i T\eta\rangle
           = C_{i,\epsilon}[w(1-w)]
                   +\tfrac12\langle\xi,w(1-w)Z_\eta\rangle
                        +O(\epsilon^\gamma).
        \quad}                                                     \tag{1}
$$
$C_{i,\epsilon}[w(1-w)]$ 是 $C_{i,\epsilon}(Y^l\xi;a_l\eta)$ 的和，$\sum_{l=0}^2 a_l(y,z)Y^l=(Y-y)(z-Y)/r^2$。同一规则用于其它端点权。这里 $m_j V_i$ 只在至少三个不同横位置出现时才可能非零，因两个窗的截断不交。无须假定 $Y$ 已限于内段。

证明只须将前稿 (1) 第一槽加上 $w_j$，再将左侧的 $w_j$ 换成 $m_j$。前一操作允许，因为 $Y\xi=b(bY)\xi_*$，两次零旋转也能落在原测试，所需推进 Gaussian 仍可带固定指数。对后一操作，(5) 型支撑半径 $d$ 下，输出上
$$
                   0\le V_i\le C d^2 .
$$
事实上用使距离平方至多 $d^2$ 的那一对端点，$V_i\le m_i A_i$ 逐谱点成立，$A_i\le Cd^2$。这次 $V_i$ 没有输入标号，可以直接用作左乘子的上盖。于是 $\Delta_{\chi_j}V_i T$ 与[二次矩稿 (2)](variance.md)次行有同样的界，且可去掉对数根号。重复该稿的传播分割，对 $d\ge1$ 的部分用 $V_i$ 有界。再按前稿末节的 $b$ 积分，得严格幂小误差，证 (1)。

## 积分读数

令 $q(b)$ 为 $\log b$ 上非负实 Gaussian，归一 $\int q(b)\,db/(4\pi b)=1$。取非负偶窗 $\rho\in C_c^\infty(\{1<|k|<2\})$，$\int \rho(k)\,dk/(2\pi)=1$，$\rho_h(k)=h^{-1}\rho(k/h)$。取 t16w [应力波 (1)、(7)](../../20261211-conformal-locality/shellflux/packet.md)的零端平坦函数 $H$。对固定 $e,h>0$ 使用
$$
   \xi_{e,h}=q(b)\rho_h(k)\,
             J_t\!\left[H(e^2(M^2+k^2))\frac{M^2}{M^2+k^2}\right].
$$
因 $k$ 支离零，它以及除去 $b^2$ 的版本可用应力稿的单独偶行构造。其低频截断按该稿末节去除，所需有限个 $Y$ 导数在 $|k|\ge h$ 处只花固定幂。固定 $h$ 时 $b^{-2}q(b)$ 只是平移及倍乘 Gaussian。故 (1) 可在这枚测试上读出。下式中 $C$ 亦用同一枚 $\xi_{e,h}$。
$$
 \boxed{\begin{split}
   &\lim_{h\downarrow0}\lim_{e\downarrow0}\lim_{\epsilon\downarrow0}
      \left[
        \langle\xi_{e,h},m_j V_i T\eta\rangle
                     -C_{i,\epsilon}[w(1-w)]
      \right]\\
   &\hspace{12mm}
     =\tfrac12\iint\eta(y,z)\int_0^1 P_X(r,v)\,dv\,dy\,dz
      =\tfrac14\iint\eta(y,z)\frac{I_{1,X}(r)}{r^2}\,dy\,dz .
 \end{split}}                                                       \tag{2}
$$
必须先对差取极限。第一份读数只用至少三个位置的谱，第二份保留一枚磁点的横移曲率响应。若至多两点的支持条件在全部 $J_t$ 质量波的谱上成立，则第一份读数逐个参数已经为零。这里没有作此假设。

## 两个输入截断

由 (1) 第一个极限为 $\tfrac12\langle\xi_{e,h},w(1-w) Z_\eta\rangle$。纵向积分已归一，余下看截面。固定 $h$，把质量系数改写成
$$
             H(e^2 M^2)-\frac{k^2}{M^2+k^2}+o(1).
$$
这里余项在 $(1+K^2)^{s/2}$ 图中趋零，$2\beta-1<s<1/2$。确实两份 $H$ 的差对 $k$ 在固定紧段有上盖 $C_{n,h}e^2(1+eM)^{-n}$，对真实剪切累积质量 $O(R)$ 作平方积分即可。第二份有理项的磨光用支配收敛。$w(1-w)$ 乘双磁波本身可按负阶图读取，因 $Y^l\zeta$ 可用[端点插值 (1)](../../20261211-conformal-locality/shellflux/profile.md)换成有界乘子。

对第一份 $H(e^2 M^2)$ 应用 02 [仿射扣除 (6)](../../20261211-ising-c4-02-entropy/front/profile.md#端点的仿射扣除)，说明窗的更换。该式用余弦原像紧支的 $H_0(eM)$，$H_0(0)=1$。因 $H(M^2)$ 为偶 Schwartz，差 $H(M^2)-H_0(M)$ 的原像是积分零的偶 Schwartz 函数。把它按半径 $2^l$ 分割，在相邻两段之间用一枚光滑偶概率窗转交每段的累积积分，就得到积分各为零、半径 $C2^l$ 且缩回单位支撑后每个固定半范数任意逆幂小的和。每片在 $J_t$ 后支于 $\Lambda\le C e2^l$，由[三半阶支撑](../orbit/fiber.md)。此时在双磁波上将 $w(1-w)$ 换成 $\Lambda^2/r^2$，由[半圆替换 (1)](../../20261211-conformal-locality/midpoint/arc.md)。每片用光滑大长度窗作此换元，覆盖该片及磁端支撑。作用 $\Lambda^2$ 后，普通范数至多 $C_N 2^{-Nl}e^{3/2}$，质量一阶图至多 $C_N 2^{-Nl}e^{1/2}$。后者直接用 $\Gamma_{\Lambda^2}=4\Lambda^2$ 的型恒等式，$M^2$ 作用在该片前的普通范数至多 $C_N 2^{-Nl}e^{-5/2}$，而 $\Lambda^4$ 后至多 $C_N 2^{-Nl}e^{7/2}$。因而总差趋零。上盖对固定 $h$ 的横窗也成立。

于是第一份在 $e\downarrow0$ 后为
$$
    \iint\eta(y,z)
      \left\langle -\tfrac r2\partial_\ell^2
               [\mathbf1_{0<\ell<r}P_X(r,\ell/r)],
          \ \varphi_h(y+\ell)\tfrac\ell r(1-\tfrac\ell r)
      \right\rangle_{\rm dist} dy\,dz ,
$$
其中 $\varphi_h$ 是 $\rho_h$ 的逆 Fourier 变换。它在任一紧段按全部固定导数趋于一。将两导数移至测试，极限恰为 $\iint\eta\int_0^1 P_X(r,v)\,dv$。对第二份有理项，单个 $k$ 在零附近的质量正 $s$ 阶范数为 $O(\sqrt{|k|})$，由剪切质量上盖按 $M\asymp|k|$ 的两边积分。双磁波乘 $w(1-w)$ 的定频负阶上盖则在紧段一致，见[全段标定 (2)](../global/line.md)及其 $Y$ 幂版本。故该项用 $\rho_h$ 平均后趋零。至此得到 (2)，末个等号用 t16w [一阶调和矩](../../20261211-conformal-locality/escape/length/average.md)。

**待证的符号**　在每枚实际切线和所有非负分离 $\eta$ 上，若 (2) 左边非正，则该一阶判据及其上游可给完整 Comparator C。$m_j V_i$ 的正性本身没有给出这个交叉读数的正性或它与曲率项的大小关系。
