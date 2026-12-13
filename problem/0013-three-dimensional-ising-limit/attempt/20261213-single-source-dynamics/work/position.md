# 一次抽样的局部 Hölder 密度

## 陈述

固定题定三维临界最近邻 Ising 模型的任一实际磁切线。用[中心窗稿](center.md)的内部空间、候选前提及 $P,G_f=P(f),M,J=MS,D=(1+M^2)^{1/2}$ 的记号。不假设回归、伸缩协变或双迹消失。取
$$
         u_R=J_\ell[(1+M^2/R^2)^{-j}],\qquad R\ge1,\quad j\ge4 .
$$
允许 $v$ 为固定有限个这种向量的线性组合，包括 $w_j$。在共同谱上记 $F=P(1-e^{-x^2})$。对 $0<\alpha<1/6$ 有
$$
 \boxed{\begin{aligned}
   \mathbb E_v P(dx)&=p_v(x)\,dx\quad(x\ne0),
            &&p_v\in C^\alpha_{\rm loc}(\mathbb R^\times),\\
   \mathbb E_v F^2 P(dx)&=q_v(x)\,dx,
            &&q_v\in C^\alpha_{\rm loc}(\mathbb R).
 \end{aligned}}                                                     \tag{1}
$$
在固定紧集上一致于切线，常数对 $R$ 只花固定幂。两者用极化也适用于交叉矩阵元。第一行本身不讨论零点的质量。与结果库 `position-null-set-projection` 相比，这里有密度的定量正则性，但只在这组迹波的矩阵元上。第二行把[中心窗稿](center.md) (1) 的中心平坦极限变成整个邻域中的 Hölder 密度，中心余量从任意 $\nu<1/12$ 增至任意 $\nu<1/6$。

证明只用 02 [三分之一负权 (1)](../../20261211-ising-c4-02-entropy/pencil/refine.md)、[多项式递推](../../20261211-conformal-locality/marginal/algebra.md)、[逐切线版](../../20261211-conformal-locality/marginal/fiber.md) 和[质量型](../../20261211-ising-c4-02-entropy/review/internal.md)。还会得到正长度剪切波 $Z$ 的局域版本。具体结论见末节。

## 单侧转动和可变系数

