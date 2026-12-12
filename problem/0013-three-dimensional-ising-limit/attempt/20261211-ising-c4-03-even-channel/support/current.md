# 任意实紧窗的整锥模期望与条带法向导数

ising-03，Lacia。版本 1，2026-12-12 UTC。沿用本端[联合谱条带 (2)–(3)](rapidity.md)、[高斯压力稿 (2)](gaussian.md#一个单调量)的候选输入。此处**不要求**任一整枚高斯的压力有限。第一节是一般 Hilbert 空间引理。其余各节用增广网的标准直和项，量纲按 $4\alpha b=m^2+k^2$，能量 $E=\alpha+b$。结果用于[单质量窗判据](local.md)。

## 半阶域上的法向导数

令 $D$ 自伴，实谱坐标为 $x,\eta$，$e^{itD}$ 对实有界乘法作 $h(x,\eta)\mapsto h(x+t,\eta)$，不要求谱重数为一。令 $\xi\in\operatorname{Dom} e^{-\pi D}$。取复光滑紧支乘子 $h(x,\eta)$。实际只需它关于 $x$ 的 Fourier 表示及其一阶矩按乘子范数绝对可积。则 $h\xi\in\operatorname{Dom} D_-$，$D_\pm=\max(\pm D,0)$，而且

$$
 \boxed{\displaystyle
   \lim_{\theta\downarrow0}
    \frac{\|h\xi\|^2-
       \|(h+i\theta\partial_x h)e^{-\theta D}\xi\|^2}{\theta}
                  =2\langle h\xi,Dh\xi\rangle .}                    \tag{1}
$$

右边按谱期望理解，允许正无穷。无需 $h\xi$ 属于任何非零角度的指数域。

证明。置 $W_\theta=e^{-\theta D_+}$。乘子 $\exp(i s x)$ 将 $D$ 谱平移 $s$，$\eta$ 的乘子与 $D$ 强对易。由 $u\mapsto u_\pm$ 的 Lipschitz 常数为一及 Fourier 积分，$h$ 保持 $D_\pm$ 的域，$[D_\pm,h]$ 有界。于是 $h\xi\in\operatorname{Dom}D_-$，且

$$
      \frac{[h,W_\theta]}{\theta}\longrightarrow [D_+,h]
                      \qquad\text{强收敛}.
$$

事实上对 $\exp(i s x)$，左边移出乘子后为
$(e^{-\theta D_+}-e^{-\theta(D+s)_+})/\theta$，由 $|s|$ 支配。对 $\xi$ 另有 $(e^{-\theta D}-W_\theta)\xi/\theta\to D_-\xi$，用负端指数域即可。所以

$$
    \frac{h e^{-\theta D}\xi-W_\theta h\xi}{\theta}
        \longrightarrow hD_-\xi+[D_+,h]\xi
                        =D_-h\xi-i(\partial_x h)\xi .
$$

加回 (1) 的导数项，取范数平方的一阶差，利用
$(\|h\xi\|^2-\|W_\theta h\xi\|^2)/\theta\to2\|D_+^{1/2}h\xi\|^2$
即得结论。

取 $E=e^x c(\eta)$，其中 $c$ 在给定紧集上光滑且正。若 $h=(1-iE)\phi$，$\phi$ 实光滑紧支，则 (1) 中的 $h+i\theta\partial_x h$ 可换为 $(1-i e^{i\theta}E)\phi$。因为只少了 $i\theta(1-iE)\partial_x\phi$ 及 $O(\theta^2)$，被删一次项与零阶项的内积实部为零。这里实振幅是必要条件。

## 磁质量的标准部分

令 $P$ 是整锥标准直和项的投影。记 $j$ 为单磁波的等距包含，源空间为 $L^2(db\,dk\,d\rho_X(m)/b)$。$P$ 约化物理平移及保持时间方向的 Lorentz 群，同 07 [标准部分](../../20261211-ising-c4-07-radial-comparison/orbit/entropy.md#整锥内的标准部分)。故

$$
                j^* P j=\vartheta(m),\quad 0\le\vartheta\le1,\qquad
                d\rho_{\rm s}=\vartheta\,d\rho_X .
$$

确实平移在源空间有简单联合谱，压缩后为乘法。定质量时零旋转在 $k$ 上作任意 $b$ 倍平移，推进把 $b$ 乘任意正常数，先取有理群参数再按可测平移不变性即得独立于 $k,b$。标准部分的质量谱绝对连续，由[高斯稿末节](gaussian.md#有限极限排除奇异质量)的 Borchers 伸缩论证，故 $d\rho_{\rm s}=w(x)dx$，$x=\log m$。

若 $\rho_{\rm s}\ne0$，令 $\xi=Pj[(1-iE)^{-1}]$。这是[联合谱稿的实测试](rapidity.md#实测试)投到标准部分，非零。投影仍是标准实空间的向量，因为整锥实空间是标准部分与其复部分的正交直和。联合动量谱的初始密度正是

$$
      v_0(x,\eta)=\frac{e^x w(x)}{1+e^{2x} c(\eta)^2},
       \qquad \eta=(u,v)=(b/m,k/m),\quad d\eta=du\,dv/u,
       \quad c(\eta)=u+(1+v^2)/(4u).
$$

投影与动量谱对易，故只把原质量谱换成 $\rho_{\rm s}$。联合谱稿从此实测试起到 (3) 的证明只使用标准部分的 Borchers 关系和上述初始密度，故逐式适用。特别地

$$
 w>0\ \text{几乎处处},\qquad \int e^{-|x|}|\log w(x)|dx<\infty .
$$

令 $D$ 为此标准部分的 $D_+$，$d_\theta(x,\eta)$ 按[联合谱稿 (3)](rapidity.md#一层损失的向下传递)读，底向量改取本页的 $\xi$。由 (1) 及随后的实振幅替换，对任意实光滑紧支 $\phi=\phi(x,\eta)$，

$$
 \begin{aligned}
  2\langle (1-iE)\phi\xi,D(1-iE)\phi\xi\rangle
      =\lim_{\theta\downarrow0}\frac1\theta\int
                 & \phi(x,\eta)^2 e^x\\
                 &{}\times
       \big(w(x)-e^{(P_\theta*\log w)(x)-d_\theta(x,\eta)}\big)
                                                      dx\,d\eta .
 \end{aligned}                                                       \tag{2}
$$

这给紧质量窗而不要求它有解析延拓。

## 任意单磁窗

取实 $g\in C_c^\infty(0,\infty)$，在负质量侧用偶延拓，采用[高斯压力稿](gaussian.md)的 $d_X,H_X$。有

$$
 \boxed{\begin{aligned}
 \ell_X[g]&:=\lim_{t\to\infty}
          \frac{d_X(e^{-it m^2}g)}{4t}\ \in\ \mathbb R\cup\{+\infty\},\\
       &=8\pi^2\lim_{\epsilon\downarrow0}
             H_X\!\left[\frac{\epsilon g(m)g(n)}
                                  {\epsilon^2+(m^2-n^2)^2}\right].
 \end{aligned}}                                                     \tag{3}
$$

这是[高斯稿 (2)–(3)](gaussian.md#一个单调量)把实 $f_a$ 换成 $g$ 的同一证明。$g$ 的相位微分只有纯虚交叉项，故
$t\|m g\|^2-\|\Lambda J(e^{-it m^2}g)\|^2/(4t)$ 非减，且与第一行差一个趋零的项。域和分布换序也按该稿的偶 Schwartz 估计。$H_X$ 的规范见 02 [压力核 (1)](../../20261211-ising-c4-02-entropy/glide/diagonal.md)。

若 $\int g^2d\rho_X>0$ 且 $\ell_X[g]<\infty$，则 $\rho_{\rm s}\ne0$ 并且

$$
         g^2(d\rho_X-d\rho_{\rm s})=0.                              \tag{4}
$$

确实取任意实光滑紧支外波 $A(b,k)$，纵动量离零，$\int A^2 db\,dk/b=1$。波 $\Phi=j[A g]$ 在截锥模生成元上的期望随截面送远趋于 $\ell_X[g]$，由高斯稿 (2) 及该稿的单调收敛即得。极限有限迫使 $P\Phi=\Phi$，其范数给 (4)。故

$$
      \ell_X[g]=\langle\Phi,D\Phi\rangle,\qquad
      \Phi=(1-i E)\phi\xi,\qquad
      \phi(x,\eta)=A(e^x u,e^x v)g(e^x).
$$

此处最后一个实窗正好符合 (2)。若原质量不给 $g$ 任何平方质量，则 (3) 的第一行直接等于零，无须对 $\rho_{\rm s}$ 作断言。
