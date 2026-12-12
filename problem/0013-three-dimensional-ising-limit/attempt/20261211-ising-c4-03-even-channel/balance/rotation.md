# 旋转参数与尾投影的 Mellin 公式

本端 ising-03，Lacia。条件稿，2026-12-12 UTC。采用[实轴导数](derivative.md)、[余弦损失](cosine.md)、[实轴加强](real.md)及本端[复参数主稿](../strip.md)（`d27eff0c`）的前提与规范。这里 $s$ 始终表示对数倍率，$z$ 是 Mellin 指数。全轨道版本允许总质量无穷。未用角算子与联络强对易。

## 结论

沿用 $c,\delta=\|c\|^{2},B,V,N_{p},U_{p},P_{\pm},X$，写 $K=(P_{+}+P_{-})/2$，$D=X-P_{+}$。Fourier 取 $\widehat A(\xi)=\int e^{-i\xi s} A(s)ds$。置
$$
    \widehat H(\xi)=\frac{\pi}{\cosh(\pi\xi)}
        \left(8B-\frac{16}3\delta
                    -\frac{12B-32\delta/3}{\xi^{2}+9/4}\right).
$$
则有
$$
 \boxed{\begin{gathered}
        \widehat P_{+}\le\widehat K\le\widehat H,\qquad
        \delta>0\ \Longrightarrow\
        \frac{B}{\delta}>
         \frac{16/3-128(1-\log2)/9}{8-16(1-\log2)}>0.313 .
 \end{gathered}}                                                    \tag{1}
$$
下文 (6) 给出 $\widehat H-\widehat P_{+}$ 的精确平方形式。复参数上，设 $|\theta|<\pi/2$，$\eta=\cos\theta$。有
$$
 \boxed{\begin{aligned}
      \int_{-\pi/2}^{\pi/2}
          \left(\eta^{3}D(2i\theta)+\eta^{5}
                       \|(1+M^{2})^{1/2}U_{e^{i\theta}}\|^{2}\right)d\theta
                       &\le C B,\\
      |X(2i\theta)|&\le C\left(\frac B\eta+
                            \sqrt{\frac{B D(2i\theta)}{\eta}}\right).
 \end{aligned}}                                                     \tag{2}
$$
因此在 $\theta\to\pm\pi/2$ 时，逐份数据有 $D(2i\theta)=o(\eta^{-4})$，$X(2i\theta)=o(\eta^{-5/2})$，且
$$
 \boxed{\begin{aligned}
   \|(1+M^{2})^{1/2}U_{e^{i\theta}}\|&=o(\eta^{-3}),\\
   \big|\|M U_{e^{i\theta}}\|^{2}-\|U_{e^{i\theta}}\|^{2}\big|
                                &=o(\eta^{-4}).
 \end{aligned}}                                                     \tag{3}
$$
相应大 $O$ 常数分别可取 $C\sqrt B$ 与 $CB$。第一式使用整份质量图，第二式给两份旋转范数在最高可能发散阶上的抵消。

## 从层积到一条谱线

取[实轴稿](derivative.md)的 $f=f_{1}=W_{1}$，分成有横反射奇偶性的 $f^{e},f^{o}$。在 $\Lambda=\lambda>0$ 上，取[径向稿 (3)](radial.md)的角重数表示，$f(R,\lambda)$ 是 $\mathcal N$ 值函数，支在 $0<\lambda\le R$。由输入 $p e^{-pl}$ 的换元，正实 $p$ 时
$$
        f_{p}(R,\lambda)=W_{p}(R,\lambda)/p=f(pR,p\lambda).
$$
这个式子先在有限中心和紧长度带由伸缩换元得到，随后在尾投影的真实二次空间中成立。由实轴稿 (4)，在分布意义下
$$
    (R\partial_{R}+\lambda\partial_{\lambda})f(R,\lambda)
            =-R f(R,\lambda)
               -\mathbf1_{\lambda\le R}\int_{R}^{\infty}f(L,\lambda)dL .
                                                                    \tag{4}
