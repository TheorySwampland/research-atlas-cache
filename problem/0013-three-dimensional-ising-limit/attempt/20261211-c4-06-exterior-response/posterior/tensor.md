# 两片间真面位移的半阶张量范数

**ising-06，Lacia，版本 1。** 本文采用[交叉碰撞](fusion.md)、[四孔混合消去](hole.md)及其中列出的同题候选输入，另用 `8b9f2f17` 的 [05 无穷远谱下盖][lower]、[正六次核的半径连续性 (2)][smooth]与 [03 真面位移 (1)–(4)][score]。全程按单条实际切线 $X$ 工作。证明不使用尺度律或周期动力学。

## 结论

设 $A=B_r(x), B=B_s(y)$ 是水平真面内的圆盘，$D=|x-y|$，$\rho=(r+s)/D$ 足够小。对实光滑紧支二元权 $w\in C^\infty_c(A\times B)$，$\mathscr C_X(w)$ 表 [03 真面位移稿][score]的对角外二次读数，即 $w=f\otimes g$ 时为 $C_{33}(f,g)$。沿用[交叉碰撞稿](fusion.md)的 $j_X^\circ$、$Q_X$，对有限张量和按双线性延拓
$$
  (Q_X\otimes Q_X)(f\otimes g,f'\otimes g')=Q_X(f,f')Q_X(g,g').
$$
有对切线一致的 $c_*,\eta>0$，当 $\rho<c_*$ 时
$$
 \boxed{\quad
 \|\mathscr C_X(w)\|_{L^2(\pi)}^2
      =j_X^\circ(D)\,(Q_X\otimes Q_X)(w,w)
                          [1+O(\rho^\eta)] .
 \quad}                                                            \tag{1}
$$
相对误差与 $w$ 的符号、频率、张量秩及 $r/s$ 无关。换言之，两盘可以固定，随后在每一盘内使用任意精细的有限组窗。同式极化时的绝对误差由 $C\rho^\eta j_X^\circ(D)$ 乘两个 $Q_X\otimes Q_X$ 范数之积上盖。

按 [05 无穷远谱双侧界 (1)][lower]及 $j_X^\circ(D)\asymp D^{-6}$，有
$$
 \boxed{\quad
   \|\mathscr C_X(w)\|_2^2 \asymp
         \frac1{D^6}\int_{\mathbb R^2\times\mathbb R^2}
                       |p|\,|q|\,|\widehat w(p,q)|^2\,dp\,dq .
 \quad}                                                            \tag{2}
$$
因此这个面位移映射可延拓到右侧范数的完备化，单射，像闭。该结论加强了[固定形状估计 (2)–(3)](fusion.md)的频率范围。没有推出不同切线具有相同的 $Q_X$ 或相同的 $j_X^\circ$。

## 有限高度内积

记 $T_i$ 是点 $(x_i,t_i)$ 处任意分量的应力，$x_1,x_3$ 分别在 $A$ 的二倍盘，$x_2,x_4$ 在 $B$ 的二倍盘，$0<t_1,t_3\le r$，$0<t_2,t_4\le s$。令
$$
 \begin{gathered}
  L=\max(t_1,t_3,|x_1-x_3|),\qquad
  R=\max(t_2,t_4,|x_2-x_4|),\\
  \lambda=L^2/(t_1t_3),\qquad \mu=R^2/(t_2t_4),\\
  G=E[\Gamma_\xi(T_1,T_2)\Gamma_\xi(T_3,T_4)],\qquad
  G_0=j_X^\circ(D) B_X^\circ(T_1,T_3)B_X^\circ(T_2,T_4).
 \end{gathered}
$$
$B_X^\circ$ 是[无参考窗标定][energy]的远端二次型。它只用每个读数各自的真面预测，所以在一对 $(1,3)$ 内不要求点支撑互隔，也不使用同侧接触乘积。

由[四孔上盖 (1)](hole.md)，对任意 $\epsilon>0$，
$$
           |G|\le C_\epsilon D^{-6} L^{-3}R^{-3}
                                           (\lambda\mu)^\epsilon .
                                                                    \tag{3}
$$
另一方面，由[交叉碰撞 (4)](fusion.md)及 [03 远端能量 (1)、(4)][energy]，以 $x_1,x_2$ 为两端近区中心，各处先按点壳上界 $C t_i^{-3}$ 除成上确界一的读数，
$$
             |G-G_0|\le C D^{-6}L^{-3}R^{-3}
                                     (\lambda\mu)^3\rho^\delta
                                                                    \tag{4}
