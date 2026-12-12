# 三次替换的跨尺度二次界

**结论。** 采用[标记稿](../variation/mark.md)的切线、独立两份 $X,Y$、$S=(X+Y)/\sqrt2$、$D=(X-Y)/\sqrt2$、标记内积 $\nu_f$ 和常数 $V_h,b_h,c_h,d_h,R_h$。固定的源 $f\ge0$ 可以是非零 Schwartz 窗。记 $\sigma_h=\sqrt{V_h}$。取任意实光滑紧支 $g$，令
$$
 \begin{aligned}
 J_h(g)(z)&=\int g(y)\rho_{h,y}(z)\frac{3D_h(y)^2}{V_h}\,dy
                         =\nabla_z T_h(g),\\
 A_h(g)(z)&=J_h(g)(z)-d_h g(z).
 \end{aligned}
$$
存在 $\delta>0$，使对任意 $0<h\le r\le1$ 有
$$
 \boxed{\quad
  \left|\nu_f\big(H A_h(g)A_r(k)\big)\right|
                     \le C_{f,g,k,H}(h/r)^\delta .
 \quad}                                                            \tag{1}
$$
$k$ 为另一枚光滑紧支窗，$H$ 为任意固定差场柱多项式。组成 $H$ 的固定宏观 Schwartz 窗可以相互重叠，也可以与 $g,k,f$ 任意重叠。$\delta$ 可依赖这些固定选择。由此 $N$ 个连续二幂下的平均有 $O(N^{-1/2})$ 的标记梯度误差，见 (6)。

## 近端余量乘两枚较宽的局部场

置
$$
             W_h(y)=3S_h(y)D_h(y)^2/V_h-d_h S_h(y).
$$
它对两层同时翻号为奇，两层远端系数各自为零，二范数至多 $C\sigma_h$。采用 t13s 的[两层相对平滑 (3)](../../20261211-tangent-uniqueness/transport/tree.md)。对 $v$ 在任一固定紧集，取
$$
        U_{h,r,v}=\int g(y)\rho_{r,v}(y)W_h(y)\,dy .
$$
则
$$
               \|U_{h,r,v}\|_2\le C \sigma_r (h/r)^\delta .        \tag{2}
$$
确切地说，对积空间的零均值量 $W$，写 $P_XW=W-E[W\mid Y]$ 及 $P_YW=W-E[W\mid X]$，则 $W=P_XW+E[P_YW\mid Y]$。两投影分别用所引 (3)，再用条件期望收缩。$\rho$ 为偶核，乘 $g$ 后只需相应协方差界的绝对值版本，见所引 (4)。该界在半径 $r$ 的窗上直接积分，使用 $|g(y)\rho_{r,v}(y)|\le C r^{-3}\mathbf1_{|y-v|\le Cr}$ 和 $2b+2\delta<3$。若 $h$ 与 $r$ 可比则用二范数直接上盖。以下亦可将 $\rho_{r,v}$ 换成任一同尺度同上盖的固定支撑倍数窗。

对 $m=0,1$ 置
$$
       Z=U_{h,r,v}\big(D_r(v)^2/V_r\big)^m .
$$
所需估计为
$$
             |E[S(f)H Z]|\le C (h/r)^\delta.                       \tag{3}
$$
(2) 中的 $\sigma_r$ 在此必须消去。为此使用[有号图样投影 (1)–(2)](../../20261211-tangent-uniqueness/higher/signed.md)的直接推论。若中心在 $v$、半径 $C_0 r$ 的局部奇读数 $Z$ 与 $F$ 相隔，$F$ 只读半径 $L$ 以外的两层，$L\ge C_1 r$，则
$$
       |E[ZF]|\le C\frac{\sigma_L}{\sigma_r} E|Z|\, E|F|.         \tag{4}
$$
在两层原格把密度比分别写成 $1+O(\sigma_L/\sigma_r)$，相乘后常数项被 $EZ=0$ 消掉。固定各宽度后传给切线，半径可留出固定比例的缓冲。有界柱函数逼近、固定矩收敛及截断允许上述多项式读数，空间积分可先在局部区内作 Riemann 和。Schwartz 外窗可先截断，保持缓冲。由此避免对连续场额外假设条件独立。