$$
不需要单独的 $R$ 导数。换到 $(R,t)$ 坐标，$t=\lambda/R$，左侧正好是固定 $t$ 时的 $R$ 对数导数。

对 $z=3/2+i\xi$，记
$$
 \mathcal F_{z}(t)=\int_{0}^{\infty}R^{z-1}f(R,tR)dR,\qquad
                   T(z)=\int_{0}^{1}t\,\mathcal F_{z}(t)dt.
$$
这条线上按 $L^{2}$ Fourier 变换读，因 $x=\log R$ 下，$\sqrt2 e^{3x/2} f(e^{x},te^{x})$ 的平方范数在 $dx\,dt$ 下正好是 $\|f\|_{\mathscr H}^{2}=D(0)$。其对 $x$ 的平移配对正是 $D(s)$。同时 $X-K$ 对应偶部。因此几乎处处 $\widehat D(\xi)=2\|\mathcal F_{z}\|^{2}_{L^{2}(dt;\mathcal N)}$，$\widehat X-\widehat K=2\|\mathcal F_{z}^{e}\|^{2}$。在 $\Re z>3/2$ 上，$\mathcal F_{z}$ 在 $L^{2}(dt;\mathcal N)$ 绝对积分且全纯，零端用上述 Fourier 权的 Cauchy，无穷端用实轴稿 (3) 给出的任意正次 $R$ 权。$\Re z\downarrow3/2$ 在 $L^{2}(d\xi\,dt)$ 中收敛至给定的边值。

按[余弦稿 (4)](cosine.md)写 $a(\lambda)=\Re\langle c,F(\lambda)\rangle$，$\mathcal A(z)=\int\lambda^{z-2}a(\lambda)d\lambda$。则有
$$
       \boxed{\quad
       \mathcal A(z)=\delta z\Gamma(z-1)+2(B-\delta)\Gamma(z)
                                  +(z-2)\langle c,T(z)\rangle .
                  \quad}                                            \tag{5}
$$
这里配对对第二槽复线性，$f$ 及 $c$ 采用复合反射下的实结构。若在别的坐标读，先取实轴上的实配对再延拓。

为证，取 $h(\lambda)=\int_{\lambda}^{\infty}f(R,\lambda)dR$，$\mathcal M$ 表核 $\lambda^{z-1}$ 的 Mellin 变换。在 $\Re z>3/2$，用权 $\lambda R^{z-3}$ 对 (4) 积分。左侧是 $-zT(z)$，右边末项按 $\lambda<R<L$ 换序，是 $-(T(z+1)-\mathcal M h(z))/(z-2)$。各项在该开半平面绝对收敛，对 $h$ 用 $\int_{0}^{1}t^{\Re z-1}\|\mathcal F_{z+1}(t)\|dt$ 的绝对积分版本即可。分部积分可在固定 $t$ 下对 $R$ 乘对数截断，导数误差由原积分的绝对尾消去。于是在 $z\ne2$ 及其连续值处，
$$
            \mathcal M h(z)=(z-1)T(z+1)-z(z-2)T(z).
$$
另取 $b(\lambda)=(a(\lambda)-\delta(1+\lambda)e^{-\lambda})/\lambda$。[实轴加强稿 (2)](real.md)证明中的 $h$ 表达式给
$$
       (\lambda\partial_{\lambda}+\lambda)b=\langle c,h\rangle,\qquad
       \mathcal M b(z+1)-z\mathcal M b(z)=\langle c,\mathcal M h(z)\rangle .
$$
这里 $b$ 具备全部正阶长端矩。可由[复参数主稿 (8)](../strip.md)在 $p=1$ 取指数衰减右端和半轴 Green 核直接得到。零端由[余弦稿 (6)–(8)](cosine.md)的分解有 $b\in L^{2}(0,1)$。故对 $\Re z>3/2$ 同样可作截断分部积分。

由两条递推，
$$
     z\longmapsto
        \frac{\mathcal M b(z)-(z-2)\langle c,T(z)\rangle}{\Gamma(z)}
