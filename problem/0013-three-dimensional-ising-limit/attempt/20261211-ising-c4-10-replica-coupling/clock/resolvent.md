# 固定记录后的正预解式与第一次跨层

ising-c4-10，Lacia。[正交补全 (1)–(3)](completion.md)把剩下一半观测做完以后，两层在末端独立。下面固定未补全的记录，将原后验协方差展开成一列正项。与[按档重排](../angle/order.md)不同，这里不再选择补全过程的时间顺序。还得到只走单层的部分响应和给定另一层后的真实协方差的二次型比较。全篇先为有限表。

## 结论

沿用补全稿，把每个位置的格胞体积平方根吸收到信号 $\Xi=(X,Y)$。允许原站重复，$X_i,Y_i$ 各为自旋乘正数。先验为两份独立的零场铁磁图，可有隐藏站。时刻 $T>0$ 固定，给定对比记录 $\mathcal Z$，记
$$
 \begin{gathered}
   v_s(i)=(p_s(i),-q_s(i)),\qquad u_s(i)=(q_s(i),p_s(i)),\\
   B=\int_0^T v_s\,dZ_s,\qquad
   M_i=\int_0^T u_s(i)u_s(i)^{\mathsf T}\,ds
       =\begin{pmatrix}Q_i&J_i\\J_i&P_i\end{pmatrix},
        \qquad M=\bigoplus_i M_i,\qquad D=\sqrt M .
 \end{gathered}                                                     \tag{1}
$$
只要求方向相对记录可预测，$p,q\ge0,\ p^2+q^2=1$。$D$ 也逐项非负，因每个二阶块的平方根为 $(M_i+\sqrt{\det M_i}\,I)/\sqrt{\operatorname{tr}M_i+2\sqrt{\det M_i}}$。以下变分中的 $B,M,D$ 都保持固定。

在此后验上补充独立标准实高斯噪声 $N$，读 $y=D\Xi+N$。记 $\rho$ 为给定 $\mathcal Z$ 后 $y$ 的密度，$m(y),\Sigma(y)$ 为再给定 $y$ 后信号的均值及协方差，则
$$
           \Sigma(y)=\operatorname{diag}(\Sigma_X(y),\Sigma_Y(y)).
$$
两块均逐项非负。在 $L^2(\rho)$ 用标量正算子
$$
       L=-\Delta-\nabla\log\rho\cdot\nabla,\qquad R=(1+L)^{-1}
$$
及其逐分量作用。$R$ 正性保持且 $R1=1$。把 $\Sigma$ 当作点乘矩阵，$I_0$ 表从有限坐标到常向量值函数的等距嵌入，$I_0^*$ 即按 $\rho$ 取期望。则
$$
 \boxed{\begin{aligned}
   C=\operatorname{Cov}(\Xi\mid\mathcal Z)&=I_0^*\mathcal A I_0,\\
   \mathcal A&=\Sigma+\Sigma M R\Sigma+
                         \Sigma M R\Sigma M R\Sigma+\cdots .
 \end{aligned}}                                                     \tag{2}
$$
级数按算子范数收敛，每一项保持逐项非负。固定任一条记录即可使用，未声称收敛速率对 $T$ 或站数一致。

将 $\mathcal A$ 的每一次 $M$ 换成 $M_0=\operatorname{diag}(Q,P)$，即禁止使用 $J$，得到 $\mathcal A_0=\operatorname{diag}(\mathcal U_X,\mathcal U_Y)$。对 $Y$ 方向有算子上盖
$$
  \boxed{\quad
      I_0^*\mathcal U_Y I_0
           \ \preceq\ E[\operatorname{Cov}(Y\mid X,\mathcal Z)
                                             \mid\mathcal Z].
        \quad}                                                      \tag{3}
$$
$X$ 方向同理。比较只指半正定序。

令 $f,g$ 分别只用 $X,Y$，视为接零后的常向量。写 $W=\mathcal A f,\ V=\mathcal U_Y g$。展开路径，从 $g$ 端找第一次用 $J$ 的位置，得
$$
 \boxed{\quad
     \operatorname{Cov}(f\cdot X,g\cdot Y\mid\mathcal Z)
                  =\sum_i J_i\langle W_{X,i},R V_i\rangle_\rho .
       \quad}                                                       \tag{4}