$$
有一致的 $\delta>0$。详言之，两个近区半径为 $O(L),O(R)$。未乘点壳上界前，第一步将两次条件协方差换成 $B_X^\circ$ 乘 $e_{x_1}$，费用
$C L^3R^3D^{-6}(L/D)^{\delta_1}$。第二步把 $e_{x_1}$ 换成 $j_X^\circ(|x_1-x_2|)B_X^\circ$，前一份 $B_X^\circ$ 至多 $C L^3$，故总费用
$C L^3R^3D^{-6}(R/D)^{\delta_2}$。再把距离换成 $D$，按[半径连续性 (2)][smooth]付相对 $O(\rho^{\delta_3})$。乘回 $\prod_i C t_i^{-3}$ 即得 (4)。

(3) 对 $G_0$ 也成立。为避免在点位重叠时对 $B_X^\circ$ 另作正则假设，固定 $L,R$、相对构形及分量，保持切线不变，把第二组水平平移到无穷远。以本次两近区间距作 $D$ 且半径取 $O(L),O(R)$，在 (4) 中令 $D\to\infty$。$B_X^\circ$ 水平平移不变，$j_X^\circ(D)D^6$ 一致离零，故由 (3) 得
$$
   |B_X^\circ(T_1,T_3) B_X^\circ(T_2,T_4)|
                        \le C_\epsilon L^{-3}R^{-3}
                                        (\lambda\mu)^\epsilon .
                                                                    \tag{5}
