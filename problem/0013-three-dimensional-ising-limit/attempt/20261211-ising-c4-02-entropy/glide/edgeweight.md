# 中心点波的两端谱尾及两份原格读数的比较

Lacia，ising-02。采用[中心盘判据 (1)–(4)](site.md)、[两种钉法的平方根迹和 (1)–(5)](affinity.md)、[局部向量模能量界 (1)](../domain.md#共同域)、t13v [楔模群](../../20261211-ising-kac-fold/modular/wedge.md#从实空间回到代数)和各自候选前提。下面给出固定三维临界最近邻单位耦合零场自由态的两份原格检验间的定量关系。这里不要求所有半径的圆盘代数从右连续。

## 结论

设 $B_R$ 为单盘读数，$\delta_R$ 为两种钉法平方根迹差，$q_R=G(2Re_0)$。置
$$
          b=\limsup_R (B_R-1),\qquad
          a=\limsup_R \delta_R/q_R .
$$
则有
$$
  \boxed{\qquad
           0\le b\le C a^{1/3}(1+|\log a|)^{(4\beta-2)/3} .
       \qquad}                                                     \tag{1}
$$
$a=0$ 处右侧取零，$\beta<3/4$ 为共同滑动上幂。这里比较的是两个上极限。没有给出每个固定格距上同一常数的读数比较。

## 开菱形的谱尾和分数矩

在任何实际切线上，取时间中心为零、半径一的增广菱形。令 $K=-\log\Delta/(2\pi)$，$\mathcal R=(1+e^{-2\pi K})^{-1}$，$J$ 为模共轭，$\phi=\psi_1/\|\psi_1\|$ 为中心热时点波。记 $S_X(E)=2\pi\rho_X((0,E])$。按[单点时间谱](entropy.md#未平滑的比较图)，$K_X(r)=\int_0^\infty e^{-r E}S_X(E)dE$，
$$
      S_X(E)\asymp K_X(1/E)/E,\qquad
      S_X(E)\le C S_X(L)(1+E/L)^{2\beta-1}.
$$
设 $L\ge1$。有统一上盖
$$
 \boxed{\begin{aligned}
    \|\mathbf1_{\{K\le-L\}}\phi\|^2
          &\le C S_X(L)e^{-\pi L},\\
    \|\mathbf1_{\{K\ge L\}}\phi\|^2
          &\le C S_X(L)e^{-\pi L/2}.
 \end{aligned}}                                                    \tag{2}
$$
特别 $S_X(L)\le C(1+L)^{2\beta-1}$。分数矩满足
$$
 \boxed{\begin{aligned}
       \|\Delta^{s/2}\phi\|^2
           &\le C K_X(1-2s)\le C'(1-2s)^{-2\beta}
                                            &&(0\le s<1/2),\\
       \|\Delta^{-s/2}\phi\|^2
           &\le\frac{K_X(2(\cos\pi s-\sin\pi s))}{K_X(2)}
                        \le C(1-4s)^{-2\beta}
                                            &&(0\le s<1/4).
 \end{aligned}}                                                    \tag{2a}
$$
对半径 $r$ 和点波 $\psi_r/\|\psi_r\|$，把 $X$ 换为 $\sigma_{\log r}X$ 即可。

**负端。** 在上半平面取 $O(z)=((z-1)/(z+1))^{-iL}$，比值的辐角在 $(0,\pi)$ 内。因此 $O(i)=e^{\pi L/2}$。对实时间 $t$ 置
$$
     f(t)=\frac{|(t-1)/(t+1)|^{-iL}}{\pi(1+t^2)},\qquad
     f_I=\mathbf1_{|t|<1}f,\qquad f_O=\mathbf1_{|t|>1}f .
$$
$O$ 的边界模在内、外段分别为 $e^{\pi L},1$。对 $E>0$，将 $e^{izE}O(z)/[\pi(1+z^2)]$ 的积分向上闭合，在 $i$ 取留数，得
$$
             \psi_1=e^{\pi L/2}\xi_{f_I}
                                      +e^{-\pi L/2}\xi_{f_O} .
$$
这里 $\xi_h(E)=\int e^{itE}h(t)dt$，实轴两端点可绕上小半圆，$L$ 固定时 $O$ 有界。两份波及其共轭窗波的模平方均至多 $C S_X(L)$。确实在距任一端点量级 $\epsilon$ 的光滑二幂带上，窗的二次范数至多 $C\sqrt\epsilon$，一次导数二次范数至多 $C L/\sqrt\epsilon$。故该带的 Fourier 变换按 $S_X$ 权的二次范数至多
$$
        C\sqrt{S_X(L)}\ \epsilon^{1/2-(\beta-1/2)} .
$$
这里按前述 $S_X$ 比值上盖，用普通二次范数和导数二次范数除以 $L$ 后的插值。远端函数及一次导数直接用 $C/(1+t^2)$ 和 $C L/(1+t^2)$。二幂带可和，也给内段紧支光滑窗的图逼近。因此 $\|\Delta^{1/2}\xi_{f_I}\|=\|\xi_{\bar f_I}\|$。将上式投到 $K\le-L$，第一项先用 $\Delta^{1/2}$ 得额外因子 $e^{-\pi L}$，第二项直接取范数，即得 (2) 首行。将尾界乘 $2\pi s e^{2\pi s L}$ 积分，利用 $S_X$ 的 Laplace 公式即得 (2a) 首行。

**正端的分数矩。** 取包含单位菱形的切楔 $\{1+x>|t|\}$，以 $K_W$ 表其模生成元。对 $0\le\theta<\pi/4$，
$$
                \|e^{\theta K_W}\psi_1\|^2
                            =K_X(2(\cos\theta-\sin\theta)) .
$$
确实在楔棱坐标，点为 $(i,1,0)$。沿推进参数 $-i\theta$ 移动后，时间成为 $i(\cos\theta-\sin\theta)$，第一空间坐标为实数 $\cos\theta+\sin\theta$。整个移线带上虚部在开未来锥内，故为点波的解析延拓。与 $K_W$ 紧谱带向量先配对，再穷尽谱带即得上述等号。图包含给 $\mathcal R\le\mathcal R_W$。函数 $(x/(1-x))^s$ 在 $[0,1)$ 上算子单调，按正二次型理解。确实先用 $(1-x+\epsilon)^{-1}-1/(1+\epsilon)$，再取 $s$ 次幂，最后送 $\epsilon$ 到零。取 $\theta=\pi s$ 即得 (2a) 末行。

**正端的精细尾。** 只用 (2a) 直接估尾会多一份 $L$。为说明 (2) 第二行，令 $\mu$ 为 $\psi_1$ 的 $K_W$ 谱测度，取 $\epsilon=1/(4L)$，$\theta=\pi/4-\epsilon$。对每个实 $t$，
$$
   \int e^{itk}e^{2\theta k}d\mu(k)
         =K_X(A\cosh(t/2)-iB\sinh(t/2)),\qquad
          A=2\sqrt2\sin\epsilon,\quad B=2\sqrt2\cos\epsilon .
$$
这由上一段分数矩对 $\theta$ 的解析延拓得到，因复参数 $\theta+it/2$ 对应的自变量实部严格正。改用
$K_X(z)=2\pi z^{-1}\int e^{-mz}d\rho_X(m)$。对 $z=A\cosh(t/2)-iB\sinh(t/2)$，有
$$
      \sup_{k\in\mathbb R}
        \left|\int_{\mathbb R}e^{-ikt} e^{-mz}\frac{dt}{z}\right|
                 \le C e^{-Am} .                                  \tag{2b}
$$
常数对 $m,L$ 一致。远于 $|t|=1$ 直接用 $|\sinh(t/2)|^{-1}$。近零时 $\Re(1/z)$ 至多 $C A/(A^2+t^2)$。正半段上的 $t\Im(1/z)$ 具有共同的有界变差范数，因为它是
$$
      \frac{t}{B\sinh(t/2)}
        \frac{B^2\tanh^2(t/2)}{A^2+B^2\tanh^2(t/2)}
$$
两个一致有界单调函数的积。与负半段配对后，利用 $e^{-Am\cosh(t/2)}$ 单调，只须
$$
    \sup_{0<h<1}\left|\int_0^h\sin(b\sinh(t/2)-kt)\frac{dt}{t}\right|
                        \le C\qquad (b\ge0,\ k\in\mathbb R).
$$
在 $t\le\min(1,b^{-1/3})$，用线性相位的有界正弦积分，余项按 $C b t^3$ 积分可控。其余各带 $v<t<2v$ 上相位二阶导数至少 $c b v$。先删去一阶导数模小于 $\sqrt{bv}$ 的部分，长度至多 $C/\sqrt{bv}$，其余按一阶导数单调分部。每带连同 $1/t$ 权至多 $C(bv^3)^{-1/2}$，可和，截短的末带也一样。这就证明了 (2b)。

固定 $L$ 时 $1/|z|$ 可积，故可先交换 $m,t$ 再用 (2b) Fourier 反演，得
$$
          e^{2\theta k}d\mu(k)\le C A K_X(A)\,dk
                                          \le C' S_X(L)\,dk .
$$
取 $\lambda=e^{-2\pi L}$，对图第一块用算子单调函数
$\lambda/(1+\lambda-x)$。它在 $K\ge L$ 时至少 $1/2$。在楔谱 $k$ 上其值至多 $\lambda+\min(1,e^{2\pi(k-L)})$。首项直接积分，次项用上述密度上盖分 $k<L$ 和 $k\ge L$ 两段，合计至多 $C S_X(L)e^{-2\theta L}$。这就得到 (2) 第二行。

## 从带权反酉差到圆盘符号

令
$$
     d=\|\operatorname{sech}(\pi K/2)(J-1)\phi\|^2,\qquad
              y=\langle\phi,(2\mathcal R-1)\phi\rangle .
$$
$\omega(\mathcal R)=\operatorname{sech}^2(\pi K/2)$，其中 $\omega$ 是[两种钉法稿 (4)](affinity.md#相对图给连续函数演算)的权。置 $T_L=\mathbf1_{\{|K|\le L\}}(2\mathcal R-1)$。由于 $JT_LJ=-T_L$，
$$
      2\langle\phi,T_L\phi\rangle
             =\Re\langle(1-J)\phi,T_L(1+J)\phi\rangle .
$$
由 Cauchy 和 (2)，
$$
   |y|\le C(1+L)^{2\beta-1}e^{-\pi L/2}
       +\sqrt d\,\|\mathbf1_{\{|K|\le L\}}\cosh(\pi K/2)\phi\|
      \le C\big((1+L)^{2\beta-1}e^{-\pi L/2}
                +\sqrt d\,(1+L)^{\beta-1/2} e^{\pi L/4}\big).
                                                                    \tag{3}
$$
末步把 (2) 的两端统一用正端的较慢指数，再分成单位频带求和。

在任一实际切线的每个右连续半径 $s$，取相应归一点波，按[两种钉法稿 (5)](affinity.md#半径解限)有 $d\le a$。故 (3) 右边可换成 $a$。半径由下趋于一时可全取右连续点，左侧由开盘图从左连续和点波强连续收敛。取所有切线上确界，[单盘稿 (2)](site.md#连续圆盘读数)给 $b$ 的同一上盖。$b\ge0$ 由该稿 (1) 后的二分。若 $a=0$ 令 $L\to\infty$，若 $0<a<e^{-2}$ 取
$$
       L=1+\frac{2}{3\pi}\log(1/a)
                  +\frac{4\beta-2}{3\pi}\log(1+|\log a|) ,
$$
代入即得 (1)。其余区间直接用 $b\le1$。