证明 (3) 时，把 $S(f)H$ 展开成有限个固定宏观线性窗的乘积 $F$。设 $F_L$ 为每个宏观窗均乘上同一枚径向截断后的乘积。截断在 $v$ 的 $L$ 邻域内为零，在 $2L$ 外为一，介于零和一之间。每个窗在半径 $2L$ 内留下的部分，在任意固定 $L^p$ 阶的随机范数为 $O_p(L^{3-b})$，其中 $0<L\le1$。这由二点上盖和 Wick 立即得到。故
$$
 \|F-F_L\|_2+\|F_L-F_{2L}\|_2\le C L^{3-b}.
$$
先设 $C_1r\le1/2$。在 $L_0=C_1 r$ 上用 Hölder，(2) 的二范数乘其余固定高矩，给
$$
             |E[Z(F-F_{L_0})]|
                   \le C\sigma_r(h/r)^\delta r^{3-b}.
$$
再按 $L=2^j L_0$ 向上走到首个 $L\in[1/2,1]$。每一差分 $F_L-F_{2L}$ 都支在半径 $L$ 外，且 $Z$ 为局部奇读数、$E|Z|\le C\sigma_r(h/r)^\delta$。用 (4) 支付每层 $C\sigma_L(h/r)^\delta L^{3-b}$，末项单独用 (4) 支付 $C(h/r)^\delta$。由于 $\sigma_L\le C L^{-b}$ 且 $3-2b>0$，这些上界的和给出 (3)。$C_1r>1/2$ 时直接用 (2) 和 Hölder 即够。这一论证的宏观乘积还容许有限个固定的 $S$ 和 $D$ 混合因子。

## 标记位置移动

先估计 $\nu_f(H A_h(g)J_r(k))$。按定义展开第一项，写 $F=S(f)H$，得
$$
 \iint g(y)k(v)\,
 E\left[F\, S(\rho_{h,y}\rho_{r,v})
             \frac{3D_h(y)^2}{V_h}\frac{3D_r(v)^2}{V_r}\right]dy\,dv .
$$
把 $S(\rho_{h,y}\rho_{r,v})$ 换成 $\rho_{r,v}(y) S_h(y)$，误差 $O(h/r)$。事实上
$$
 |\rho_{h,y}(z)\,[\rho_{r,v}(z)-\rho_{r,v}(y)]|
 \le C (h/r) r^{-3}\,\rho_{h,y}(z)\mathbf1_{|y-v|\le C r}.
$$
先把 $S,D$ 全展开成两层原磁窗，测试取绝对值，用两层各自的 Wick 上盖。在宽度 $h$ 的三枚因子和宽度 $r$ 的两枚因子中，至少一枚配到固定宏观窗，支付 $O(1)$。余下至多两对局部配对，$hh$ 配对至多 $CV_h$，$hr$ 或 $rr$ 配对至多 $CV_r$。后一项用宽窗对任一点的二点行和上盖，$V_r\asymp K_X(r e_1)$ 为全尺度比较的推论。因 $V_r\le C V_h$ 且 $V_r$ 在 $r\le1$ 时有正常数下界，总费用至多 $C V_h V_r$，恰被分母支付。最后对 $y,v$ 积分即得所称误差。

对减去的 $d_hg$ 项，把 $S(g\rho_{r,v})$ 换成
$$
              \int g(y)\rho_{r,v}(y)S_h(y)\,dy .
$$
相差的测试被 $C(h/r)r^{-3}\mathbf1_{|z-v|\le Cr}$ 上盖，由平滑核质量为一、$g$ 与 $\rho_{r,v}$ 的梯度界可知。这里有三枚宽度 $r$ 的局部因子，仍有一枚配到外面，故误差同为 $O(h/r)$。两项相减，剩下
$$
     \int k(v)\,
 E\left[F\, U_{h,r,v}\frac{3D_r(v)^2}{V_r}\right]dv,
$$
由 (3) 得 $O((h/r)^\delta)$。把 $J_r(k)$ 换成固定窗 $k$ 时，上述位置移动只付 $O(h)$，主项为 $E[F\int g(y)k(y) W_h(y)\,dy]$，由宏观尺度的 (2) 和 Cauchy 至多 $C h^\delta$。由于 $d_r$ 一致有界，两种估计合并给 (1)。

