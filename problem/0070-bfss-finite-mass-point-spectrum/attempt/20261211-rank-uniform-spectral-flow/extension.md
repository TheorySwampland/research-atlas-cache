# 有序区域中按有限传播作图延拓

此处解决[全图域递推](graph.md) 的一个主要损失。若直接给每层截断求两次导数，产生的总秩多项式会乘上下层常数。以下改变提取后的延拓方法。作用于下一层的列，只按**离开当前测试区的距离**付二阶图代价；所有总秩多项式都进入不再递推的误差。采用本次跨秩复核中得到的双重截断与有限传播构造。

## 局部命题

取 $N$ 阶有序二分，剥出的较小块秩为 $1\le k\le N/2$。沿某一有向轴 $e$，将 $X_e$ 的本征值降序排列，令 $s_k$ 是第 $k$ 条相邻隙。设 $a$ 为光滑实规范不变乘子，满足
\[
 \begin{gathered}
 |a|\le1,\qquad \|D a\|\le 1/R,\qquad
             \|D^2 a\|_{\rm op}\le 1/R^2,\\
 \operatorname{supp} a\subset
    \{R/2\le r\le 2R,\quad s_k\ge 4d\},\qquad
 d=c R/(1+k)^2 .
 \tag{1}
 \end{gathered}
\]
$c$ 是固定的小绝对常数。$D$ 表示实微分，二阶只取 Euclidean 算符范数，不取迹范数。取 $R\ge(CN)^C$，$P_N$ 仍表示可增大的 $C N^C$。给定原物理算符域输入 $u$，以 $\mathcal U_R=\{R/8<r<8R\}$ 定义
\[
 m_u=\|\mathbf1_{\mathcal U_R}u\|,\quad
 l_u=\|\mathbf1_{\mathcal U_R}Q_1 u\|,\quad
 b_u=l_u+R^{-1}m_u,\qquad
 D_u=\|\mathbf1_{\mathcal U_R}h_N u\|+R^{-1} b_u .
\]
$Q_1$ 是任一固定实单位超荷。允许将放宽壳再改大固定倍数。下文把 $D_u$ 与微分符号 $D$ 区分。对 $v$ 同样定义。令 $a_0(y)=a(y+0)$ 为在慢块对角空间的限制，采用上、下两块的固定标号。若慢变量**不满足此标号的有序条件**，置 $a_0=0$。因有隙缓冲，这给出完整平直慢空间上的光滑函数。

有真二分产品算符域列 $z_u,z_v$，支撑在 $|y|\le8R$，使得
\[
 \boxed{\begin{aligned}
 \|z_u\|&\le C m_u,\qquad \|h_s z_u\|\le C(1+k)^4 D_u,\\
 |\mathfrak m_\alpha[u,a v]
       -\mathfrak m_\alpha^s[z_u,a_0 z_v]|
   &\le P_N\big(D_u m_v+m_u D_v+l_u l_v+
                     R^{-1}(l_u m_v+m_u l_v)\big).
 \end{aligned}} \tag{2}
\]
$z_v$ 有同一上界。平方图费用第一行的 $C$ **与总秩无关**。$P_N$ 只在第二行出现。乘子不必非负。若 (1) 的三项大小上界统一乘 $K$，则第二行右侧乘 $K$；第一行不变。

## 一阶转移需要的范围

