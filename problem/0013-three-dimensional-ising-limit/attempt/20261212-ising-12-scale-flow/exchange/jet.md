# 全空间局域图核上的实模时间导数

Lacia，ising-12。采用[固定磁波导数 (1)–(3)](../speed.md)、[近向公共倍数 (1)、(3)–(6)](../cone/multiple.md)、[邻向图核 (1)、(3)](../cone/rotation.md)、[归一化边界 (2)–(3)](boundary.md)和各自所列前提。固定一枚题定实际磁切线，增广网。把固定磁波稿的结论推广至全物理空间的一枚稠密图核，并计算按推进尺度缩放的模谱之差。

## 共同测试

仍记
$$
      B_R=L_R K_W L_R^*,\quad T_R=L_R K_{D_R}L_R^*,\quad
      V_R(s)=e^{-isT_R}e^{isB_R},\quad V(s)=e^{i\sinh(s)Q_y/2}.
$$

取 $n$ 为正 $y$ 向，$B_n$ 为其楔推进，$d=1/4$。取 $x=A\Omega$，其中 $A$ 在有限个紧含 $C_{n,d}$ 的小菱形生成的代数中。用近向公共倍数稿的 $SL_2$ 记号、$L=\operatorname{diag}(1/2,-1/2)$ 和复局部向量 $\mathcal F$，置

$$
           h_X=\mathcal F(\exp(i\pi L/2)\exp X),\qquad
           h_0=e^{-\pi B_n/2}x ,
$$

$X$ 取复 Lie 代数零点附近的小球。所有 $h_0$ 张成 $e^{Q_y/4}$ 的图核，因而也是 $Q_y$ 的图核。给定任一实紧段 $I$，可取共同的小球与 $I$ 的复邻域，使充分大 $R$ 时 $V_R(s)h_X$ 在这两个参数上全纯，且

$$
   \boxed{\qquad
      \partial_s^j\partial_X^\alpha V_R(s)h_X
           \longrightarrow \partial_s^j\partial_X^\alpha V(s)h_X
            \qquad(j\ge0)
     \qquad}                                                       \tag{1}
$$

在稍小邻域局部一致强收敛。允许任意固定的多重指标。由 $\exp(i\pi L/2)$ 左右换元，所有固定阶 Lorentz 导数均在此列。小球、邻域、起始半径可以依赖于原测试的定位及 $I$。特别在此族固定测试 $h$ 上，实 $s\in I$ 时 $e^{is B_R}h$ 属于 $B_R,T_R$ 的普通共同域，且

$$
        H_R(s)h=e^{-is B_R}(B_R-T_R)e^{is B_R}h
                   \longrightarrow \tfrac12\cosh(s)Q_y h.
                                                                    \tag{2}
$$

$H_R(s)$ 为[正型稿 (1)–(2)](difference.md)的正自伴算子。在普通共同域它确实等于上述差。将该稿 (1) 截在 $[1/j,j]$ 后，用标量 $1/(1+t)$ 分别中心化，两项对共同域向量均由对数谱支配而强收敛。与型域中任一向量配对再去截断，得所述算子域识别。

## 全纯插值的微调

令 $z$ 在下条带，$w=e^{-z}$，$\zeta(w)=(w-i)/(w+i)$。取 $c$ 在 $I$ 的复邻域，记 $w_c=e^{-c}$。用近向公共倍数稿 (4) 的旋转角 $\theta_R(w)$，置

$$
 \begin{aligned}
     H_c(w)&=i+w-1/w-(w_c-1/w_c),\\
     r_c(w)&=\left(\frac{1-\zeta(w)^2}{1-\zeta(w_c)^2}\right)^3,\\
     \theta_{R,c}(w)&=\theta_R(w)-r_c(w)\theta_R(w_c),\\
     G_{R,c,X}(w)&= R_{\theta_{R,c}(w)}
             \exp((\log H_c(w))L)\exp(r_c(w)X),\\
     F_{R,c,X}(z)&=e^{-(z-c)^2}\mathcal F(G_{R,c,X}(w)).
 \end{aligned}                                                     \tag{3}
$$

于是 $H_c(w_c)=i$，$r_c(w_c)=1$，$\theta_{R,c}(w_c)=0$。故 $F_{R,c,X}(c)=h_X$。在 $c$ 位于条带外时，这个取值只需用 (3) 的局部公式。

缩小复邻域，写 $T=|H_c|$，$\beta=\arg H_c$，则
$$
       T\sin\beta\ge\tfrac12+\Im w+\Im(-1/w),\quad
       \tfrac12\le T\le C_I\max(|w|,|w|^{-1}),\quad
       |r_c(w)|\le C_I T^{-3}.
$$

在 $|w|\ge1$ 取 $j=1$，在 $|w|\le1$ 取 $j=2$。由原角函数的端点三阶余量，
$|\theta_{R,c}(w)-\theta_{j,R}|\le o_R(1)T^{-3}$。剥去左侧实旋转和实推进后，

$$
      \|a_T^{-1}R_{-\theta_{j,R}}G_{R,c,X}(w)-e^{i\beta L}\|
            \le (o_R(1)+C_I\|X\|)\sin^2\beta .
$$

旋转误差至多放大 $\max(T,1/T)$ 倍，右侧的 $\exp(r_c X)$ 不必交换次序。故选 $X$ 足够小、$R$ 足够大可用近向公共倍数稿 (3)，存在 $d_*>1/4$。固定 $1<\lambda<4d_*$，则两单侧系数 $\lambda\cosh(\log R)/(2R)$ 最终小于 $d_*$。该稿 (5)–(6) 的同一最大模论证即得

