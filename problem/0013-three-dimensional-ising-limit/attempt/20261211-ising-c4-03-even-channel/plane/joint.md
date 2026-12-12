# 原始磁迹和预测变量的共同切向公式

任取实际磁切线。沿用 [两端分部积分](chain.md) 的 $u=(u_{F_i}),m=(\xi(\phi_j))$，$u_i$ 为固定有界正高度紧支读数的面预测，$\phi_j$ 为光滑紧支实窗。使用 [混合镜奇消去](mixed.md)、[切向真空项](tangent.md)、[一次标记接触](raw.md)、[纯预测公式](pure.md) 与其中的全部候选输入，另用 [两标合并 (4)](../fusion.md)。没有假定某一条切线有伸缩律。

## 公式

用 $v$ 表光滑紧支或仿射二维速度，
$$
     w_v(x,y)=(v(x)-v(y))\cdot(x-y),\qquad
     R(v)=\sum_{a=1}^2\mathcal R_a(v_a).
$$
对 $C_b^3$ 实函数 $\Psi=\Psi(u,m)$，按 [速度稿](velocity.md) 定义 $\mathfrak D_v(\Psi)$，即 $E[\mathscr C(w_v)\Psi]$ 先在大盒内及对角外作光滑截断，随后去掉两种截断。则有
$$
 \boxed{\quad
 \mathfrak D_v(\Psi)
       =-E\sum_i \Psi_{u_i}\,R(v)u_{F_i}
           +E\sum_j\Psi_{m_j}\,\xi(\operatorname{div}(v\phi_j)).
       \quad}                                                       \tag{1}
$$
左侧也等于 [双端式 (1)](chain.md) 中 $f(y)g(z)$ 换成 $w_v(y,z)$ 后的右侧，各项使用该稿已乘 $a_1,a_2$ 的两份随机测度。含 $c_{F_i}$ 的一阶项先在给定积分位置时将它们之和作面平均，所得有号密度乘权后绝对可积。二阶项可先取绝对值求期望。式 (1) 的右侧没有 $q_X$。这是因为两个不同的接触项相消。

若改用全部预测 $\Psi(u,m_h)$，其中 $m_{h,j}=u_{X_h(\phi_j)}$，则
$$
 \boxed{\quad
 \mathfrak D_v(\Psi(u,m))-\mathfrak D_v(\Psi(u,m_h))
   =\tfrac12 q_X(h)\, E\sum_j\Psi_{m_j}(u,m)
                           \xi((\operatorname{div}v)\phi_j)
                      +O_{\Psi,u,m,v}(h^\epsilon).
        \quad}                                                     \tag{2}
$$
$q_X$ 取 [伸缩接触差 (2)](exchange.md)。此处 $h$ 是趋面的高度，与 $\mathscr C$ 的对角截断分开。$m_h$ 先固定时给出的分离壳代表可以依赖 $h$。该式允许非线性函数和混合重叠面窗。它不要求 $q_X$ 本身有极限。

## 双点积分的存在

一阶项按 [混合镜奇消去 (1)](mixed.md)，两端均为预测的二阶项按 [纯预测 (7)](pure.md)。原始磁迹的两端都限于固定紧集，均值核为 [一次标记的精确核 (2)](chain.md) 中 $K_0/2$，乘 $|x-y|^2$ 后可积。在所有固定紧集内，混合项的 $k M_1 M_2$ 均值在两端相距 $d$ 小时至多 $C d^{-3}$，见 [合并稿 (4)](../fusion.md)。此处 $D_y F_i$ 在紧集上有统一上界。

对混合项的无穷远，再让 $y$ 留在面窗支撑内，$z$ 水平距离 $L\gg1$。对有限宽度 $h,l\ll1$，需上盖
$$
     d_1(h)d_2(l) E[
           \Gamma_\xi(B_h^y,B_l^z)|\Gamma_\xi(B_l^z,F_i)|].