中心窗稿的混合交换子为
$$
  \mathcal B(f,g)=P((xf'-f)g'-f'g)+P(f')G_g+P(g')G_f.
$$
在乘子函数槽内按导子延拓。对实的常数加 Schwartz 剖面 $f,g$，以及有限张这类窗读数的实光滑函数 $B$，有
$$
  \mathbb E_v B\mathcal B(f,g)
     =2\Re\langle JG_f v,B G_g v\rangle
                    -\mathbb E_v\mathcal B(f,B)G_g .                \tag{2}
$$
这里 $Jv=0$。用中心窗稿的换槽递推对 $G_f$ 和 $BG_g$ 作混合式即得。先对多项式，再在各乘子的紧谱上逼近至二阶。每次使用的光滑函数取固定参数，逼近的常数不用于最后估计。常数窗的双交换子为零。从紧支窗到 Schwartz 窗可用负权 (1) 的有限半范数及质量乘子上盖作图逼近。若 $1/3<r<1/2$，负权 (1) 直接给
$$
       |\langle JG_f v,B G_g v\rangle|
                     \le C_{v,f,r}\|D^r B G_g v\| .               \tag{3}
$$
对 $v=u_R$ 右端常数可取 $C R^5$。这里无需估计移位窄窗 $g$ 的任何转动导数在尺度趋零时的代价。

固定 $c\in\mathbb R$，$L\ge1$。令 $g(x)=h(L(x-c))$，$h$ 为光滑实紧窗，$H=G_g$。以下各窗的支撑半径固定，可取 $h$ 的任意一致有界光滑族。若 $B$ 自身及各乘子变量的一阶导数有共同界，且其构成剖面的空间一阶导数一致有界，则由质量型及普通谱插值，
$$
 \begin{aligned}
       \|BHv\|^2&\le \mathbb E_v B^2 P(|g|^2),\\
       \|D BHv\|^2&\le C_v+C L^2\mathbb E_v B^2 P(|h'(L(x-c))|^2),\\
       \|D^r BHv\|&\le \|D BHv\|^r\|BHv\|^{1-r} .
 \end{aligned}                                                       \tag{4}
$$
具体地，$\Gamma(BH,BH)\le2H^2\Gamma(B,B)+2B^2\Gamma(H,H)$，前项有界，后项用位置概率的梯度公式。零阶项由 $\|M^2 v\|\|v\|$ 控制。

## 取走系数

设 $A$ 为非负有界目标权。欲求 $\lambda(dx)=\mathbb E_v A P(dx)$ 的密度。选 $f$ 使 $a=cf'(c)-f(c)$ 满足
$$
           B(a+G_f)=A,\qquad B^2\le C A.                          \tag{5}
$$
还要求 $B$ 满足 (4) 的条件，$\mathcal B(f,B)$ 一致有界。下面将说明两种选择。假定 $\lambda([c-d,c+d])\le C d^\beta$，$0\le\beta\le1$，$d\le1$。由 (4) 得 $\|D^r BHv\|\le C L^{r-\beta/2}$。在 (2) 中把 $xf'(x)-f(x)$ 换成 $a$，在 $g$ 支撑中误差至多 $C/L$，故
$$
 \left|L\int h'(L(x-c))\,d\lambda(x)\right|
      \le C L^{r-\beta/2}
                   +C\mathbb E_v (|B|+|\mathcal B(f,B)|)
                                P(\mathbf1_{|x-c|\le C/L}).        \tag{6}
$$

* 非中心情形。在任意固定 $0<c_0\le |c|\le c_1$，取 $f$ 在 $c$ 的邻域为 $(x-c)/c$，以宽 $c_0/4$ 的光滑窗截断。可令 $\|f\|_\infty\le1/2$，$a=1$。取 $A=1$，$B=(1+G_f)^{-1}$。导数及双交换子均有共同上界，(6) 的第二项为 $O(L^{-\beta})$。
* 全轴带权情形。在 $|c|\le c_0$ 时取 $f(x)=1-e^{-x^2}$，$c_0$ 取足够小，使 $a\ge0$。令 $A=F^2$，$B=F^2/(a+F)$，当 $a=0$ 直接取 $B=F$。有 $0\le B\le F$、$|\partial_F B|\le1$，且 $|\mathcal B(f,f)|\le C F$，见中心窗稿 (4) 后。故 (6) 第二项由 Cauchy 控制为 $O(L^{-\beta/2})$。这一步只用一阶导数的一致界，二阶逼近可以依赖 $c$。

为在所有较大 $c$ 仍取 $A=F^2$，一种办法是沿用非中心情形的 $f$，改取 $B=F^2/(1+G_f)$。在 $c$ 的紧段上一切界仍一致，且 $|\mathcal B(f,B)|\le C F$。故 (6) 同样适用。

## 从零积分窗到连续密度

以上两种情形均给出
$$
      \left|L\int \psi(L(x-c))\,d\lambda(x)\right|
                                \le C L^{r-\beta/2}                \tag{7}
$$
对任意积分零光滑紧窗 $\psi$ 成立，只须把原函数取作 $h$。从 $\beta=0$ 开始。用非负光滑紧窗 $\phi$，积分一且在 $[-1,1]$ 上有正下盖。置
$$
               p_L(c)=L\int \phi(L(x-c))\,d\lambda(x).
$$
取 $\psi=2\phi(2\,\cdot)-\phi$，(7) 控制 $p_{2L}-p_L$。若 $\beta<2r$，二幂求和把先验指数提高到 $1-r+\beta/2$。若 $\beta=2r$ 则达到任意严格低于一的指数。若 $\beta>2r$，得到一次幂本身。因 $2(1-r)>1$，有限次即可到达一次幂。所有中心一致，常数对 $u_R$ 仍只有多项式增长。

再以 $\beta=1$ 用 (7)，$p_{2^n}$ 在紧集上一致趋向连续函数 $p$，误差 $O(2^{-n(1/2-r)})$。用紧支连续测试积分可知 $p$ 就是 $\lambda$ 在开域中的密度。取 $\psi=\phi'$ 又得
$$
                     |p_L'(c)|\le C L^{1-(1/2-r)} .
$$
在 $L\asymp |c-c'|^{-1}$ 处用中值定理与一致逼近，得 $p$ 的 $1/2-r$ 阶 Hölder 界。令 $r$ 在 $(1/3,1/2)$ 内选取即得 (1)。

## 正长度剪切波

令 $Z$ 为正长度上的剪切波，记 $d\tau$ 为其共同谱质量。若 $a$ 是一枚固定的实光滑函数，在 $[0,e]$ 为零，$e>0$，则
$$
   \boxed{\qquad \int a(F)^2 P(dx)\,d\tau
                       =p_{Z,a}(x)\,dx,\qquad
                  p_{Z,a}\in C^\alpha_{\rm loc}(\mathbb R)
                        \quad(0<\alpha<1/6). \qquad}              \tag{8}
$$
这里常数允许依赖 $e,a$。先把 $Z$ 换为 $-u_R/2$。在上面的证明取 $A=a(F)^2$，相应取 $B=a(F)^2/(cf'(c)-f(c)+G_f)$，非中心时用紧窗，中心时用 $f=1-e^{-x^2}$ 并在 $F\le e$ 取零。各情形有 $B^2\le C A$，$|\mathcal B(f,B)|\le C|a(F)|$，故同一证明给固定任意 $\gamma<1/6$ 的局部 Hölder 范数上盖 $C R^N$。

由于 $F\le Q=\Lambda^2$，02 [长度与权重 (3)](../../20261211-ising-c4-02-entropy/front/graph.md) 给 $a(F)(-u_R/2-Z)$ 的范数为 $O(e^{-c_e R})$。因此相应正测度依总变差指数收敛。取 $R$ 为正整数，相邻密度之差 $w_R$ 在稍大的紧区间有 $L^1$ 范数 $O(e^{-c_e R})$、$C^\gamma$ 范数 $O(R^N)$。在原紧区间的任一点上用长 $e^{-c_e R/2}$ 的局部平均可知 $\|w_R\|_\infty$ 指数下降。再用
$$
       [w_R]_{C^\alpha}\le C
            \|w_R\|_\infty^{1-\alpha/\gamma}
            [w_R]_{C^\gamma}^{\alpha/\gamma},\qquad 0<\alpha<\gamma,
$$
得到局部 Hölder 范数中绝对可和。即证 (8)。

## 限制

在 $c=0$ 处，任意固定光滑 $f$ 的系数都等于 $P(f)-f(0)$，会随位置概率集中到原点而消失。非中心的除法在此没有共同正下盖。带权式 (1)、(8) 依靠 $F$ 或 $a(F)$ 吸收这个小分母。它们未证明 $p_v$ 在零点附近有界，未与[单迹波发散](centroid.md)产生矛盾。

## 进一步得到平方根的分数阶导数

对上述三个正测度，分别在 (1)、(8) 所说的开域内，还可得
$$
    \boxed{\qquad \sqrt{d\lambda/dx}\in H^s_{\rm loc},
                      \qquad 0\le s<2/3 .\qquad}                  \tag{9}
$$
特别是在连续密度的任意零点 $x_*$ 处，其质量满足 $\lambda([x_*-d,x_*+d])=O_\epsilon(d^{4/3-\epsilon})$。由一维 Sobolev 嵌入，平方根具有任意小于 $1/6$ 的正 Hölder 阶，故可平方得此结论。以下证明 (9)。热核部分采用 02 [平方根密度](../../20261211-ising-c4-02-entropy/front/fisher.md) 的证明，并补入上确界项。这里需要让除数真正随抽样坐标变化。

### 可变除数的乘子

在非中心小区间 $I$ 上令 $f$ 为前述线性平台窗，选得 $k(x)=xf'(x)-f(x)=1$ 于 $I$。在中心小区间上取 $f=1-e^{-x^2}$，$k(x)\ge0$。置 $U=G_f$，令 $Z_0$ 代表有限组乘子 $(F,U)$，重合时只取一项。对支在 $I$ 的实光滑紧窗 $g$ 置
$$
          b(x,Z_0)=\frac{A}{k(x)+U},\qquad
          C_g=P\big(b(x,Z_0)g(x)\big).
$$
这里 $A=1$ 只在非中心使用，$A=F^2$ 或 $a(F)^2$ 可在两种区间使用。$P$ 只积分 $x$，$Z_0$ 在积分内固定。在中心区间先在分母加 $\delta>0$，记为 $b_\delta$，最后令 $\delta\downarrow0$。所有情形一致有
$$
   |b_\delta|\le C\sqrt A,\qquad
   |\partial_x b_\delta|+|\nabla_{Z_0} b_\delta|\le C,
   \qquad |(k+U)\partial_x b_\delta|\le C\sqrt A.                  \tag{10}
$$
中心取 $A=F^2$ 时用 $F^2/(k+F+\delta)^2\le1$，取 $A=a(F)^2$ 时用其在小 $F$ 处为零。另有
$$
       \big|\nabla_{Z_0} b_\delta\cdot\mathcal B(f,Z_0)\big|
                                                         \le C\sqrt A.
$$
中心时用 $|\mathcal B(f,f)|\le C F$；其余情况按分子导数有 $O(\sqrt A)$ 或分母有共同正下盖逐项验证。

对每个固定 $\delta$，可把 $b_\delta g$ 在 $x,Z_0$ 上连同二阶导数一致逼近为有限个光滑紧支 $x$ 窗与 $Z_0$ 多项式的乘积之和。先在支撑稍大的紧盒做多项式逼近，再补紧支平台即可。对有限和按 (2) 作双交换子，质量型的梯度按导子计算。传极限时，$C_g$ 作用于 $v$ 的 $D$ 图收敛由质量型和一致一阶逼近给出；转动只落在固定的 $U v$ 上。于是
$$
 \begin{aligned}
  2\Re\langle JUv,C_g v\rangle=\mathbb E_v\big[&
     P\big((k(x)+U)\partial_x(b_\delta g)\big)
       -P(f'b_\delta g)+P(f')P(b_\delta g)\\
     &+P\big(g\,\nabla_{Z_0} b_\delta\cdot\mathcal B(f,Z_0)\big)\big] .
 \end{aligned}
$$
式中 $C_g$ 暂取加了 $\delta$ 的版本。第一项导数落到 $g$ 的部分在极限给出 $\int g'\,d\lambda$，分母零点处 $A=0$。其余各项由 (10) 及 Cauchy 控制为 $C_v\|g\|_{L^2(\lambda)}$。

同时 $\|C_g v\|\le C\|g\|_{L^2(\lambda)}$。由质量型，对 $\Gamma(C_g,C_g)$ 的平方根作三角估计，在 $x$ 导数一项用 $P(|\partial_x(b_\delta g)|^2)$ 的平方根，乘子变量的各项用 $|P(g\partial_i b_\delta)|\sqrt{\Gamma((Z_0)_i,(Z_0)_i)}$。因构成剖面一阶导数有界，得到
$$
    \|D C_g v\|\le C_v(\|g'\|_{L^2(\lambda)}+\|g\|_\infty).
$$
零阶交叉项用了 $\|M^2v\|\|v\|\|C_g\|_\infty^2$。由 (3) 插值后送 $\delta\downarrow0$，下记 $\|\cdot\|_2$ 为关于 $\lambda$ 的二次范数，
$$
   \left|\int g'\,d\lambda\right|
    \le C_v\left[\|g\|_2+\|g\|_2^{1-r}
                       (\|g'\|_2+\|g\|_\infty)^r\right].           \tag{11}
$$
对 $u_R$ 及其固定倍数，常数只花 $R$ 的固定幂。

### 热核中的上确界

以 $\chi^2\lambda$ 作局域化，$\chi$ 是支在 $I$ 的光滑实紧窗。将 (11) 用于 $\chi^2 g$ 即得局域化测度的同式，二次范数相应改变。把支撑嵌入固定大圆周，记局域化测度为 $\nu$。取周期热核 $p_t$，令 $h_t=p_t*\nu+t$，$z_t=\partial_x\log h_t$，$g_t=p_t*z_t$，$I(t)=\int |\partial_x h_t|^2/h_t$。平方根密度稿热核部分给
$$
     -\int g_t' d\nu=I(t),\qquad
     \|g_t\|_{L^2(\nu)}\le\sqrt{I(t)},\qquad
     \|g_t'\|_{L^2(\nu)}\le C t^{-1/2}\sqrt{I(t)} .
$$
还需要
$$
             \|g_t\|_\infty\le\|z_t\|_\infty
                  \le C(1+\nu(1))t^{-1/2}(1+|\log t|)^{1/2} .
$$
确实，将周期 Gaussian 和中各平移项按距离是否超过 $D\sqrt{t(1+|\log t|)}$ 分开。近项逐项除以其本身，导数的比值至多 $C_D t^{-1/2}(1+|\log t|)^{1/2}$。远项的导数绝对值总和对充分大固定 $D$ 至多 $Ct^2$，分母用 $h_t\ge t$。这证明了上确界。

对 (1) 两种情形，将 $g_t$ 代入局域化的 (11)，得 $\sqrt{I(t)}\le C_v t^{-r/2}(1+|\log t|)^C$。对 (8)，先给 $v=-u_R/2$ 的局域化测度代入同一个 $g_t$，其中 $g_t$ 仍按目标剪切波测度计算。因总变差误差指数小，$\|g_t\|_{C^1}$ 只花 $t^{-1}$ 的固定幂，取 $R=C_0(1+|\log t|)$ 即可使左端及右端各个二次范数平方的替换误差至多一。得到相同 Fisher 上盖，常数中多出的 $R$ 幂仅改对数次数。

由平方根密度稿 (2) 之后的热方程估计，有 $\|\partial_t\sqrt{h_t}\|_{L^2(dx)}\le C t^{-(1+r)/2}(1+|\log t|)^C$。故平方根的二次范数极限在尺度 $t=N^{-2}$ 的误差为 $O(N^{r-1}(1+\log N)^C)$。该时刻平方根的一阶导数范数为 $\sqrt{I(t)}/2$，在频率 $N$ 的二幂带上给相同上盖。求和得任意 $s<1-r$ 的局部 $H^s$，再选 $r>1/3$ 完成 (9)。