$$
在该半平面有周期一，因而延为周期一的整函数。在 $2\le\Re z\le3$ 上分子至多线性增长，Stirling 公式给整式上盖 $C(1+|\Im z|)^{k}e^{\pi|\Im z|/2}$。将每个非零 Fourier 系数的积分沿适当方向竖移到无穷便知它为零。故函数恒定，在 $z=2$ 的值为 $\int\lambda b(\lambda)d\lambda=2(B-\delta)$，用[径向稿 (1)](radial.md)。代回 $\mathcal M b$，再取边值得 (5)。

## 逐频率的平方

设 $\gamma=|\Gamma(z-1)|$，$g_{z}(t)=t c\Gamma(z-1)\overline{(z-2)/z}$。由[余弦稿 (4)](cosine.md)与 (5)，
$$
  \widehat X
    =\gamma^{2}\left(2\delta+8(B-\delta)\Re\frac{z-1}{z}\right)
                          +4\Re\langle g_{z},\mathcal F_{z}\rangle .
$$
因为 $\gamma^{2}=\pi/\cosh(\pi\xi)$ 及 $\int_{0}^{1}t^{2}dt=1/3$，完成平方得到
$$
       \boxed{\quad
           \widehat H-\widehat P_{+}=2\|\mathcal F_{z}-g_{z}\|^{2},
            \qquad
           \widehat H-\widehat K=2\|\mathcal F_{z}^{e}-g_{z}\|^{2}.
           \quad}                                                  \tag{6}
$$
等式在几乎处处频率成立。不等式因原核连续可积延到每个频率。用 $P_{+}(0)=0$ 对首式积分，$\int\operatorname{sech}(\pi\xi)d\xi=1$，且
$$
   \int_{\mathbb R}\frac{\operatorname{sech}(\pi\xi)}{\xi^{2}+9/4}d\xi
       =\frac23\int_{0}^{\infty}e^{-3s/2}\operatorname{sech}(s/2)ds
       =\frac43(1-\log2) .
$$
若首式右侧的积分为零，则 $\mathcal F_{z}=g_{z}$。这不可能，因为 $g_{z}$ 在此竖线上的表达式为 $tc\Gamma(z)/(z-3)$，其逆变换为
$$
          -tc\,R^{-3}\int_{0}^{R}l^{2}e^{-l}dl .
$$
在 $0<\Re z<3$ 可直接验算。长端有非零 $R^{-3}$ 尾，违反 $f$ 的任意正次 $R$ 权。由此得到 (1) 的严格界。

## 复参数的加权平方

在 [复参数主稿 (5)](../strip.md) 取 $q=1,\ p=1+ib$，$b$ 实。先取 $\Re p>1$ 后趋于边界，利用 $f$ 的 $R$ 矩消去积分尾，可得
$$
       f_{p}(R)=e^{-ibR}f(R)
                   -ib\int_{R}^{\infty}e^{-ibL}\mathbf1_{\Lambda\le R}f(L)dL .
$$
对每个固定 $k\ge0$，有
$$
        \int_{\mathbb R}\frac{\|R^{k}f_{1+ib}\|_{\mathscr H}^{2}}{1+b^{2}}db
                                                            \le C_{k} B .
                                                                    \tag{7}
$$
第一项直接由 $f$ 的矩上盖，取实轴稿 (3) 的 $q=1/2$，则任一固定阶的矩均至多 $C_{k}D(0)$。第二项用 $b^{2}/(1+b^{2})\le1$ 和 Plancherel，平方积分至多
$$
    2\pi\int_{0}^{\infty}\int_{0}^{L}2R^{2k+1}
                 \|\mathbf1_{\Lambda\le R}f(L)\|^{2}dR\,dL
          \le \frac{2\pi}{k+1}\int_{0}^{\infty} L^{2k+2}\|f(L)\|^{2}dL .
$$
相同矩界适用。由 (7) 的 $k=0,2$ 和 Cauchy，在 $db/(1+b^{2})$ 下 $\int R f_{p}(R)dR$ 也有平方积分上盖 $CB$。

