# 余弦支撑的 Bernstein 不等式和对数条带

下述分析只用[单条磁质量 (1)–(2)](scalar.md)及额外假设。记 $\mathcal K$ 为全部实际切线，$K_X(1)=1$，$\sigma_t X$ 按距离 $e^t$ 换元。假设每个 $X\in\mathcal K$ 和偶 Schwartz 函数 $f$ 都满足
$$
     \boxed{\quad
        \operatorname{supp}\widehat f\subset[-R,R]
       \quad\Longrightarrow\quad
        \int_0^\infty |f'(M)|^2d\rho_X(M)
                     \le R^2\int_0^\infty |f(M)|^2d\rho_X(M).
        \quad}                                                       \tag{1}
$$
例如若[单条公式 (1)](single.md)的线段内段消失，$\mathfrak d_X=0$，故由长度支撑得 (1)。一般的 $\rho_X$ 未知是否满足此假设。下面先从 (1) 得到二点指数的单向变化。

## 结论

写
$$
     v_X(x)=e^{-2x}K_X(e^{-x}),\qquad l_X=\log v_X,\qquad
     L(\xi)=\xi\tanh(\pi\xi/2),\qquad
     S_X=-L(-i\partial_x)l_X .
$$
$S_X$ 是光滑有界函数，所有固定阶导数有共同上盖。对任意固定的实光滑紧支非负偶核 $k$，$\int k=1$，有
$$
          \sup_{X\in\mathcal K}
                    \int_\mathbb R |(k*S_X)(x)|^2 dx\le C_k .            \tag{2}
$$
若沿一条轨道指向短距离和长距离的两个端点的二点各有纯幂，磁维数分别是 $d_{\rm short},d_{\rm long}$，则
$$
           d_{\rm short}\ge d_{\rm long}.
                                                                    \tag{3}
$$
相等时这条轨道的二点已是同一纯幂。这里“端点”只要求在两端分别有 $l_X'(x)\to2d_{\rm short}-2$ 当 $x\to+\infty$ 和 $l_X'(x)\to2d_{\rm long}-2$ 当 $x\to-\infty$。没有给全格距指定任何标度单位。

## 用全部格距平滑磁质量

对 $t>0$，由 [Laplace 规范 (1)](scalar.md) 和单位换元，
$$
       \rho_{\sigma_{\log t}X}=\frac{1}{t K_X(t)}(M\mapsto tM)_*\rho_X .
$$
因此 (1) 对 $(M\mapsto tM)_*\rho_X$ 成立。取正权 $t^{-1}e^{-1/t}\,dt$ 作混合。它在大端有无穷质量，但所得频率测度局部有限，对 (1) 的两个非负积分均可用 Tonelli，且由下式有限。此时密度为
$$
        M^{-1}\int_0^\infty e^{-u/M}\,d\rho_X(u)
                        =\frac{1}{2\pi}v_X(\log M).
$$
将 $W(M)=v_X(\log|M|)$ 偶延到整线，(1) 对 $W(M)dM$ 仍成立。这里没有对单条 $\rho_X$ 作绝对连续假设。由 (1) 所引磁质量公式、严格滑动幂及正测度，$W$ 在零点附近至多 $C |M|^{2\alpha-2}$，在无穷远至多 $C |M|^{2\beta-2}$。所有正阶 $l_X^{(j)}$ 有共同上盖。这是因为 $(r\partial_r)^j(r K_X(r))$ 的绝对值至多 $C_j r K_X(r/2)$，而 $K_X(r/2)/K_X(r)$ 有上盖。相同表示还给各阶导数随 $X$ 的局部连续性，由正质量测度的 Laplace 唯一性和两端一致可积性即可。

## 移到频带的一端

取复 Schwartz 函数 $G$，用负相位约定 $G(M)=\int_0^\infty g(s)e^{-isM}ds$。要求 $g$ 为 Schwartz，且 $G(0)=0$。则
$$
               -\Im\int_\mathbb R\overline G G' W\,dM\ge0 .        \tag{4}
$$
先取 $g$ 支在 $[0,A]$ 内。在 (1) 取
$$
               f_R(M)=e^{iRM}G(M)+e^{-iRM}G(-M),
                  \qquad R>A .
$$
这是偶函数，频率支撑属于 $[-R,R]$。将右减左除以 $4R$，两份平方项之和趋于 (4) 左端。交叉项除去只需 Riemann–Lebesgue 的各项外，只剩 $R$ 倍的 $2R$ 频率积分，其振幅是 $W(M)\overline{G(M)}G(-M)$。因 $G(0)=0$ 且 $|M W'|\le C W$，振幅一阶弱导数可积。分部一次再用 Riemann–Lebesgue 得零。一般 $g$ 可在半轴截断，再减一枚固定积分一的内点测试乘上截断后的小积分，使 $G(0)=0$，其余误差按 Schwartz 收敛消去。

## 实对数模的指定

对任意实紧支光滑 $\phi$ 和任意 $R>0$，取
$$
   f(x)=\exp\big(\phi(x)-x^2/R^2\big),\qquad
   u(x)=\tfrac12(\log f(x)-l_X(x)).
$$
在 $|\theta|<\pi/2$ 的条带取两侧同为 $u(x)$ 的实调和延拓 $U(x,\theta)$。它关于 $\theta$ 为偶，顶边的外法向导数为 $L(-i\partial_x)u$。具体在 $x$ 的 Fourier 表示中用
$\cosh(\theta\xi)/\cosh(\pi\xi/2)$，顶边微分即是 $L$。多项式增长边值可按温和分布计算，或者用如下上盖。条带两边的 Poisson 核相加是概率核，在中线以外两侧均有共同指数尾。该上盖可直接把 Fourier 逆变换的轮廓移到 $|\Im\xi|=1/2$，先对乘子求两次导数，再在 $|x|\ge1$ 上除以 $x^2$；在实轴上核的非负性也可从下述显式密度读出，
$$
         \frac{\cos\theta}{2\pi}
              \left(\frac1{\cosh x-\sin\theta}
                         +\frac1{\cosh x+\sin\theta}\right).
