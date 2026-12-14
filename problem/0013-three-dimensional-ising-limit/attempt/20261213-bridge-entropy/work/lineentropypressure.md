# 临界直线磁场的非解析张力及圆线的长度项

## 1　格上线压力

采用[磁线稿](lineentropyfield.md)的条件、[磁点分离与近对](quartic.md)所用的热余幂及[圆线稿](lineentropycircle.md)第 4 节的直线四点论证。磁单位 $G_X(e_1)=1$。沿原格一条轴定义
$$
 \begin{gathered}
    \chi_1=\sum_{j\in\mathbb Z}G(je_1),\qquad
    A_n(h)=\log E_c\exp(h\sum_{j=1}^n\sigma_{je_1})
                                         -\tfrac12 n\chi_1 h^2,\\
    \mathcal T(h)=-\lim_{n\to\infty} A_n(h)/n .
 \end{gathered}
$$
$\chi_1<\infty$ 因 $2\alpha>1$。$\mathcal T$ 是扣去解析二次项后的正线张力。下文为纸面候选。

**定理。** 该极限存在。$h\ne0$ 充分小时，用 $R$ 使 $|h|R g_R\asymp1$，就有
$$
      \boxed{\quad
          \mathcal T(h)\asymp R^{-1},\qquad
          \operatorname{sgn}(h)\,\mathcal T'(h)\asymp g_R .
                    \quad}                                         \tag{1}
$$
首个乘积超过一的二幂即可。沿任一实际磁列，存在只依赖该磁律的函数 $\mathcal T_X$，使
$$
          R\mathcal T\big(t/(R g_R)\big)\to\mathcal T_X(t)
                     \qquad(t\in\mathbb R),                       \tag{2}
$$
局部一致。$t\ne0$ 时解析，全部固定阶导数亦局部一致收敛。沿固定点 $Q$，有
$$
       \boxed{\quad \mathcal T_Q(t)=\frac{c_Q}{2\pi}
                                   |t|^{1/(1-d)} .\quad}           \tag{3}
$$
$c_Q$ 是[圆线定理 (3)](lineentropycircle.md)中的长度系数。指数严格介于二和四之间。这里沿一条**体临界**磁切线先取线磁场的极限；没有假设原格二点是纯幂。

## 2　超可加与次可加同时使用

记 $S_n=\sum_{j=1}^n\sigma_{je_1}$，
$$
       D_n(h)=\log E_c e^{h S_n}-\tfrac12 h^2 E_c S_n^2 .
$$
翻号后可令 $h\ge0$。格上 FKG 给 $A_n$ 超可加，GHS 在两段源上使混合协方差至多零场，故 $D_n$ 次可加且非正。精确地
$$
       D_n(h)-A_n(h)=h^2\sum_{l\ge1}(l\wedge n)G(le_1)
                                      \asymp h^2 n^2 g_n^2 .        \tag{4}
$$
上盖分别用 $2\beta<2$ 和 $2\alpha>1$，下盖取 $l\in[n,2n]$。右边除以 $n$ 趋零。故两种有限长度给同一极限，且
$$
                  -D_n(h)\le n\mathcal T(h)\le -A_n(h).
                                                                    \tag{5}
$$
$n=R$ 时由[磁线 (4)](lineentropyfield.md)及 (4) 得 (1) 上盖。下盖取 $n=\lfloor\delta R\rfloor$，$\delta$ 充分小且固定。由[圆线稿第 4 节](lineentropycircle.md)的同一四点证明，所有实际切线的单位直弧四累积量积分严格负。该论证的近对估计沿任意实际磁列可用，见[分离近对 (3)](quartic.md)的有缓冲版本。对裸点亦可直接用热秩一上盖，近两点先投影到固定小壁，付 $C G_X(s)/\sqrt{K_X(s)}=O(s^\gamma)$；其余二点用互离固定小壁，Lebowitz 确保不被其它位置抵消。由切线紧性及[磁线第 2 节](lineentropyfield.md)的碰撞一致可积，负上盖对所有足够大 $n$ 一致。按 $|h|n g_n$ 展开，四阶以后的系数由磁线稿一致上盖，而该参数在固定 $\delta$ 时有正下盖，且可使它一致充分小。故 $D_n(h)\le-c_\delta$，得下盖。特别 $\mathcal T(h)=o(h^2)$ 且 $\mathcal T(h)/h^4\to\infty$，因为 $R g_R^2\to0$ 而 $R^3g_R^4\to\infty$。