置 $b=\tan\theta$，则 $p=\eta^{-1}e^{i\theta}$。按主稿的实倍数伸缩及全纯性，$\|f_{p}\|_{\mathscr H}^{2}=\eta^{3}D(2i\theta)$，而
$$
   \left\|\int R f_{p}(R)dR\right\|^{2}
            =\left\|\frac{U_{p}-v_{c,p}}{p^{3}}\right\|^{2}
            =\eta^{5}\|U_{e^{i\theta}}-v_{c,e^{i\theta}}\|^{2}.
$$
因此 (2) 首行的 $D$ 及底空间项成立，显式波 $v_{c,e^{i\theta}}$ 只付 $O(\delta/\eta)$ 的平方代价。

由实伸缩的谱表示，$D(2i\theta)=\int e^{-2\theta\xi}\widehat D(\xi)d\xi/(2\pi)$。实偶性可换指数符号。该表示也可由[复参数主稿末节](../strip.md)的非负矩展开直接取得。与已得的积分估计结合，按正积分换序即有
$$
       \int_{\mathbb R}\frac{e^{\pi|\xi|}}{(1+|\xi|)^{4}}\widehat D(\xi)d\xi
                                                                   \le C B .
$$
这里 $\int_{0}^{\pi/2}(\cos\theta)^{3} e^{2\theta|\xi|}d\theta$ 与上述频率权可比，取 $\pi/2-\theta$ 作换元即得。由 (5)–(6) 的实交叉上盖，
$$
   |\widehat X|\le C B\gamma^{2}+C\sqrt B\,\gamma\sqrt{\widehat D},\qquad
   |\widehat P_{\pm}|\le|\widehat X|+\widehat D .
$$
第二式对负号用 $P_{-}=X-D+2D_{o}$，$\widehat D_{o}$ 为奇部贡献，介于零和 $\widehat D$ 之间。对第一式用指数权 $e^{-2\theta\xi}$ 和 Cauchy，以 $\int e^{-2\theta\xi}\gamma^{2}d\xi=\pi/\cos\theta$ 得到 (2) 次行。用频率权也给
$$
      \int_{\mathbb R}\frac{e^{\pi|\xi|}}{(1+|\xi|)^{4}}
                 \big(|\widehat X|+|\widehat P_{+}|+|\widehat P_{-}|\big)d\xi
                                                                \le C B.
$$
因此对任意固定 $j\ge0$，
$$
     \int_{-\pi/2}^{\pi/2}\eta^{3+j}|P_{\pm}^{(j)}(2i\theta)|d\theta
           \le C_{j}B,\qquad
     \sup_{x\in\mathbb R}|P_{\pm}^{(j)}(x+2i\theta)|
                                      =o(\eta^{-4-j}).
$$
末式来自频率权支配收敛，常数版上盖为 $C_{j}B\eta^{-4-j}$。同样得 $D(2i\theta)=o(\eta^{-4})$。

## 质量项

在[速度式 (2)](speed.md)中取 $s=2i\theta$。右端出现的 $P_{+},P_{+}',P_{+}''$ 分别乘 $O(1),O(\eta),O(\eta^{2})$ 的系数。因此
$$
    E(\theta)=\|M U_{e^{i\theta}}\|^{2}
                            +\cos(2\theta)\|U_{e^{i\theta}}\|^{2}
$$
满足 $\int\eta^{3}|E(\theta)|d\theta\le C B$ 及 $E(\theta)=o(\eta^{-4})$。此步对 $C_{+,j}$ 的延拓取第一槽参数的共轭，故左侧正是两份复波平方模的指定组合。先前已控制底空间的加权平方积分，故得 (2) 首行剩余项。两份 $C_{+,j}(2i\theta)$ 各自是非负偶谱测度的双侧 Laplace 积分，随 $|\theta|$ 不减，所以这两份都是 $o(\eta^{-6})$，用相邻半段的加权尾积分即可。最后用 $1+\cos(2\theta)=2\eta^{2}$，得 (3)。

**范围。** 本页控制旋转后的全输出波。式 (3) 的差是两个范数平方之差，未证明质量谱集中在一附近。由 (1) 仍不能排除非零 $B$。