$$
分量分别调和，趋近顶边时第一项收敛到单位原子，另一项趋零，底边反之。核的各阶矩一致有界。因此 $U=-x^2/(2R^2)+O_{R,\phi}(1+|x|)$，各阶 $x$ 导数有多项式上盖。用 $\partial_\theta U(x,0)=0$ 及调和方程得全部混合导数的同类界，连续到边界。

令 $U+iV$ 为全纯函数，取共轭调和函数在中线上为零。在下半平面 $\Im z<0$ 取
$$
       G(z)=\exp\big((U+iV)(\log(iz))\big).
$$
在实轴补零点 $G(0)=0$，两端的高斯对数衰减及各阶导数界给 Schwartz 边值。$G$ 的 Fourier 表示只有上述负相位。对相反符号的频率，向下半平面用半圆变形，外大圆有任意幂衰减，内小圆亦可去掉。由顶边的 Cauchy–Riemann 关系 $V_x=-U_\theta$，在 $M>0$ 有
$$
          -\Im(\bar G G')(M)=\frac{e^{2u(\log M)}}{M}
                                      (Lu)(\log M).
$$
负轴也给相同的绝对坐标积分。故 (4) 变为
$$
          0\le\int_\mathbb R f(x)\big(S_X(x)+L\log f(x)\big)\,dx .
                                                                    \tag{5}
$$
常数一侧不留权。此处与下文 $L$ 同时表示 Fourier 乘子。

## 二次耗散

写 $L(\xi)=\xi^2 \widehat J(\xi)$，$\widehat J(\xi)=\tanh(\pi\xi/2)/\xi$。这里采用 $\widehat J(0)=\int J$ 的 Fourier 规范。$J$ 实偶可积，$\int J=\pi/2$。例如 $\widehat J$ 与一阶导数在 $L^2$，故 $J,xJ\in L^2$，Cauchy 给可积性。于是
$$
       S_X=(J*l_X')',\quad S_X^{(j)}=J*l_X^{(j+2)},\quad
              L(-x^2/R^2)=\pi/R^2 .
$$
这也证明了开头所述正则性。以下把 $X$ 下标略去，$a_R=e^{-x^2/R^2}$。由有界原函数及 $\int|a'_R|=2$，
$$
       I_R=\int a_R(S+\pi/R^2)\le C,\qquad R\ge1 .
$$
对每个固定 $\phi$，(5) 减去 $I_R$ 后可令 $R\to\infty$，因为 $L\phi$ 迅降。得
$$
      0\le C+\int(e^\phi-1)S+\int(e^\phi-1)L\phi .                 \tag{6}
$$
这里 $\int L\phi=0$。取固定非负实光滑紧支偶核 $k$，$\int k=1$，置 $T=k*S$。对任意 $N$ 令 $v_N=\mathbf1_{[-N,N]}T$，$\phi=-\epsilon k*v_N$。则
$$
 \begin{aligned}
     \int\phi S&=-\epsilon\|v_N\|_2^2,\qquad
     \|\phi\|_\infty\le C\epsilon,\\
     \|\phi\|_2+\|L\phi\|_2&\le C_k\epsilon\|v_N\|_2 .
 \end{aligned}
$$
代回 (6) 并取 $\epsilon$ 足够小，得 $\|k*S\|_2^2\le C_k$。这就是 (2)。不要求常数在 $k$ 收窄时一致。

## 从二次界到端点

对固定 $k$，卷积 $k*S$ 有界、Lipschitz 且平方可积，故在两端趋零。取一列逐渐收窄的 $k$，因 $S$ 自身一致 Lipschitz，得 $\lim_{|x|\to\infty}S(x)=0$。换元关系为
$$
    l_{\sigma_t X}(x)=l_X(x-t)-l_X(-t),\qquad
    S_{\sigma_t X}(x)= S_X(x-t).
$$
$S$ 随切线在紧段上一致连续，由 $J$ 可积和各阶导数的一致上盖即可。故在任意一端的每个聚点 $Y$ 上 $S_Y$ 恒零。此时 $l_Y$ 至多线性增长，作为温和分布的 Fourier 变换支于原点，因为 $L(\xi)>0$ 于 $\xi\ne0$。所以 $l_Y$ 仿射，即 $K_Y(r)=r^{-2d_Y}$。

若两端有 (3) 所列极限，则 $J*l_X'$ 在正负两端分别趋于 $\pi(d_{\rm short}-1)$ 与 $\pi(d_{\rm long}-1)$。对 $I_R$ 用原函数分部，再换元 $x=Ru$，得
$$
             \lim_{R\to\infty} I_R=\pi(d_{\rm short}-d_{\rm long}).
                                                                    \tag{7}
$$
由 (5) 取 $\phi=0$ 得 (3)。若相等，(6) 中的常数可以取零。以任意实紧支光滑函数的正、负小倍数代入，令倍数趋零，一阶项使 $\int\phi S=0$ 对所有 $\phi$ 成立，故同样得到 $K_X$ 是纯幂。

**范围**　(2) 只在所有换元均有 (1) 时得到。仅在一枚给定切线上知道二点近似幂，尚不能据此得 (1)。下游见[全律选择](selection.md)。
