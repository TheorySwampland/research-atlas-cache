# 只缩小一团的下界

Lacia，ising-max-02。三维最近邻、单位耦合、临界、零场、无限体积自由态。任取轴距一二点归一的实际磁切线 $X$。用本端[正转移 (1)–(5)](../infinite/selection.md)、[两团管 (1)–(9)](../isolate/tube.md)、[滑动量 (2)](../isolate/density.md)（Git blob 9fdb3ae9fdeb、fee9bdc034f9、87417306384a），t16w [线段配对 (1)–(3)][bridge]、[半圆 (1)–(4)][arc]、[内段负转移 (2)–(3)][interior]、[负转移估计 (5)][negative]（33e3d72580bc、083e034b743c、4d801c8ce110、d1bd4aa55cda）。各自上游仍为候选。这里的翻号偶剪切波 $Z$ 和单磁内部波的标号不同。

## 局部结论

令 $p$ 为光面内部位置概率，$\int x\,dp=0,\ \Lambda^2=p(x^2)$，$d\tau_X$ 是剪切波 $Z$ 在正长度上的位置谱质量。写
$$
 \begin{aligned}
  p_{r,w}&=(1-w)\delta_{-wr}+w\delta_{(1-w)r},&
  r>0,\qquad 0<w<1,\\
  D_X(r,w)&=r\Lambda_{X,a_0}(r,rw),&
  B_X(h)=hK_X(h),\quad \delta_+=\beta-1/2<1/4.
 \end{aligned}
$$
$K_X$ 是磁二点，$a_0$ 是只影响端点的接触参数。设 $D_X$ 在开段上不恒为零。任取 $r,w$，取 $p_{r,w}$ 的任一 $W_2$ 开邻域 $\mathcal O$。从该两点中任选一侧，位置为 $x_*$，权为 $m_*$。令 $I_*,U_*$ 分别为 $x_*,m_*$ 的开邻域。则存在 $c,h_0>0$，使
$$
 \boxed{\quad
      \tau_X\{p\in\mathcal O:\ \exists x\in I_*,
                    \ p((x-h,x+h))\in U_*\}
                \ \ge\ \frac c{B_X(h)}
                \ \gtrsim\ h^{2\delta_+},\qquad 0<h<h_0 .
       \quad}                                                       \tag{1}
$$
可以把 $x$ 限为有理点，亦可要求 $p((x-2h,x+2h))$ 在同一权窗内。常数允许依赖所有固定数据，尤其是邻域。只缩小所选侧的一只空间窗。另一团无需有任何固定份额集中到 $O(h)$。若两团同时以 $h$ 逼近指定几何的开片，旧稿给的是 $B_X(h)^{-2}$。

证明还能令被积事件位于指定的正长度紧带内部，只须该带的内部含 $r\sqrt{w(1-w)}$。因此若每条实际切线各有一组开数据使 (1) 左边沿列为 $o(B_X(h)^{-1})$，由 t16w [逐条线段 (1)][single] 和[全律选择][choice]（a5fdb40859df、2774200c0ad9）即得完整 C。没有假设滑动量是纯幂。

## 点型截断保留滑动量

沿用正转移稿。底空间为物理空间，$a,b$ 为二零轴动量，$K_*^2=M^2+k^2=2ab$，$Y=i\partial_k$。点 $P=(0,0,y)$ 处磁型为 $\phi_y$。两槽限在固定正紧 $b$ 带，令 $P_L=\mathbf1_{K_*\le L}$ 再交所用 $b$ 带。对 $L\ge1$，
$$
               \|P_L\phi_y P_L\|\lesssim g_X(1/L),
                    \qquad g_X(t)=\sqrt{K_X(t)} .                  \tag{2}
$$
确实在 t16w [点型 (2)–(3)][point]（848ace860b8c）的证明中，先推进到普通能量上端 $O(L)$，再用[磁壳界 (4) 后][shell]（dcfc6e9d1c45）的 $g_X(c/L)$，保留二点值至最后。固定倍率差用[滑动幂 (2)][power]（c839f45bd7e7）。这给 (2)。

