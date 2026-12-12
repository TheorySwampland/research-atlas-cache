# 每个远半环上的迹列能量恰读出整锥模期望

Lacia，ising-c4-07。取[输运稿](transport.md)的归一化、上半平面乘子 $m(z)=u(1/2-iz)$ 与 $h(z)=z^{iL}Ev$。采用其高频核及[整锥期望 (11)](../orbit/deficit.md#整锥模期望给出虚部的极限)的候选前提，另用[零长度排除 (1)](../commutator/exclude.md)在翻号偶扇区的版本。$K_*$ 仍按 $\|\psi\|^2=2^{-6}$ 的模期望单位。允许总质量无穷。圆周率在本页记为 $\pi$。

## 结论

任取 $a>1$ 和 $c>0$。令
$$
 \begin{gathered}
   U_N(a)=\{z:N<|z|<aN,\ \operatorname{Im}z>0\},\qquad
     \omega_N(\theta)=\min(1,N\theta/c,N(\pi-\theta)/c),\\
   \mathcal E_N(a,c)=\int_{U_N(a)}
          \omega_N(\arg z)\,\|m'(z)\|^2\,d^2z .
 \end{gathered}
$$
则
$$
 \boxed{\qquad
            \lim_{N\to\infty}\mathcal E_N(a,c)
                            =64 K_*\,\log a\quad\text{于 }[0,\infty].
       \qquad}                                                       \tag{1}
$$
在实轴附近按距实轴一次加权，距实轴超过固定宽度后权为一。若沿任一发散序列在一份固定倍率半环上有一致能量上盖，即可推出 $Ev=v$ 以及 $K_*<\infty$。以 $O(1)$ 代价取得此上盖仍待证。

两种发散可分开。令 $\rho(d\lambda)=\langle Ev,\mathbf1_{d\lambda}(L)Ev\rangle$，$k_{\rm s}=\int\lambda\,d\rho(\lambda)$，按有限负尾的扩展积分读。则
$$
 \boxed{\begin{aligned}
   \lim_{\delta\downarrow0}\lim_{N\to\infty}
      \int_{U_N(a),\ \delta<\arg z<\pi-\delta}\|m'(z)\|^2\,d^2z
                           &= k_{\rm s}\log a,\\
      \|(1-E)v\|^2
         &=\lim_{\delta\downarrow0}
            \frac1{\log a}\lim_{N\to\infty}
                   \int_N^{aN}\big(1-\|m(xe^{i\delta})\|^2\big)
                                                           \frac{dx}{x}.
 \end{aligned}}                                                       \tag{2}
$$
若 $Ev\ne v$，无论 $k_{\rm s}$ 如何，在任意固定开角邻近实轴的两侧内，(1) 的能量都趋正无穷。若 $Ev=v$ 而 $k_{\rm s}=\infty$，则内角穷尽本身已见无穷。若 $K_*<\infty$，则 (1) 的能量没有逃到实轴的部分，即先取 $N\to\infty$ 的上极限、再送两侧角宽到零，所得为零。

## 开半平面内

由[长度核 (1)–(2)](../metric/front.md#记号及结论)及[无穷测度下的读法](transport.md#中心与标准部分)，
$$
  \begin{aligned}
  \|m(N e^{t+i\theta})\|^2 &\longrightarrow
          q(\theta)=\int e^{-2\theta\lambda}\,d\rho(\lambda),\\
  \|\partial_t m(N e^{t+i\theta})\|^2&\longrightarrow
          \int\lambda^2 e^{-2\theta\lambda}\,d\rho(\lambda).
  \end{aligned}                                                       \tag{3}
$$
在 $t\in\mathbb R$、$0<\theta<\pi$ 的紧片上一致，第二式对两变量核分别求导。详细平衡 $\rho(-d\lambda)=e^{-2\pi\lambda}\rho(d\lambda)$ 给 $q(0)=q(\pi)=\|Ev\|^2$，且 $q(\pi-\theta)=q(\theta)$。由于角能量在对数坐标配 $dt\,d\theta$，将第二式在整个开角积分得到
$$
       \int\frac{\lambda}{2}(1-e^{-2\pi\lambda})d\rho(\lambda)
                       = k_{\rm s}.
$$
可先在对称谱窗计算再用非负积分。证 (2)。

由[标准部分模群与几何群](../orbit/entropy.md#整锥内的标准部分)及同一对数预解积分，$K_*<\infty$ 等价于 $Ev=v$ 且 $k_{\rm s}<\infty$，此时 $k_{\rm s}=64K_*$。说明反向。虚时点波在内部为实质量标签 $v$ 乘一份光滑外波，单插入几何伸缩生成元有一阶绝对矩且期望零，$L$ 的谱律为 $\rho$ 乘点波平方范数。若两矩有限，联合谱给 $D_+=D_{\rm g}+L$ 的型值，预解积分收敛。因而
$$
        \lim_{\theta\downarrow0}
                  \frac{1-q(\theta)}{\theta}=128K_*                 \tag{4}
$$
含无穷，非标准比例非零时分子本身趋于正数。

## 距实轴不同高度的损失

写 $D_y(x)=1-\|m(x+iy)\|^2$。若 $0<y<Y$，半平面 Schwarz 引理给
$$
         \frac{D_Y(x)}Y\ \le\ \frac{D_y(x)}y
                      \ \le\ \frac{Y^2}{y^2}\frac{D_Y(x)}Y .        \tag{5}
$$
具体地，先在 $x+it$ 处朝 $m(x+it)$ 的单位方向作标量投影，得 $\big|\partial_t D_t(x)\big|\le D_t(x)/t$。零向量处导数为零。常单位向量的情形直接成立，其余按对数积分。

在 $N\le x\le aN$ 上任取可测的 $y_N(x)\in[c_1,c_2]$，$0<c_1<c_2<\infty$，则
$$
 \boxed{\qquad
        \int_N^{aN}\frac{D_{y_N(x)}(x)}{y_N(x)}\,dx
                   \longrightarrow 128K_*\log a .
       \qquad}                                                       \tag{6}
$$
先取 $y_N\ge 1$。下界用 (5) 中 $Y=x\tan\delta$，固定小 $\delta>0$，由 (3) 得下极限至少 $(1-q(\delta))\log a/\tan\delta$，再用 (4)。若 $K_*=\infty$，这也已对一般 $y_N$ 证明。若 $K_*<\infty$，上盖用 $D_1(x)$，由[损失稿 (1) 及 (11) 后的固定比公式](../orbit/deficit.md#整锥模期望给出虚部的极限)，$\int_N^{aN}D_1(x)dx\to128K_*\log a$。这里 $m(x+i)=u(3/2-ix)$，取模平方就是该稿的 $1-D(x)$。

下证有限分支上可向下取任意高度。核
$$
        K(z,w)=\frac{1-\langle m(z),m(w)\rangle}
                          {-i(w-\bar z)}
              =\langle k(z),k(w)\rangle                             \tag{7}
$$
为正定核，可取 $k$ 全纯。说明正性。将 $m$ 在一组正交基上的各坐标组成全纯行乘子，从向量值上半平面 Hardy 二次空间到标量值空间为收缩。在再生核的有限线性组合上用其伴随收缩，得到 (7) 的正性，必要时取矩阵共轭。再生核公式也可在 $L^2(0,\infty;dr)$ 中用 $\int_0^\infty e^{i(w-\bar z)r}dr$ 直接核对。以核向量作生成元的 Hilbert 完备化给 $k$，由稠密测试弱全纯和局部范数上盖得强全纯。

对 $z=x+iy,w=x+iY$，展开有
$$
 \begin{split}
  \|k(z)-k(w)\|^2+\frac{\|m(z)-m(w)\|^2}{Y+y}
      =\frac{Y-y}{2(Y+y)}
                    \left(\frac{D_y(x)}y-\frac{D_Y(x)}Y\right).
 \end{split}                                                        \tag{8}
$$
故在任意两个固定高度 $Y>y\ge1$，两核向量之差在 $L^2([N,aN],dx)$ 的范数趋零。对 $\operatorname{Re}s>0$ 考察 Hilbert 值全纯函数
$$
             x\longmapsto k(x+is)-k(x+i).
$$
这里全纯变量为 $s$，每个 $N$ 的目标空间取上述区间的二次空间。由 (5)、$D_1$ 的积分上盖及区间端点只作有界平移，此族的范数在紧子集上一致有界。它在 $s>1$ 的范数趋零，故在全部开右半平面的每个固定点均如此。否则沿子列用在坏点达范数的单位线性泛函标量化，标量全纯紧性及恒等定理矛盾。由 (7) 的对角范数即得 (6) 在每一固定正高度成立。最后用 (5) 在 $c_1,c_2$ 间夹住可变高度。对任意固定正倍率下端亦可用相同论证。由正测度的区间收敛，在有限分支上还可乘任意连续的紧支比例测试。

## 对数半环的积分恒等式

在归一化下 $J_\ell\mathcal H$ 是等距。由[单原子排除 (1)](../commutator/exclude.md#命题)，其像无零长度分量，故 $m$ 在实轴的边界值几乎处处有范数一。记
$$
 G_N(t,\theta)=\|m(N e^{t+i\theta})\|^2,\qquad
     \epsilon=c/N .
$$
实结构给 $G_N(t,\pi-\theta)=G_N(t,\theta)$。取实紧支光滑 $\chi$，则
$$
 \begin{split}
  4\iint \chi(t)\omega_N(\theta)
                         \|\partial_t m(N e^{t+i\theta})\|^2\,dt\,d\theta
   &=2\int\chi(t)\frac{1-G_N(t,\epsilon)}{\epsilon}\,dt\\
   &\quad+\iint\chi''(t)\omega_N(\theta) G_N(t,\theta)\,dt\,d\theta .
 \end{split}                                                         \tag{9}
$$
这是 $\Delta G_N=4\|\partial_t m\|^2$ 的分部积分。对固定充分大 $N$，为避免在边界求导，可先以 $(\omega_N-\tau)_+$ 代 $\omega_N$，当 $0<\tau<1$ 时它紧支在开角内。其二阶导数给 $1/\epsilon$ 乘 $\tau\epsilon,\pi-\tau\epsilon$ 处的两正原子及 $\epsilon,\pi-\epsilon$ 处的两负原子。先对 $\chi\ge0$，令 $\tau\downarrow0$，左边单调收敛，右边用边界范数和有界收敛。任意 $\chi$ 分两份即可。

由 (3) 及 $\int\chi''=0$，(9) 最后一项趋零。首项用 $x=N e^t\cos\epsilon,\ y=x\tan\epsilon$ 变为
$$
       2\frac{\tan\epsilon}{\epsilon}
          \int \chi\!\left(\log\frac{x}{N\cos\epsilon}\right)
                                      \frac{D_y(x)}y\,dx .
$$
所测高度在固定正紧段，用 (6) 得其极限为 $256K_*\int\chi(t)dt$。在无穷分支只需非负且非零的 $\chi$，取其严格为正的一个闭子段作下界。乘回 $1/4$，并以光滑内外窗夹逼 $0<t<\log a$，即得 (1)。由非负性及 (2) 得其余断言。

## 用途与限制

(6) 的下界不需单原子排除，(1) 用了该项以确保真实边界的范数。若缺少它，(9) 还须把 $1$ 换成实际边界范数平方。上述推导没有将弱星极限在实轴对角线上取值。(1) 的能量是半环中 $m$ 的一阶导数能量，与[正实幂稿 (1)](drift.md)中只沿一条射线、带 $t^{-2}dt$ 权的角算子能量不同。