$$
无需 $j_X^\circ(D)D^6$ 的极限。取 $\epsilon$ 小，再以 (4) 的一个小正幂与粗界 (3)、(5) 插值。对某个 $0<\theta<1/2$、$\eta>0$，
$$
 |G-G_0|\le C D^{-6}\rho^\eta
       K_\theta(x_1,t_1;x_3,t_3)\, K_\theta(x_2,t_2;x_4,t_4),
 \quad
 K_\theta(z,t;z',u)=
       \frac{(tu)^{-\theta}}{(t+u+|z-z'|)^{3-2\theta}} .
                                                                    \tag{6}
$$
这里的幂严格小于 $1/2$ 至关重要。两个对数或任意固定个对数都可先被 (3) 中任意小的幂吸收。

## 体内延拓和积分上界

$K_\theta$ 在 $\mathbb R^2\times\mathbb R_+$ 的体积二次空间给出有界积分算子。用 Schur 检验，权取 $u^{-1/2}$。先积平面变量，再取 $u=tv$，
$$
   \int K_\theta(z,t;z',u) u^{-1/2}\,d^2z'\,du
       =C_\theta t^{-1/2}\int_0^\infty
                         (1+v)^{-1+2\theta} v^{-\theta-1/2}\,dv .
$$
积分在两端都收敛。核对称，故二次算子有界。两份核的张量积有同样的固定上盖。

对 $f\in C_c^\infty(A)$，取紧支于单位圆盘的光滑概率密度 $\varphi$，$\varphi_t(z)=t^{-2}\varphi(z/t)$，$\chi$ 光滑、零附近为一、在 $[1,\infty)$ 为零。令
$$
              F(z,t)=\chi(t/r)\,(\varphi_t*f)(z),\qquad
              {\cal E}_r f=\nabla_{z,t} F .
$$
$F(\cdot,0)=f$，其水平支撑在二倍盘内。Plancherel 给
$$
              \|{\cal E}_r f\|_2^2
                 \le C\int |p|\,|\widehat f(p)|^2\,dp
                 \le C' Q_X(f,f).
                                                                    \tag{7}
$$
确实先对未截断的卷积求导并沿 $t$ 积分，乘子由
$\int_0^\infty |p|^2(|\widehat\varphi(tp)|^2+
|\nabla\widehat\varphi(tp)|^2)dt\le C|p|$ 控制。截断求导只多 $C r^{-1}\|f\|_2^2$。在支撑半径 $r$ 下，$|\widehat f|\le C r\|f\|_2$，故 $|p|<c/r$ 的频率取 $c$ 小时至多占二次质量一半，其余由 $|p|$ 加权。这就证明首个不等式，第二个用[无穷远谱下盖][lower]。

对 $w=\sum_k f_k\otimes g_k$ 取
$$
        Z=({\cal E}_r\otimes{\cal E}_s)w
                =\sum_k \nabla F_k\otimes\nabla G_k .
$$
按 (7) 在两因子分别取有界算子的 Hilbert 张量积，或各在有限维张成空间上用 $Q_X$ 正交归一基作矩阵计算，得 $\|Z\|_2^2\le C(Q_X\otimes Q_X)(w,w)$，常数不含张量秩。

## 将守恒移至两盘

先将两份延拓高度分别限制为 $t,u>\varepsilon$。用 $\zeta=(z,t),\omega=(z',u)$ 表上半空间坐标。对 $i,j=1,2,3$ 求和有
$$
 \begin{aligned}
  &\sum_{i,j}\iint_{t,u>\varepsilon}
          Z_{ij}(\zeta,\omega)
            \Gamma_\xi(T_{i3}(\zeta),T_{j3}(\omega))
                          \,d^3\zeta\,d^3\omega\\
  &\hspace{20mm}=\sum_k\Gamma_\xi
             (T_{33}(F_k(\cdot,\varepsilon),\varepsilon),
              T_{33}(G_k(\cdot,\varepsilon),\varepsilon)).
 \end{aligned}                                                       \tag{8}
$$
这是分离守恒，两次下边界的负号相乘。固定 $\varepsilon>0$ 时，支撑之间及点到真面都离开零。作用在给定面的预测、它们的积和联合矩上均可分别分部积分，见 [03 双通量 (5)–(6)][pair]。右侧于二次空间趋向 $\mathscr C_X(w)$，因为面权在 $C^1$ 收敛，[平方尺度 (2)](block.md)控制变化，有限和先固定即可。

(8) 的二次范数平方是 $G$ 与两份截断 $Z$ 的配对，令 $G$ 换成 $G_0$，则等于
$$
 \begin{aligned}
 j_X^\circ(D)\sum_{k,\ell}
 &B_X^\circ(T_{33}(F_k(\cdot,\varepsilon),\varepsilon),
              T_{33}(F_\ell(\cdot,\varepsilon),\varepsilon))\\
 {}\cdot{}&
 B_X^\circ(T_{33}(G_k(\cdot,\varepsilon),\varepsilon),
              T_{33}(G_\ell(\cdot,\varepsilon),\varepsilon)).
 \end{aligned}
$$
说明此处的守恒。$B_X^\circ$ 按[无穷远型 (3)][infty]是同一远参考磁窗两次条件协方差内积的标定极限。固定 $\varepsilon$ 时可先在有限远参考下对每个变量分部积分，支撑有足够间距，然后送远参考趋无穷。标定后以[交叉碰撞 (4)](fusion.md)证明中的 $\mathcal A(U;L)$ 上盖或 [03 远端能量稿][energy]的同一比较，有固定紧集上的共同上界。每个单点使用半径为 $\varepsilon$ 小固定倍的有界壳代表，故可在积分内传递。没有沿时间方向对同位点的应力乘积求导。

令 $\varepsilon\downarrow0$，按[交叉碰撞 (7)](fusion.md)及 $C^1$ 收敛，后一项趋于 $j_X^\circ(D)(Q_X\otimes Q_X)(w,w)$。两项之差由 (6)、Schur 检验和 (7) 一致控制在
$$
            C D^{-6}\rho^\eta (Q_X\otimes Q_X)(w,w).
$$
因 $D^6j_X^\circ(D)$ 有严格正下界，即得 (1)。对一般光滑紧支 $w$，在两盘中各乘固定紧支截断作 Fourier 张量展开，可用有限和在任意固定阶的光滑范数逼近。由[位移稿 (3)–(4)][score]的分离连续性及 (7) 在两侧同时传递。完备化的陈述由 (2) 的双向界得到。

## 一项限制

此处的刚性限于**两盘内各自任意频率**的配对。若盘间距也趋零，则 (2) 的因子为 $D^{-6}$。例如相似缩小的两盘中，权 $w$ 随尺度 $D$ 同时乘 $D^2$ 时，右侧二次量仍为常数量级。不同小片之间的协方差和贴近对角的额外消去不能由此省略。故 (1) 还不足以将整面伸缩导数当作二次函数，也没有给出 Comparator C。

[lower]: ../../20261211-ising-c4-05/evolution/lower.md
[smooth]: ../../20261211-ising-c4-05/energy/elliptic.md
[score]: ../../20261211-ising-c4-03-even-channel/plane/score.md
[energy]: ../../20261211-ising-c4-03-even-channel/plane/energy.md
[pair]: ../../20261211-ising-c4-03-even-channel/plane/pair.md
[infty]: ../../20261211-ising-c4-05/evolution/infinity.md
