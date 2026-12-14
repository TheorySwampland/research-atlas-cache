# 单张正壁的实高度单调性与联合复动量

## 1　结论

采用[复高度 (1)–(4)](eheight.md)、[伸缩量 (1)–(5)](edirection.md)、[混高二点 (1)](dfield.md)及各自候选前提。以下为纸面候选。取题定临界格任一实际磁切线 $X$。令 $H_t(x)$ 为单墙位移与高度 $t$ 处磁点的协方差，$h_X(t,k)$ 为它在水平面上的 Fourier 变换，$k$ 为波数的模。记 $V_X$ 为[伸缩量稿 (1)](edirection.md)的高频下包络。本页直接测其正实轴的值。
$$
     \mathscr L(X)=V_X(1),\qquad
     \mathscr L(X[t])=V_X(t)/t .
$$
有统一常数 $C$ 使
$$
 \boxed{\qquad
    1\le V_X(t)/t\le C,\qquad
       -1\le\frac{d\log V_X(t)}{d\log t}\le1 .
     \qquad}                                                       \tag{1}
$$
实轴上的对数在对数坐标中是 Lipschitz 函数，导数按几乎处处或分布理解。特别 $V_X(t)/t$ 随 $t$ 非增，$t V_X(t)$ 随 $t$ 非减。**不要求**[平方形状误差](epositive.md)消失，对非回归的实际轨道也适用。[后篇](fwfront.md)将 $V_X(t)$ 识别为实高度上水平响应的真实首奇点距离的连续下包络。

单用右半平面上的正超调和性不能直接得到这个结论，Green 核在其极点附近可以有峰。下面同时放开动量和高度；对一族不同斜率的复直线取限制，再使斜率趋于正、负无穷。两端所给的实迹不等式正好变成 (1) 的两侧。

## 2　高度与动量的联合延拓

以
$$
           \xi=\log z,\qquad \zeta=\log q
$$
为两个复变量，实轴对应高度 $z>0$ 和波数 $q>0$。有
$$
  h_X(e^\xi,e^\zeta)\quad\text{在}\quad
         |\Im\xi|+|\Im\zeta|<\pi/2
                 \quad\text{联合全纯}.                            \tag{2}
$$
离边界固定正距时，模至多 $C\exp[C(|\Re\xi|+|\Re\zeta|)]$。常数一致于 $X$。

先固定正实高度 $t$。$P_t(w)=H_t((w,0))$ 在[复高度第 3 节](eheight.md)的双割平面 $\mathcal O_t$ 偶且全纯。对 $q$ 在右半平面，用
$$
           2\pi q^{-2}\int_0^\infty u J_0(u)P_t(u/q)\,du            \tag{3}
$$
延拓水平波数。这里 $J_0$ 为零阶 Bessel 函数，实轴绝对值不超过一，实 $q$ 时由二维径向积分所得。在 $|w|\le t/2$，用同稿的割线内区间上盖及换单位，有 $|P_t(w)|\le Ct^{-3} g_X(t)$。在 $|\arg w|\le\pi/2-\epsilon,\ |w|>t/2$，用谱上盖 $C_\epsilon |w|^{-3}g_X(|w|)$。故 (3) 局部绝对一致收敛，且模至多 $C_\epsilon g_X(t)/t$ 于 $|\arg q|\le\pi/2-\epsilon$。

再固定实 $q>0$。在 $|\arg z|\le\pi/2-\epsilon$，令 $v=\Re z$。按[复高度第 2 节](eheight.md)撤截幅的估计，取水平概率窗半径 $d=c\min(v,1/q)$，可使 $|\widehat\varphi(d q)|\ge1/2$。由该稿 (3) 及紧接的求和得
$$
           |h_X(z,q)|\le C_\epsilon v^{-1} g_X(d).
$$
两条轴向延拓都满足所需的对数坐标指数增长，因磁滑动幂在正实轴统一成立。

给出联合步骤。把两个实变量的函数先乘 $e^{-\xi^2-\zeta^2}$，取通常二维 Fourier 变换。沿任一变量单独移线 $\pm(\pi/2-\epsilon)$，其余变量保持实数，两份上盖给频域估计
$$
                 C_\epsilon
                    e^{-(\pi/2-\epsilon)\max(|p_1|,|p_2|)} .