$$
在 $y$ 侧取至固定小半径的振幅 $U$，在 $z$ 侧取至 $c L$ 的振幅 $V$。两者可由互隔区域读取。第一份协方差至多 $C U L^{-p} V$，先从 $y$ 的小片传到半宽 $c L$ 的壁，再在 $z$ 处作预测。第二份至多 $C V L^{-p}$，最后因子来自 $F_i$ 侧壁臂。由 $E U\lesssim h/g(h), E V^2\lesssim(l/L)^3$ 与相对混合，得到 $C L^{-3-2p}$，乘 $L^2$ 及面积仍可和。以上先在原格上比较，再传到固定正尺度的切线表达，如 [两端稿 (3)](chain.md) 及 [纯预测稿 (7)](pure.md)。去掉截断证明了 (1) 左侧的存在性。

## 第一变量仿射的整体消去

令 $U(q,t)=E[T(q,t)\mid\xi]$，$I_t(q,g)=E[\Psi L_g U(q,t)]$。此处 $\Psi$ 包含原始磁窗，不能把 $L_g$ 直接移到 $\Psi$ 上。对 $g$ 光滑紧支，真空权为一或 $x_a$ 时，仍有
$$
                           I_t(1,g)=I_t(x_a,g)=0 .                 \tag{3}
$$
这里先固定 $t>0$ 取大截断。给出需要的二次空间尾界。设 $q_L$ 支在 $L$ 的固定倍率环带，
$\|q_L\|_\infty+L\|\nabla q_L\|_\infty\le C L^b$，$b=0,1$。有
$$
            \|L_g U(q_L,t)\|_2\le C_g L^{b-1-p},
                                        \qquad L\gg 1+t .          \tag{4}
$$
确实在 [双通量 (4)](pair.md) 的偶块估计中，距离为 $L$，一组只覆盖单位区域，另一组覆盖 $O(L^2)$ 的面积。两组格宽分别为 $s,\tau$，$s\le c$、$\tau\le c L$。固定一对格后，另两格的求和仍只付常数，第一对只有 $O(s^{-2}(L/\tau)^2)$ 种选择。按高度 $s,\tau$ 作水平积分，任意两个分量的单格上界分别为 $C/s,C L^b/\tau$，因此该两层条件协方差二次范数至多
$$
                        C s^{p-2}\tau^{p-2} L^{b+1-2p}.
$$
先在 $s$ 为小固定数、$\tau$ 为 $L$ 的小固定倍处计算，再如 [双通量 (6)](pair.md) 由守恒在矩形上积分。$g$ 的导数只付常数，$q_L$ 的导数另付 $L^{-1}$，而 $\int_0^{cL}\tau^{p-2}d\tau\lesssim L^{p-1}$。得 (4)。实际使用 $p=1+\kappa$，$0<\kappa<\alpha-1/2$ 可取小。由此两枚仿射截断都有二次强极限。它们与每个正高度有界紧支预测的配对为零，按 ising-c4-05 [仿射消去证明](../../20261211-ising-c4-05/energy/trace.md)。这些预测稠密，故极限为零，得 (3)。

## 真空配对的两个对角项

先取 $v$ 紧支。由 [单端混合分部积分 (1)](../boundary.md)，固定正高度 $t$ 时，
$$
 \begin{split}
 I_t(q,g)
  ={}&\lim_{h\downarrow0}d_2(h)\int g(y) E\left[
       \Gamma_\xi(B_h^y,T(q,t))
                  \sum_i\Psi_{u_i}\Gamma_\xi(B_h^y,F_i)\right]d^2y\\
   &+\lim_{h\downarrow0}d_1(h)\int g(y) E\left[
       \Gamma_\xi(B_h^y,T(q,t))
                  \sum_j\Psi_{m_j}\phi_j(y)\right]d^2y .
 \end{split}                                                        \tag{5}