用[一个有序胞](cell.md)、[精细线性误差](linear.md) 的 $F u=J^*U$，其中 $U$ 是在 $s_k>d$ 内作平直半密度变换的波函数。切片线性于其输入。我们将用比 (1) 稍大的支撑，$R/4\le r\le 6R,\ s_k\ge 2d$。$d$ 可能小于那些证明的 $R/(C_0 N^{3/2})$，但只改变秩多项式。逐项核对如下。缺失动量的系数只含间隙逆，快隙只用间隙及其与 $R$ 的比值，[线性消失](linear.md#线性消失引理) 所需的邻域也只用 $R/d$ 的多项式。选择相位参考点时，二分的标量中心差取 $3d$，总半径至多 $3\sqrt{k}\,d\le C R$。所以在增大 $P_N$ 及起始半径的绝对幂次后，无须改变 (1) 的 $d$。

取光滑实标量 $\zeta$，为径向开关与有序谱隙开关的积。在 $R/3\le r\le 4R,\ s_k\ge 3d$ 为一，支撑在上段放宽胞内。其至多三阶导数为 $P_N R^{-j}$。例如可先用 Lipschitz 的有序隙开关，在与两端保持固定倍数 $d$ 裕量后按[光滑分区](power.md#光滑分区) 作径向卷积，注意 $s_k$ 的平滑只用 $X_e$。记
\[
 U_0=\zeta u,\qquad V_0=\zeta v,\qquad
 f_u=F U_0,\quad f_v=F V_0,\qquad h=h_N .
\]
本节 $U_0,V_0$ 在原物理空间中。由[截断图界 (1)](jet.md#结论) 有
\[
 \|U_0\|\le m_u,\quad \|h^{1/2}U_0\|\le P_N b_u,
 \quad\|hU_0\|\le P_N D_u . \tag{3}
\]
同时 $\|F(\zeta h u)\|\le D_u$，没有 $P_N$。对 $Q=Q_\alpha$ 和相应产品 $Q_s$，记 $E=Q_s F-F Q$。由[线性误差 (1)](linear.md#结论)，
\[
 \|E U_0\|\le P_N R^{-3/2} b_u,\qquad
 \|E Q U_0\|\le P_N R^{-3/2} D_u . \tag{4}
\]
第二式仅需 $Q U_0$ 在形式域及其支撑不扩大。故在产品图对偶中，
\[
 h_s f_u=F(\zeta h u)+F[h,\zeta]u+ E Q U_0+Q_s E U_0 . \tag{5}
\]
不把最后一项假定为平方可积。

## 用有限传播隔开二阶截断代价

取偶实 Schwartz 函数 $\varphi$，$\varphi(0)=1$，其傅里叶变换支撑在 $[-1,1]$。置 $\psi(x)=(1-\varphi(x))/x^2$，在零点填光滑值。$\psi,x\psi,x^2\psi$ 均有界，且 $\psi$ 也有支撑于 $[-1,1]$ 的傅里叶变换，可由 $(1-\cos(ax))/x^2=\int_0^a(a-s)\cos(sx)\,ds$（$a\ge0$）直接得出。$Q_s$ 的传播速度至多 $1/\sqrt2$，用随时间平移的 Lipschitz 距离开关和 $[Q_s,\chi]$ 的点态范数证明即可。产品的内部势与标量开关对易，实际所用支撑均在完整乘积变量 $y$ 中。可在环境空间对群不变集合取距离，也可先作紧群平均。$Q_s$ 为闭自伴产品超荷。

$m_u=0$ 时取 $z_u=0$。否则令
\[
 T=T_u=c_1\min\{d,\sqrt{m_u/D_u}\},\qquad
 z_u=\varphi(TQ_s)f_u+T^2\psi(TQ_s) F(\zeta h u) . \tag{6}
\]
$c_1$ 固定足够小。$D_u\ge m_u/R^2$，故 $T>0$。由谱演算
\[
 \|z_u\|\le C m_u,\qquad
 \|h_s z_u\|\le C(T^{-2} m_u+D_u)\le C(1+k)^4 D_u .
\]
支撑在 $|y|\le8R$，因 $F$ 在慢变量上不扩大支撑，$T\le c_1d$。取 $v$ 自己的 $T_v$，不要求二者相同。$z_u$ 不需要作为 $u$ 的线性函数。

将 (5) 应用于 $T^2\psi(TQ_s)$，得
\[
 f_u-z_u=T^2\psi(TQ_s)\big(F[h,\zeta]u+E Q U_0\big)
            +T^2 Q_s\psi(TQ_s) E U_0 . \tag{7}
\]
这里等式在产品形式域内成立。特别 $T^2 Q_s\psi(TQ_s)$ 将 $L^2$ 映入形式域。

下面只需在 $a_0$ 的支撑及其一个开邻域上使用 (7)。$[h,\zeta]u$ 的隙过渡部分满足 $s_k\le3d$，提取后 $X_e$ 没有快分量，慢隙也至多为 $3d$。与 (1) 中 $a_0$ 的支撑距离至少 $d/2$，因为隙的 Lipschitz 常数至多二。内径向过渡部分满足 $|y|\le R/3$，也与支撑分离。外径向过渡部分 $r\ge4R$：其中 $|y|\ge3R$ 时同样分离，其余有 $|z|\ge\sqrt7 R$，这里 $z$ 为快坐标。分离部分对 (7) 在该邻域上全无贡献。余下的快尾部分提取范数至多
\[
 P_N R^{-3}D_u .
\]
这是因为 $[h,\zeta]u$ 本身范数至多 $P_N D_u$，且逐慢变量 $\|\mathbf1_{\{|z|\ge\sqrt7 R\}}J\|\le P_N R^{-3}$，由[快列的二次矩范数](cell.md#快核行与对角项) $\||z|^2J\|\le P_N/R$ 即得。只在 $L^2$ 源中作可测分区，不对其指标函数微分。

因此存在全局产品形式域向量 $e_u$，在 $a_0$ 的支撑邻域上等于 $f_u-z_u$，满足
\[
 \begin{aligned}
 \|e_u\| &\le P_N R^{-3/2}(T^2D_u+T b_u)\le P_N R^{-3/2} m_u,\\
 \|Q_s e_u\| &\le P_N R^{-3/2}(T D_u+b_u)
          \le P_N R^{-3/2}\big(\sqrt{m_uD_u}+b_u\big).
 \end{aligned} \tag{8}
\]
这里局部 $l_u$ 可由放宽一次的壳层能量估计控制。具体地，对支撑在 $\mathcal U_R$ 内的壳开关 $\theta$、$|\nabla\theta|\le C/R$，
\[
 \|h^{1/2}(\theta u)\|^2=
  \operatorname{Re}\langle\theta u,\theta h u\rangle+
     \tfrac12\||\nabla\theta|u\|^2
   \le C m_u D_u .
\]
因此 (3)、(4)、(8) 右侧的 $b_u$ 在使用时可同时换为 $\min(b_u,C\sqrt{m_u D_u})$，先取 $\theta$ 在 $\zeta$ 的支撑邻域为一。这一步不要求整个放宽壳的 $l_u$ 由同一壳内部的局部能量控制。

## 乘子的传递

先证
\[
 \left|\mathfrak m_\alpha[U_0,a V_0]
               -\mathfrak m_\alpha^s[f_u,a_0 f_v]\right|
      \le P_N(D_u m_v+m_u D_v). \tag{9}
\]
整个估计只需 (1) 的大小及前两阶导数。在所用有序切片内 $a=a(y+z)$。由各块标量环面的不变性，在 $z=0$ 处对快方向的一阶导数为零，于是
\[
 |a(y+z)-a_0(y)|\le C |z|^2/R^2 . \tag{10}
\]
这里 $y$ 在选定有序胞内时 $a_0(y)=a(y)$，无须假定 $y+z$ 在 (1) 的支撑内。记 $\widetilde a$ 为 $a_0(y)$ 提回物理胞。环境单位变化在体坐标中给出的 $\dot y,\dot z$ 有 $P_N$ 界，由[有序切片](slice.md#分解和局部量) 的缺失动量公式或 (5) 的坐标版本直接得到。对 $a(y+z)-a_0(y)$ 的慢导数用一次中值定理，对快导数用快一阶项在零点消失，因此
\[
 |\nabla_x(a-\widetilde a)|\le P_N |z|/R^2,\qquad
 |\nabla_x\widetilde a|\le P_N/R .
\]
只需在 $\zeta$ 的支撑邻域定义这些量。

置 $v'=(a-\widetilde a)V_0$。由[胞估计 (6)](cell.md#不截去任何快坐标)、(3)、$|z|\le 6R$ 和乘积公式，
\[
 \begin{aligned}
 \|v'\|&\le P_N R^{-1}\||z|V_0\|
       \le P_N(R^{-2}b_v+R^{-3/2}m_v),\\
 \|h^{1/2}v'\|&\le P_N\left(
          R^{-1}\||z|Q_1 V_0\|+R^{-2}\||z|V_0\|\right)
       \le P_N(R^{-2} D_v+R^{-3/2} b_v) .
 \end{aligned}
\]
第二行将同一胞估计用于 $Q_1 V_0$，其超荷图项为 $\|h V_0\|$。用[粗自旋形式界](spin.md) 比较 $a$ 和 $\widetilde a$，由 $b_u\le C\sqrt{m_u D_u}$ 的局部替换及 $R\ge1$，代价至多为 (9) 右侧。例如 $R^{-2} b_u b_v$ 用两侧的局部替换，$R^{-3/2}b_u m_v$ 用 $b_u\le R D_u$。

再比较 $U_0,\widetilde a V_0$ 与 $f_u,a_0 f_v$。可用[精细转移 (2)](linear.md#结论) 之前的未截断自旋比较，注意 $h(\widetilde a V_0)$ 的估计若直接套用三阶截断会涉及额外导数。以下给出仅用两阶的论证。对 $Q_\beta$ 在左侧的一项 $\langle Q_\beta U_0,S_{ij}\widetilde a V_0\rangle$，用 (7) 的快补界（指[胞估计 (7)](cell.md#不截去任何快坐标)）作用于 $Q_\beta U_0$ 和 $V_0$，分别付 $P_N R^{-1/2}D_u m_v$ 和 $P_N R^{-1/2} b_u b_v$。慢标量与快投影对易。若 $Q_\beta$ 在右侧，先展开为 $\widetilde a Q_\beta V_0+[Q_\beta,\widetilde a] V_0$。第一项同理。第二项可通过超荷差 (4) 在投影核内比较，核外需注意左侧自旋能把快线映出。

具体地，$[Q_\beta,\widetilde a]$ 在平直切片中等于 $[Q_\beta^s,a_0]$ 加含一个快费米子的项，后者逐点至多 $P_N |z|/R^2$，由[精确式 (5)](cell.md#不截去任何快坐标) 的慢导数系数得到。故该项在 $V_0$ 上的范数至多 $P_N(R^{-3}b_v+R^{-5/2}m_v)$。前者与快线及快投影对易，范数至多 $C/R$。因此可将快补放在 $U_0,V_0$ 上，代价仍在 (9) 内。快自旋标量作用在快线上的贡献用[线性误差 (4)](linear.md#用于选定线)，得 $P_N(R^{-2} b_u+R^{-3/2}m_u)$ 乘相应右侧超荷列的范数，或交换两侧。再由 (4) 把 $FQ_\beta U_0,FQ_\beta V_0$ 换成 $Q_\beta^s f_u,Q_\beta^s f_v$，得到自旋比较。普通内积同理。应用[自旋恒等式](spin.md#直接恒等式) 即证 (9)。所有带 $b_u b_v$ 的项都可用两侧局部替换后吸收。

最后，由局部性可将 $\mathfrak m_\alpha^s[f_u,a_0 f_v]$ 写成 $\mathfrak m_\alpha^s[z_u+e_u,a_0(z_v+e_v)]$。这一步可先在紧支撑慢变量中用乘子形式，因为 $a_0$ 支撑在 $|y|\le2R$。由 (6) 的图范数和非负性，
\[
 \|h_s^{1/2} z_u\|\le C(1+k)^2\sqrt{m_u D_u}.
\]
使用[粗自旋形式界](spin.md) 和 (8)，将 $e$ 的所有项估计在 $P_N(D_u m_v+m_u D_v)$ 内。若 $a_0$ 上有梯度项，额外付 $C/R$ 乘列范数，由 $D_v\ge m_v/R^2$ 足够支付。$\zeta=1$ 在 $a$ 的支撑上，故 (9) 左端第一项即所需原式。这完成 (2)，实际可去掉第二行右边另列的 $l_u l_v$ 和两个一阶项。

取极限时可先用较宽的物理壳截断，再作核心逼近。特别地，(5) 在乘谱函数以前只按 $D(Q_s)$ 的对偶空间解释，(7) 中有传播要求的部分都来自 $L^2$ 源，故未把传播结论施加给带边界分布。