$$
反演即得 (2)。为保持原增长阶，每次可将高斯因子中心放在所求实部 $(x_1,x_2)$，上式只多付 $\exp[C_\epsilon(|x_1|+|x_2|)]$。各中心所得延拓在实面相同，由唯一性拼合。由此也得到 $X$ 变化时在紧子域上的连续性，先用实轴极限再用共同局部上盖。

## 3　斜率任意大的复直线

记 $v(x)=V_X(e^x)$，$x\in\mathbb R$。对任意实 $a$ 和
$$
                  b=\frac{\pi}{2(1+|a|)}
$$
有一个非负超调和函数 $W_a$ 定义在整条开带 $|\Im w|<b$，其在实轴的**逐点**值为
$$
                 W_a(x)=e^{a x}v(x).                               \tag{4}
$$
事实上沿复直线 $(\xi,\zeta)=(w,\log k+a w)$，令
$$
    W_a(w)=-\lim_{n\to\infty}
        \left(\sup_{k\ge n} k^{-1}\log|h_X(e^w,k e^{a w})|
        \right)^*(w).
$$
星号仍为上半连续正则化。由 (2)，各对数除以 $k$ 后在带内紧集上一致有上盖 $o(1)$，所以所得为非负超调和函数或恒正无穷。

解释实迹识别。一侧可先只在实点取上确界，但实邻域与复邻域一般不同。固定 $x$，记 $Q=-V_X(e^x)\le0$。对任意有限 $D>Q$，由定义在某个小复邻域 $U\ni x$ 上有
$$
            p^{-1}\log|h_X(e^w,p)|\le D
                    \qquad(w\in U,\ p\ge p_0\text{ 为实数}).
$$
高度稿中的 $F$ 与 $h_X$ 在此下包络等价，标定仅损 $O(\log p)/p$。现在把 $p$ 改成 $p e^{i\theta}$，仍除以 $p$。作为 $\log(q/p)$ 的函数，在以零为心的固定小圆盘内次调和且有共同上盖 $o(1)$。直径上上盖为 $e^{\Re\log(q/p)}D$。先取小半径，再令 $\theta\to0$，上下半盘的调和测度都集中到直径；因而在 $w\to x,\ p\to\infty,\ \theta\to0$ 时上极限至多 $D$。取 $p=k e^{a\Re w},\ \theta=a\Im w$ 即得 $W_a(x)\ge e^{ax}v(x)$。

反向完全同法。以 $k^{-1}\log|h_X(e^w,k e^{a w})|$ 在实 $k$、复 $w\in U$ 的任一最终上盖代替 $D$，用同一固定小圆盘延拓 $k$，这次取 $|k|=p e^{-a\Re w}$、$\arg k=-a\Im w$，即得反向。圆盘半径和 $U$ 可依赖 $a$，只需 (2) 内部一点。故 (4) 成立，含无穷值的可能性。由[伸缩量稿第 2 节](edirection.md)有一正实点 $V_X$ 有限，故每个 $W_a$ 都非常无穷。实迹局部可积，因正超调和函数在紧实段上的局部 Riesz 表示只含调和项及有限测度对数势，$\log|x-w|$ 的负部在该实段上的积分对 $w$ 一致有界。

## 4　条带实迹不等式

设 $W$ 是 $|\Im w|<b$ 上任一非负超调和函数，$g(x)=W(x)$。定义
$$
 \begin{split}
   D_b\psi(x)&=\frac{\psi(x)}b+
       \frac{\pi}{2 b^2}\operatorname{pv}\!
       \int_{\mathbb R}\frac{\psi(x)-\psi(x+r)}
                              {\cosh(\pi r/b)-1}\,dr .
 \end{split}                                                       \tag{5}
$$
若 $\psi\ge0$ 为光滑紧支函数，$\chi$ 光滑紧支、$0\le\chi\le1$，在 $\operatorname{supp}\psi$ 邻域等于一，则
$$
                  \int \chi(x)g(x)D_b\psi(x)\,dx\ge0.             \tag{6}