$$
$f,g\ge0$ 时右边各项均非负。可将 $J_i$ 换成 (1) 中的时间积分，但 $W,V,R$ 仍在终时 $T$ 作一次计算。未将 (3) 用在 (4) 的随机权上。

## 完整报告

对比记录的后验密度对原表正比于
$$
   \exp\{B\cdot\Xi-\tfrac12\Xi^{\mathsf T}(TI-M)\Xi\}.
$$
这正是补全稿的似然，在 $(1)$ 中各项按格胞平方根换算。再加入 $y$，后验只余外场 $B+Dy$ 与常数 $-T\|\Xi\|^2/2$，后者不随自旋取值改变。故两层分开，任意实场的 FKG 给出 $\Sigma$ 各项非负。实际用 $u_s$ 做正交补全时，$\int u_s dK_s$ 给定 $\mathcal Z,\Xi$ 为均值 $M\Xi$、方差 $M$ 的高斯向量，故与 $Dy$ 等价，零特征空间只另添独立噪声。

$\rho$ 是单位协方差的有限高斯混合，直接求导得
$$
       \nabla (c\cdot m)=D\Sigma c,\qquad
     -\nabla^2\log\rho=I-D\Sigma D .                                \tag{5}
$$
下面证明所需的协方差配对，不要求 $\rho$ 对数凹。

## 有限高斯混合上的二次型

对任意单位协方差的有限高斯混合 $\rho$，取标量闭型 $\int|\nabla u|^2\rho$，由光滑紧支函数完备化定义 $L$。截断及紧集内光滑逼近给通常的加权一阶 Sobolev 域。常数在域内，$R1=1$，对 $(1+L)u=g\ge0$ 用 $u$ 的负部作测试即有 $R g\ge0$。在向量上置
$$
             \mathcal B=L I-\nabla^2\log\rho.
$$
二阶势有界，$\nabla\log\rho=-y+O(1)$。两个型域到二次空间都是紧嵌入。确实把 $\operatorname{div}(y u^2\rho)$ 积分，用两次 Young 不等式给
$$
             \int |y|^2 u^2 \rho\le C_\rho\int(u^2+|\nabla u|^2)\rho .
$$
紧集内可用普通小立方均值逼近及 Poincaré 不等式，界外用上式。于是 $L$ 在去常数空间有正谱隙。对光滑紧支向量场 $w$，分部积分给
$$
 \langle w,\mathcal B w\rangle
   =\|\operatorname{div}w+\nabla\log\rho\cdot w\|_2^2
           +\tfrac12\sum_{i,j}\|\partial_iw_j-\partial_jw_i\|_2^2 .
                                                                    \tag{6}
$$
由刚才的带 $|y|^2$ 上盖传到整个型域。零型向量的旋度为零，在全空间是某个局部一阶 Sobolev 函数 $h$ 的梯度。可先作卷积，再对光滑无旋向量沿射线取原函数，在每个球中扣同一单位球均值，由局部 Poincaré 得到这个结论。第一项为零给 $\operatorname{div}(\rho\nabla h)=0$。用 $\chi_R\tanh h$ 测试，$\chi_R$ 是半径 $R$ 上等于一的光滑截断，导数 $O(1/R)$。界项趋零，得 $\int(\cosh h)^{-2}|w|^2\rho=0$。故 $\mathcal B$ 无核，由紧嵌入及势有界得 $\mathcal B\ge c_\rho I>0$。

对光滑有界且导数有界的 $g$，取去常数的 $u=L^{-1}(g-E_\rho g)$。有
$$
         \nabla u=\mathcal B^{-1}\nabla g,\qquad
         \operatorname{Cov}_\rho(g,h)=
                    \langle\nabla h,\mathcal B^{-1}\nabla g\rangle .
                                                                    \tag{7}