$$
             F_{R,c,X}\in V_{\lambda,R}^{\rm ran}
                     \subset U_R\mathscr H ,
$$

其中第一空间为加强系数后的两值域交，第二包含对开盘和外正则盘都成立。$F_{R,c,X}$ 有共同双边 Gaussian 上盖，参数全纯。这里保留 $\theta_R(w_c)$ 的复值，无需角函数对复参数为实。

## 过边界

记 $M_R$ 为 $U_R$ 的等距乘法，$Y_{R,c,X}=M_R^*F_{R,c,X}$。两边几乎处处 $Y_{R,c,X}=U_R^*F_{R,c,X}$，所以由 Hardy 函数的双边 Poisson 积分，$Y_{R,c,X}$ 有共同的带内常数上盖。下半邻域的 $Y_{R,c,X}(c)$ 与上半邻域的 $U_R(\bar c)^*h_X$ 在实段拼接全纯。具体地由 $U_R(c)Y_{R,c,X}(c)=h_X$，对固定 $R$ 令 $c$ 趋向实点，任意弱聚点都等于该点的 $U_R^*h_X$，因边值酉且伴随强连续。故标量配对可用 Morera，局部有界得向量全纯。上半邻域由归一化边界稿强收敛，局部一致上盖即把强收敛传到稍小的整个邻域。可在上半邻域的小圆盘上先用 Cauchy 取 Taylor 系数的强极限，再用共同几何尾依次扩大圆盘。$X$ 方向也有共同上盖，故对紧参数一致并允许求导。极限的全纯式由近向公共倍数稿 (3) 在 $\beta=\pi/2$ 的指数余量确定。由此得 (1)，实微分按固定磁波稿末段得 (2)。

## 缩放的模谱

$B_R/R$ 是 Lorentz Lie 代数中一族收敛元素的生成元，记其极限生成元为 $N$。具体令 $L_x,L_y$ 为时空矩阵表示的两份标准推进元，$e^{isN}$ 实现的实群为
$$
           \exp\big(s(L_x+[L_y,L_x])/2\big).
$$
这里 $\operatorname{Ad}(\exp((\log R)L_y))L_x=
\cosh(\log R)L_x+\sinh(\log R)[L_y,L_x]$。由群强连续性 $B_R/R\to N$ 强预解。该零旋转固定正 $y$ 向光矢量及原点，故 $N$ 和 $Q_y$ 强对易。

取 $f(x)=\int e^{-itx}\,d\nu(t)$，其中 $\nu$ 为 $\int(1+|t|)d|\nu|<\infty$ 的复测度。例如 $f$ 可为任意 Schwartz 函数。对上述图核向量、固定磁波稿的向量及其所许固定导数，实 $s$ 紧段上一致有

$$
  \boxed{\quad R\big[f(B_R/R)-e^{-isB_R}f(T_R/R)e^{is B_R}\big]h
           \longrightarrow \tfrac12\cosh(s) f'(N) Q_y h .
     \quad}                                                        \tag{4}
$$

事实上取 $u=t/R$，由实酉消去，

$$
 e^{-iu B_R}-e^{-isB_R}e^{-iuT_R}e^{isB_R}
       = e^{-iu B_R}V_R(s-u)^*\,[V_R(s-u)-V_R(s)] .
$$

固定 $t$ 时，乘 $R$ 作用于 $h$，由 (1) 和 (2) 得极限 $-it e^{-itN}\cosh(s)Q_y h/2$。在 $|u|\le1$ 时范数至多 $C_h|t|$，用扩大一的实紧段上的一阶导数。在 $|u|>1$ 时用 $2R\|h\|\le2|t|\|h\|$，故积分可取极限。此式没有让无界生成元强作用在依赖 $R$ 的移动波上。

## 多项式与混合乘积的域

对 $m\ge1$ 固定，在上述图核或固定前管磁波上，还有

$$
   \boxed{\quad R^{1-m} e^{-isB_R}(B_R^m-T_R^m)e^{isB_R}h
      \longrightarrow \tfrac m2\cosh(s) Q_y N^{m-1}h .
       \quad}                                                      \tag{5}
$$

先不假设左侧的 $T_R^m$ 域。对固定 $R$ 使用恒等式

$$
    e^{-i(s+t)T_R}e^{is B_R}h=V_R(s+t)e^{-itB_R}h.
$$

右侧在实 $t=0$ 处可微任意阶。局域图核用 (1) 的参数 $X$ 表实 Lorentz 扰动，固定磁波在前管内用其复点参数。故左侧向量属于相应普通域，且

$$
      e^{-isB_R}T_R^m e^{isB_R}h
        =\sum_{k=0}^m {m\choose k} i^k
                       V_R(s)^* V_R^{(k)}(s) B_R^{m-k}h .
$$

右端 $V_R^{(k)}$ 只读向量导数。$B_R/R$ 的 Lie 系数有界且收敛，故 $R^{k-m}B_R^{m-k}h$ 是固定有限张 Lorentz 导数表的收敛线性组合。按 (1) 逐项取极限，$k=0$ 消去，$k\ge2$ 消失，$k=1$ 即给 (5)。以上均未假设任意次序的两枚模算子乘积在同一向量上有定义。