取 $\xi,\psi$ 在所用带及 $\operatorname{Dom}K_*$，$0\le\chi\le1$ 光滑，紧支于 $(-1/2,1/2)$，$\chi(0)=1$。令
$$
        L_y=b\int\chi((Y+x-y)/h)\,dp(x).
$$
对正半轴内紧支光滑 $F$，如在某个非空开段 $I_0$ 上
$$
                |\langle\xi,(F(\operatorname{ad}_b)\phi_y)\psi\rangle|
                                \ge c_0>0 ,
$$
则
$$
 \boxed{\quad
     \|\mathbf1_{\{\exists y\in I_0:\ L_y\in U\}}\xi\|^2
                     \gtrsim B_X(h)^{-1}
      \qquad( \operatorname{supp}F\subset U\Subset(0,\infty),\
                                         U\text{ 开}).
        \quad}                                                      \tag{3}
$$
用[正转移 (1)](../infinite/selection.md)把 $F$ 移成作用于 $\xi$ 的 $F(L_y)$，误差 $O(h^{1-\beta})$ 足够。写 $m_y=\|\mathbf1_{L_y\in U}\xi\|$。该稿 (5) 的证明在质量图给
$$
             \|F(L_y)\xi\|+h\|K_* F(L_y)\xi\|\lesssim m_y+h .
$$
故配 $\psi$ 时，两槽在 $K_*\le1/h$ 合为一档，以后各在 $K_*\asymp2^j/h$ 付 $C2^{-j}$，(2) 对一对档只多付 $2^{\beta\max(j,k)}$。于是 $c_0/2\lesssim g_X(h)(m_y+h)$。由 $h g_X(h)\to0$ 得 $m_y\gtrsim g_X(h)^{-1}$。对 $I_0$ 的固定有界子段积分平方，使用 $\int L_y\,dy=hb\int\chi$ 及 $U$ 的正下端即得 (3)。

## 从两个裸点换成一只固定输入

以左端为所选侧。令 $y<Y<z$ 分别在三个小开段 $I,K,J$，取值接近 $0,rw,r$。此处 $Y$ 是外横质心。设 $p$ 的固定光滑截断 $\mathfrak a$ 取值在 $[0,1]$，在该两点概率近旁为一，支在 $\mathcal O$ 的小邻域片内，$\Lambda$ 留在固定正紧段。还要求在 $x_*$ 的某固定邻域内，$p$ 的总质量小于 $m_*+\epsilon$。这里 $\epsilon>0$ 足够小且 $[m_*-3\epsilon,m_*+3\epsilon]\subset U_*$。这些要求都可由有限个光滑有界位置读数及二阶矩的光滑截断实现。事实上弱拓扑和二阶矩生成 $W_2$ 拓扑，局部质量上限可用略大平顶窗的读数保证。把 $I,K,J$ 再收紧，使
$$
    y-Y\ \text{落在上述位置邻域内部及 } I_*,
      \quad t=(Y-y)/(z-y)\ \text{接近 }w,
      \quad \mathfrak a(p_{z-y,t})=1.
$$
取 $u=-J_\ell[H(eM)]/2$，$H$ 为实偶光滑紧支窗的 Fourier 变换，$H(0)=1$。$e>0$ 小到 $u=Z$ 于 $\mathfrak a$ 的支撑及邻域。外波取
$$
            \xi=\gamma(b)i_1(Y)\mathfrak a(p) u,\qquad
                   \eta(y,z)=i_0(y)j(z),                           \tag{4}
$$
其中 $\gamma$ 非负非零光滑，支在一的充分小邻域。三个横窗是上述区间内的实光滑紧支函数。由半圆稿 (3)–(4)、两团管 (2) 及截断，$\xi\in\operatorname{Dom}K_*$。特别不把锐长度截断施加到测试端。

可以选这些窗使
$$
                  \langle\xi,\Psi_\eta\rangle\ne0.                  \tag{5}