$$
这里可以只用实轴上的一段数据，常数不随其余部分的行为变动。

证明。对 $0<y<b$，令
$$
              P_b(y,r)=\frac1{2b}
                 \frac{\sin(\pi y/b)}{\cosh(\pi r/b)-\cos(\pi y/b)} .
$$
这是上半带取下边数据、上边零的 Poisson 核，总积分 $1-y/b$，可由指数映到上半平面验证。上下分别有
$$
            W(x\pm i y)\ge [P_b(y,\cdot)*(\chi g)](x).
$$
可先从下方取连续紧支边值逼近 $\chi g$，用其下半连续性和最小原理，左右无穷处由 Poisson 尾去掉。将 $W(x)$ 的圆周次平均下界乘 $\psi$ 积分，圆半径 $r_0$ 取足够小，右侧换成上述调和下盖。将卷积转到测试上，使用
$$
         P_b(y,\cdot)*\psi=\psi-y D_b\psi+o(y)
$$
于紧集一致，平移测试也有同样误差。此式用核总积分给第一项，再将左右增量平均后支配收敛得 (5)。圆平均中水平一次平移项为零，竖直项平均为 $-(2r_0/\pi)D_b\psi$。常数项正好抵掉左侧，除 $r_0$ 送零即证 (6)。

## 5　把非局部不等式推成两个一阶不等式

在 (6) 中使用 $W_a$、$g=e^{ax}v(x)$、$\psi=e^{-ax}\varphi(x)$，$\varphi\ge0$ 任意光滑紧支，$\chi$ 固定。对 $b=\pi/[2(1+|a|)]$ 有
$$
 \begin{split}
 e^{a x}D_b(e^{-a\cdot}\varphi)(x)
     &=m_b(a)\varphi(x)-m_b'(a)\varphi'(x)
                            +O(b\|\varphi''\|_\infty),\\
 m_b(a)&=a\cot(a b),\qquad
 m_b'(a)=\cot(a b)-a b\,\csc^2(a b).
 \end{split}                                                       \tag{7}
$$
撇号取 $b$ 固定时的导数。确实对 $|a|<\pi/b$，$D_b e^{-ax}=m_b(a)e^{-ax}$，可将 $e^{-ax}$ 用 Poisson 核延拓为
$e^{-ax}\sin(a(b-y))/\sin(ab)$，$a=0$ 取极限。由卷积形状和调和方程也直接得到此式。对 $a$ 求导给线性项。余项由 (5) 的二阶 Taylor 余项控制，令 $r=b u$ 后只需
$$
       \int_{\mathbb R}
          \frac{u^2 e^{\pi|u|/2}}{\cosh(\pi u)-1}\,du<\infty .
$$

取 $a\to+\infty$ 和 $a\to-\infty$。因 $|a| b=\pi/2-b$，有
$$
            m_b(a)\to\pi/2,\qquad
            m_b'(a)\to-(\pi/2)\operatorname{sgn}(a).
$$
在固定紧集上可传入 (6)。得到
$$
                \int v\,(\varphi+\varphi')\ge0,\qquad
                \int v\,(\varphi-\varphi')\ge0 .                  \tag{8}
$$
故 $v\pm v'$ 为正测度，两者和为 $2v\,dx$，从而 $v$ 有局部绝对连续版本 $\widetilde v$，$|\widetilde v'|\le\widetilde v$。实际值与版本逐点相等。下半连续性给 $v\le\widetilde v$，反向对 $W_0$ 用第 4 节的 Poisson 下盖及圆周次平均，在点附近 $\chi g$ 可换成连续的 $\chi\widetilde v$，令圆半径趋零即可。

已知 $v(x)\ge e^x$。还由[伸缩量第 2 节](edirection.md)存在 $t_*\in[11/20,13/20]$ 使 $v(\log t_*)\le C$，适用于每个 $X$，故 (8) 给 $V_X(1)\le C'$。再应用于 $X[t]$ 得 (1)。

此法给出一阶单侧控制，关键是两种延拓允许的角度恰为 $\pi/2$。若只有更窄的统一扇形，(7) 中 $m_b(a)$ 一般随 $|a|$ 发散，便不能得到这两条有限的微分不等式。