## 任意一次逐槽替换

置
$$
    L_h(g)=\frac{V_h}{R_h}\big(T_h(g)-c_hD(g)\big).
$$
对单项式 $G=\prod_{i=1}^n D(g_i)$，$G_{\hat i}=\prod_{j\ne i}D(g_j)$，定义
$$
     P_h G=G+\sum_i L_h(g_i)G_{\hat i},\qquad
     \overline P_{j,N}G=\frac1N\sum_{\ell=j}^{j+N-1}P_{2^{-\ell}}G
                    \quad(j\ge0).
$$
这些定义按线性延至固定柱多项式，所有 $g_i$ 光滑紧支。由 $c_h-d_h=R_h/V_h$ 有
$$
 \nabla P_hG=\sum_i\frac{V_h}{R_h} A_h(g_i)G_{\hat i}
                                  +\sum_i L_h(g_i)\nabla G_{\hat i}.\tag{5}
$$
[标记稿 (3)、(6)](../variation/mark.md)给出 $\|L_h(g_i)\nabla G_{\hat i}\|_{\mathscr H_f}=O(h^{\delta'})$，$\delta'>0$，因为原证明的 $L^{2+\epsilon}$ 插值保留正幂。第一项各两尺度的内积满足 (1)，且 $V_h/R_h$ 一致有界。故
$$
 \boxed{\quad
   \|\nabla\overline P_{j,N}G\|_{\mathscr H_f}\le C_G N^{-1/2},
   \qquad
   \|\overline P_{j,N}G-G\|_2\le C_G\,2^{-\delta' j}/N .
 \quad}                                                            \tag{6}
$$
首式将 $2^{-\delta|\ell-\ell'|}$ 在两指标上求和得 $O(N)$，第二项的范数和不超过常数。次式仍由 $L^{2+\epsilon}$ 插值和 Hölder。若有固定额外宏观多项式 $H$ 只作乘数，(1) 亦给同一梯度上界于 $H\nabla\overline P_{j,N}G$，常数可依赖 $H$。这里没有声称 $\nabla(H\overline P_{j,N}G)$ 趋零，除非对 $H$ 的插槽一起替换。

## 无尺度律时的必要增长

取[伸缩稿](../variation/dilation.md)的固定高斯窗 $f$ 和 $\mathcal B_f$。由其 (3)，记 $\lambda_h=\tfrac12\partial_{\log h}\log R_h-N'(0)$，有
$$
        \mathcal B_f(P_hG)=\mathcal B_f(G)
                             -\lambda_h \nu_f(\nabla G)+o(1).       \tag{7}
$$
误差对固定 $G$ 成立。若该切线没有尺度律，则存在光滑紧支窗组成的固定多项式 $G$ 使
$$
                     \nu_f(\nabla G)=0,\qquad\mathcal B_f(G)\ne0.
$$
否则在所有紧支柱多项式上必有 $\mathcal B_f=c\nu_f\circ\nabla$，因为后一泛函在非零非负线性窗上非零。用紧支窗逼近 $D(f)$ 并用方差规范得 $c=0$，与[伸缩稿](../variation/dilation.md)的末节矛盾。

对该 $G$，(6)–(7) 给任意固定 $j$ 和充分大的 $N$
$$
       \big|\mathcal B_f(\overline P_{j,N}G)\big|
                \ge \tfrac12|\mathcal B_f(G)|,\qquad
        \|\nabla\overline P_{j,N}G\|_{\mathscr H_f}\le C_G/\sqrt N . \tag{8}
$$
每次只提高两次多项式次数，测试支撑都留在同一紧集，最细磨光宽度 $2^{-(j+N-1)}$。连续中心积分可逐个固定 $N$ 后用 Riemann 和在这两个量上任意逼近。这给出对偶范数至少 $c_G\sqrt N$ 的必要增长。故在每个固定紧集和固定次数，甚至只在这类平均检验上，若有 $o(\sqrt N)$ 乘标记梯度范数的上界，就能推出这一切线有尺度律。尚未证明此上界。