$$
为核对求导，局部 $\Delta u$ 在二次空间，先乘光滑截断再用 Fourier 二阶估计，即有局部二阶导数。原方程在分布上求导给 $\mathcal B\nabla u=\nabla g$。用 $\chi_R^2\nabla u$ 测试此方程，因势有界、$\nabla u,\nabla g$ 在二次空间，得 $\int\chi_R^2|\nabla^2 u|^2\rho$ 一致有界。故 $\nabla u$ 在型域，可去截断，以正谱隙得 (7) 第一式。第二式是原标量弱方程。

## 正项展开

由 (5)、(7) 和全协方差，
$$
        C=I_0^*[\Sigma+\Sigma D\mathcal B^{-1}D\Sigma]I_0 .
$$
记 $T_0=1+L$，则 $\mathcal B=T_0 I-D\Sigma D$。由 $\mathcal B\ge c_\rho I$ 且 $D\Sigma D$ 有界，得 $\mathcal B\ge c'_\rho T_0 I$。故
$$
       \|R^{1/2}D\Sigma D R^{1/2}\|
       =\|\Sigma^{1/2}M R\Sigma^{1/2}\|<1 .
$$
使用 $D$ 与标量 $R$ 可交换以及 $AB$ 与 $BA$ 的平方范数恒等式，即对某算子 $U$ 有 $\|U^*U\|=\|UU^*\|$。按 Neumann 级数展开即得 (2)。此处不要求 $\Sigma$ 可逆。各项保持非负是用展开后的 $\Sigma,M,R$，不要求 $\Sigma^{1/2}$ 逐项非负。

删去 $J$ 的级数也按范数收敛。尽管 $M-M_0$ 未必半正定，对每一项和每个非负输入，删去后的输出仍逐项非负且不超过原来的输出。原来各项的范数有几何上盖，对有号输入可先取逐项绝对值。分出第一条跨层边可写作
$$
                  \mathcal A=\mathcal A_0+
                           \mathcal A(M-M_0)R\mathcal A_0 .
$$
这证明 (4)。

## 单层比较

给定 $X,\mathcal Z$，$y$ 的密度记作 $\rho_X$。此时 $X$ 只是一个参数，$y$ 仍为单位协方差的有限混合。末端的 $Y$ 均值与 $\Sigma_Y(y)$ 不再改变，因为给定 $y,\mathcal Z$ 后两层已独立。置 $D_Y$ 为 $D$ 中属于 $Y$ 的列，
$$
 \mathcal B_X=(1+L_{\rho_X})I-D_Y\Sigma_Y D_Y^{\mathsf T},\qquad
 \mathcal B_0=(1+L_\rho)I-D_Y\Sigma_Y D_Y^{\mathsf T}.
$$
前者是对给定 $X$ 后使用 (5)–(6) 的算子，后者是只在向量场不依赖 $X$ 时的平均型。二者均有严格正下界，后者还可直接用 $\mathcal B_0\ge \mathcal B$。对任一 $h(y)$，由
$\langle h,\mathcal B_X^{-1}h\rangle=\sup_w(2\langle h,w\rangle-\langle w,\mathcal B_X w\rangle)$
知
$$
 E[\langle h,\mathcal B_X^{-1}h\rangle_{\rho_X}\mid\mathcal Z]
                     \ge \langle h,\mathcal B_0^{-1}h\rangle_\rho .
$$
确实把每份上确界限制到同一个紧支光滑 $w(y)$ 再取上确界即可。取 $h=D_Y\Sigma_Y g$。给定 $X$ 的协方差由 (7) 给出，右侧的算子展开用 $D_Y^{\mathsf T}D_Y=P$ 恰为 $\mathcal U_Y$ 的第二项以后各项。加上 $\Sigma_Y$ 的普通均值，即得 (3)。

## 下一项

(4) 中 $W_X$ 的均值由原始响应控制，$\mathcal U_Y$ 在常向量上的二次配对由 (3) 控制。仍缺把这两个信息用于同一位置、同一补充记录下的乘积的估计。所有有限图式可在实际有限站边际上直接使用。未传递无限时间或假设存在统一预解式谱隙。