$$
确实 $\Psi_\eta$ 在 $b$ 标架的截面是 $\zeta_\eta$。对负阶截面，半圆稿及两团管 (4) 允许将内部 $p$ 的读数替成 $p_{z-y,t}$ 的读数（需要时把剖面按 $Y$ 平移，在紧片作光滑张量展开）。二阶矩采用半圆稿的截断。故左边不变于删去 $\mathfrak a$。由线段配对稿 (1)–(4)，在 $\Lambda$ 留在正紧段的这份配对中可用 $Z$，$i_1$ 所对应的 $G_{i_1}$ 在两端均取零。具体可先保留 $\mathfrak a$，取该稿的 $S_e$，插入 $i_1(Y)-G_{i_1}$，再用截面代值和 (3) 送 $e$ 到零。结果至多差一个非零常数因子即
$$
            \int i_0(y)j(z)i_1(Y)
                      \frac{D_X(z-y,(Y-y)/(z-y))}{z-y}
                                                  \,dy\,dz\,dY .
$$
由逐条线段稿的实解析性，在任意上述开片中有非零子片。取同号子片上的非负窗即可。

在 t16w 内段稿 (2) 取 $\epsilon_{\rm heat}=0$，得
$$
   0\ne\langle C_-\xi,\omega(b)\Xi_j\rangle,\quad
    \Xi_j=\int j(z)\phi_z\Omega\,dz,\quad
    C_-=\int l(v,y)\phi(0,v,y)\,dv\,dy,\quad
    \widehat l_+(s,y)=\vartheta(s)\overline{i_0(y)} .
$$
这里 $\Xi_j$ 配正紧 $b$ 窗后仍只按负阶图读。$\vartheta$ 可支在 $-m_*$ 的任意给定小开邻域内，因为内段稿 (3) 给 $b'-b=b((Y-y)/(Y'-y)-1)$，$Y'$ 保留在 $J$ 的小邻域，$b$ 靠近一。可取实 $\vartheta$。由该稿 (2) 的正负图配对，取一个**固定**充分小的 $s_0>0$，令
$$
       \psi=\omega(b)e^{-s_0 a}\Xi_j,\qquad
       0\ne\langle C_-\xi,\psi\rangle
             =\int i_0(y)\langle\xi,(\vartheta(-\operatorname{ad}_b)
                                                   \phi_y)\psi\rangle\,dy .
                                                                    \tag{6}
$$
这时 $\psi$ 为固定 $\operatorname{Dom}K_*$ 波。最后一式按点型和 Fourier 约定，紧带逼近后用图连续性。由点型弱连续性有 $I_0\subset I$ 满足 (3) 的前提，$F(s)=\vartheta(-s)$。没有要求一条腿的正则化宽度随 $h$ 收缩。

在 (3) 中取得 $U$ 足够靠近 $m_*$，使 $U/b\subset(m_*-\epsilon,m_*+\epsilon)$。一旦 $L_y\in U$，便有以 $x=y-Y$ 为心、半径 $h/2$ 的窗中质量大于 $m_*-\epsilon$。由 $\mathfrak a$ 的支撑，略微移动中心至有理点后，半径 $h$ 和 $2h$ 的窗都在规定的固定邻域内，故质量上限也成立。在 (4) 的范数中积分掉 $b,Y$，内波只用了 $Z$ 的限制，得 (1)。右侧同理，用内段稿的交换端点版。全篇没有将趋近原子当成真实的正谱原子。

[bridge]: ../../20261211-conformal-locality/shellflux/bridge.md
[arc]: ../../20261211-conformal-locality/midpoint/arc.md
[interior]: ../../20261211-conformal-locality/marginal/interior.md
[negative]: ../../20261211-conformal-locality/marginal/negative.md
[point]: ../../20261211-conformal-locality/shellflux/point.md
[shell]: ../../20261211-conformal-locality/stress/separated.md
[single]: ../../20261211-conformal-locality/light/single.md
[choice]: ../../20261211-conformal-locality/light/selection.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