$-D_n$ 凸，因 GHS，也见下节。极限凸且偶，用从零到 $h$ 及从 $h$ 到 $2h$ 的差商即得 (1) 的导数界，下一节给出可微性。

## 3　取极限及解析形状

对 $\nu=t\mathbf1_{[0,L]}(s)\,ds$ 置
$$
    D_X(L,t)=\log Z_X(\nu),\qquad
    A_X(L,t)=D_X(L,t)-t^2\int_0^\infty(l\wedge L)G_X(le_1)\,dl .
$$
这里轴上的表经直线嵌入。$L$ 固定时格上 $n=\lfloor RL\rfloor$、$h=t/(R g_R)$ 的 $D_n,A_n$ 分别趋于这两个值。第一项用[整函数](lineentropyfield.md)，第二项按 (4) 两端统一截尾。两条加法不等式保持，除以 $L$ 后两值之差为 $O(t^2 L^{1-2\alpha})$，$L\ge1$。由 (5) 及夹逼，
$$
      -D_X(L,t)/L\le \mathcal T_X(t)\le -A_X(L,t)/L .
                                                                    \tag{6}
$$
这也证明 (2) 及其局部一致性。任意实际 $X$ 有
$$
         \mathcal T_X(t)=a^{-1}
            \mathcal T_{\sigma_{\log a}X}(a\,g_X(a)t),\qquad
           g_X(a)=\sqrt{G_X(a e_1)},
$$
因换元时线体元与磁单位各乘相应系数。$\mathcal T_X(1)$ 一致正且有上盖，故固定端必为 (3) 的幂次，剩下辨认常数。

记 $w=t^2$，$\mathcal H_X(w)=\mathcal T_X(\sqrt w)$。先在格上对 $-D_n(\sqrt w)/n$ 取 Lee–Yang 零点分解，对 $h$ 的固定伸缩可吸收到 $x_j$，
$$
      \frac1n\sum_j\{x_j w-\log(1+x_j w)\},\qquad x_j>0 .
$$
在割平面 $\mathbb C\setminus(-\infty,0]$ 的每个紧集内，每项模至多 $C_K(x_j-\log(1+x_j))$，按 $x_j$ 在零、有限正段及无穷分开即得。因此先对固定格用 (5) 和正轴一点的上盖取 $n\to\infty$，后对 (2) 的原格列再取极限。两步都在割平面紧集一致，因实轴极限唯一。故 (2) 的导数结论成立，且
$$
               (-1)^j\mathcal H_X^{(j)}(w)>0\qquad(j\ge2,\ w>0).
$$
各弱号直接由有限和；若某阶在正轴消失，因再高一阶的号，便在一侧恒零，解析性给多项式。但换元式和滑动幂给 $\mathcal H_X(w)=o(w)$、$\mathcal H_X(w)/w^2\to\infty$ 于 $w\downarrow0$，矛盾。

## 4　大圆的长度项

在固定点 $Q$，将半径 $R$ 的圆均分为 $m=\lfloor 2\pi R/L\rfloor$ 条弧，长度 $l=2\pi R/m$，固定 $L>1$ 后送 $R\to\infty$。每段的完整方差扣除量 $\log Z_Q$ 趋于直段 $D_Q(L,1)$，用刚性运动和[整函数](lineentropyfield.md)的碰撞估计。按 GHS 和 FKG，圆的完整方差扣除量与各段之和的差在负的全部跨段二点积分与零之间。每一段与余下弧的二点积分至多 $C l^{2-2d}$，由弧长与弦距可比，将相邻端点距离 $u$ 至 $l$ 积分，余下长距用 $2d>1$。所以按总长除的误差至多 $C l^{1-2d}$。从完整扣除改为[圆线有限部分 (1)](lineentropycircle.md)添的总量为 $O(R^{2-2d})$，除总长亦趋零。先送 $R$ 再送 $L$，由 (6) 得 $c_Q/(2\pi)=\mathcal T_Q(1)$，完成 (3)。