$$
两项都先在给定 $t$ 的紧支权上计算，可用固定高度壳代表、一致上界和 [双端稿](chain.md) 的有限和逼近延拓到光滑两点权 $W(x,y)$。远端按 [纯预测稿 (8)–(9)](pure.md)，第一行的一切尾界仅用 $\Psi_{u_i}$ 有界。第二行只有 $x$ 可在远距 $L$ 环带，$q$ 的尺度范数至多 $C L$。按 [一次接触 (2)–(3)](raw.md) 中带权 Cauchy 的同一证明，在 $L$ 的单位下取权为振幅 $U$ 给出
$$
             d_1(h)E|\Gamma_\xi(B_h^y,T(q,t))|
                   \le C\,g(L)/L .
$$
具体地，$U$ 为 $B_h^y$ 到半径 $cL$ 的振幅，均值至多 $C(h/L)g(L)/g(h)$。在 $L$ 单位，归一化面权上界为常数，故 $U$ 倾斜下另一因子的二次范数有常数上盖。两端乘回即得以上可和远尾。

现在取 $W=w_v$，先把对角附近宽度 $\varepsilon$ 内的部分分开。固定 $\varepsilon>0$ 时，外部部分按 [双通量 (1)–(2)](pair.md) 及光滑张量逼近，令 $t\downarrow0$ 给出负的 $\mathscr C$ 截断配对。对角附近的第一行由 [混合消去 (2)](mixed.md) 逐二幂距离档求和，费用至多 $C\varepsilon^\eta$，$|x-y|\le2t$ 合并成一枚高度有间隙的项。第二行恰是 [一次标记的对角项 (1)](raw.md) 取 $\Phi=\Psi_{m_j}$，故
$$
 \lim_{t\downarrow0}\left[
        I_t(w_v)-\tfrac12 q_X(t)E\sum_j
                   \Psi_{m_j}\xi((\operatorname{div}v)\phi_j)\right]
                     =-\mathfrak D_v(\Psi).                         \tag{6}
$$
严格说，先固定 $\varepsilon$ 时与外部截断的误差按 $t\downarrow0$ 取上极限，再送 $\varepsilon\downarrow0$，就得到所示通常极限。

另一方面，按 (3) 以及 [纯预测稿 (11)](pure.md) 在真空插入本身作刚体运动，不用给 $\Psi$ 求平移导数，得到
$$
                I_t(w_v)
        = -2 E[\mathcal T_t(v)\Psi]+t E[U(\operatorname{div}v,t)\Psi] .
$$
最后一项由 [质量谱](../../20261211-conformal-locality/choice/comparison/mass.md) 的至多对数方差上盖趋零。代入 [切向真空项 (1)](tangent.md)，则 $I_t(w_v)$ 中还出现正号的 $\tfrac12 q_X(t) E\sum_j\Psi_{m_j}\xi((\operatorname{div}v)\phi_j)$，正好被 (6) 的减项消去，得到 (1)。仿射 $v$ 取大截断再用 $|w_v|\lesssim |x-y|^2$ 的可积上盖；右侧按 [仿射通量尾界](../../20261211-conformal-locality/choice/comparison/flux.md) 收敛，原始窗的支撑上速度与导数最终不再改变。

## 接近原始磁迹

对固定 $h>0$，$\Psi(u,m_h)$ 用 [纯预测公式 (1)](pure.md)，全部磁预测可在固定正高度作有界壳替换。由 [单磁二次展开 (1)](strong.md) 及 $m_{h,j}-m_j=O_{L^2}(h^{1-\beta})$，一阶偏导的变化在二次中有正幂上盖。原来 $u$ 坐标所乘 $R(v)u_i$ 均为固定二次函数。$m_h$ 坐标所乘通量二次范数一致有界，且其主项多出 $q_X(h)$ 乘局部散度的一半。与 (1) 相减即得 (2)。本页未排除这一主项。特别地，面坐标变换自身产生的密度权和为整体换单位而附加的磁场倍数仍须分别记录。
