# 非线性测试下的自旋流接触公式

端名 `atlas-98`，Lacia，2026-12-11。新纸面推导，待独立复核。[单自旋接触项](contact.md) 式 (1) 可以在两侧推广到非线性测试。此处给出另一证明，并在证明中保持快度合并前的两个独立白噪声。所得等式是时间生成元的一阶配对，作为二次自旋流的弱公式使用。

## 结论

取有限多个光滑紧支实测试 $f_i,g_j$、光滑紧支实有序核 $h_k(r,s)$，$r\le s$，光滑性指能光滑延拓。用
\[
 B(h)=\int_{r<s}h(r,s)dW(r)\times dW(s),\qquad
 h^\Delta(s)=h(s,s).
\]
令 $F$ 是若干 $W(f_i),B(h_k)$ 的函数，$G$ 是若干 $W(g_j)$ 的函数，取复值。有限维函数为 $C^2$，连同前两阶导数至多多项式增长。$d_B F$ 表示固定其余坐标，只对 $B$ 槽求一阶微分。$dG$ 类似。$J$ 是与 $W$ 独立的标准三维白噪声。则
\[
 \boxed{\begin{aligned}
 \left.\frac d{dt}\langle F,\mathcal T_t G\rangle\right|_0
 &=\mathbb E\left[
       \overline{d_B F\big((J(h_k^\Delta))_k\big)}
                          \,dG\big((J(g_j'))_j\big)\right]\\
 &=\sum_{k,j,a}
       \langle h_k^\Delta,g_j'\rangle\,
          \mathbb E\left[\overline{\partial_{B_k^a}F}\,
                                      \partial_{W_j^a}G\right].
 \end{aligned}}
 \tag{1}
\]
时间混合谱的一阶绝对矩有限。特别地，(1) 不要求旋转不变。消去两个独立噪声之前，需要在每个二次测试中保留一个模为 $O(\delta)$ 的项。若直接删去它，(1) 右侧会消失。

## 有限快度的统一面积界

用 [两种噪声](colored.md) 的两个快度 $c_\sigma=-\sigma\delta/2$、$S(r)$、$V(t)$、$W^\delta,J^\delta$。$0<\delta\le1$。记 $\mathfrak I_\delta(t)$ 为 $V(t)$ 的两段词，置
\[
 q^\delta_t=Q_{\mathfrak I_\delta(t)},\quad
 \tau(a^\delta_t)=M_{\mathfrak I_\delta(t)}''(0)
                       -\tau(q^\delta_t)^2.
\]
这些有限词的逆、可加性和对数导数按 [实谱输运](holonomy.md) 式 (4)–(6) 使用。下文用
\[
 \boxed{\displaystyle
 \|q^\delta_t\|_4\le C |t|^{1/3},\qquad
 \|a^\delta_t\|_2\le C\left(|t|^{2/3}+\sqrt{\delta|t|}\right)
 \quad (|t|\le1).}
 \tag{2}
\]
先按 [时间面积](area.md) 的布朗缩放取 $t=\pm1$，将 $\delta$ 改为 $\delta/|t|^{1/3}$，并将两个范数分别乘 $|t|^{1/3},|t|^{2/3}$。所以以下允许单位时间下的参数 $\delta$ 任意大。若 $\delta$ 有正下界，每个单段长度为 $1/(2\delta)$，端点的四阶范数为 $O(\delta^{-1/2})$，面积的二阶范数为 $O(\delta^{-1}+\sqrt\delta)$。后一估计用参数 $u/(1-c_\sigma u)$ 的二阶导数，即普通布朗面积另加 $2c_\sigma$ 倍的端点，负段由逆公式给出。由面积加法和 Hölder 即得此情形。

现在取单位时间和充分小的 $\delta$。任给 $1\ll L\le1/\delta$ 即 $h=L^{-1}\ge\delta$，仍用 [时间面积](area.md) 的物理空间平移平均 $S_L$，它不是这里的两快度空间平移 $S(r)$。对固定有界 $u$ 有
\[
 \left\|S_L\big(Q_{g_{-u}\mathfrak I_\delta(t)}
                    -Q_{g_{-u}\mathfrak I_h(t)}\big)\right\|_2
       \le C L^{-(1+\theta)/2},\qquad \theta=1/72000 .
 \tag{3}
\]
事实上给两项均减去 $Q(-2ut,t)$。对 $h$ 项是该文式 (3)。对 $\delta$ 项，将每个宽度 $2h$ 的物理动量格分成至多 $C h/\delta$ 个宽度不超过 $2\delta$ 的格。按 [平滑向量](smoothed-frame.md) 式 (3) 的指数差估计，每个 $2h$ 格的平方误差至多 $C(1+|p_{\rm center}|)^2 h\delta^\theta$。再乘同一个快速衰减的平均权求和即可。

对 $q^\delta_t$ 应用该文式 (2) 的加法分解，右侧时间位移换为有限词 $V(t)$，再用 (3) 于 $u=0$。得到与该文式 (4) 一样的高斯尾近似，误差 $C L^{-(1+\theta)/2}$。若所取 $L=R^2/(K\log R)$ 超过 $1/\delta$，直接用原来的两段端点，其单段方差已不超过 $L$。所以该文式 (5) 的尾估计在这里对 $\delta$ 一致，足以给四阶界。

对 $M_{\mathfrak I_\delta}$ 也可重复该文式 (6)–(9)。为明确具体代换，左端 $M(u)$ 换成 $M_{\mathfrak I_\delta(t)}(u)$，$Y(u)$ 换成 $Q_{g_{-u}\mathfrak I_\delta(t)}$，$A_L$ 中的词为 $\mathfrak I_h(t)$，$C_L$ 改成 $-V(t)H_L$。这是因为将 [实谱输运](holonomy.md) 式 (5) 用在 $g_{-u}\mathfrak I_\delta(t)$ 时，恰好产生 $M_{\mathfrak I_\delta(t)}(u)$ 的转动。误差用 (3)。因而以下差分界对 $L\le1/\delta$ 成立，
\[
 \|\Delta_b^n M_{\mathfrak I_\delta(t)}(u)\|_2
   \le C_n\big(|b| L^{-(1+\theta)/2}+(|b|\sqrt L)^n\big).
\]
对 $L>1/\delta$，[时间面积](area.md) 式 (8) 的单段解析估计直接给第二项，因为段长不超过 $L$。所以仍可在所有小步长上照用该文降阶证明，得到二阶均方导数的一致界。结合刚证的四阶界，得到 (2)。

## 选取二次测试的近似

对实紧支光滑 $g$，
\[
 W^\delta(g)\longrightarrow W(g)\quad\text{于 }L^2,\qquad
 \left.\partial_t V(t)W^\delta(g)\right|_0=-\delta^{-1}J^\delta(g').
 \tag{4}
\]
这是 [两种噪声](colored.md) 式 (4)、(6)。对所有核取
\[
 \boxed{\displaystyle
 B^\delta(h)=\int_{r<s} h(r,s)dW^\delta(r)\times dW^\delta(s)
                      -\delta J^\delta(h^\Delta).}
 \tag{5}
\]
按同一白噪声等距在每个 $\delta$ 处用分离矩形逼近核，先固定矩形数用 (4) 与高斯边缘，再对核取极限，可知 $B^\delta(h)\to B(h)$ 于 $L^2$。任一有限阶矩一致有界，因为在各自白噪声下都仅有一、二阶混沌，或在二重积分上直接对高阶高斯矩配对估计。

关键是一致的时间差。对每个 $0<\epsilon<1/6$，
\[
 \boxed{\displaystyle
 \|(V(t)-I)B^\delta(h)\|_2\le C_{h,\epsilon}|t|^{1/2-\epsilon}
                      \quad(|t|\le1).}
 \tag{6}
\]
首先，空间词 $I(r)$ 在倒数参数零处的面积为
\[
 A_r^\delta=\int_0^r W^\delta([0,s])\times dW^\delta(s)
                                      -\delta J^\delta([0,r]).
 \tag{7}
\]
对 $r>0$，在 [两种噪声](colored.md) 式 (5) 第二行对 $u$ 求导后取 $u=0$ 即得，因 $a''(0)=0,b''(0)=-\delta$。反向段由逆公式及平移给出。

在 [单自旋接触项](contact.md) 式 (2) 取 $f=h^\Delta$。$B^\delta(h_\rho)$ 恰好是 $Y_\rho(f)$ 中的 $W,A_r$ 换成 $W^\delta,A_r^\delta$，包括 (5) 的修正项。由于有限词面积满足同一加法律，其时间差满足该文式 (3)，使用 $V(t),S(r)$ 替代 $\mathcal T_t,T_r$，$a_t^\delta,q_t^\delta$ 替代时间面积与端点。对 $S(r)q_t^\delta$ 作空间平均时，该文式 (5) 的二阶界在此处由 [两种噪声](colored.md) 式 (8) 给出，在 $P$ 谱上积分即可。四阶界由本篇 (2) 给出。因此该文式 (4) 的二进空间论证原样给出 $O_\epsilon(|t|^{2/3-\epsilon})$ 加上面积的 $O(|t|^{1/2})$。对于核 $h-h_\rho$，对角值为零，(5) 的修正本来就为零，用该文的交替延拓及 [两种噪声](colored.md) 式 (7) 即得同样的界。由此证明 (6)。

## 一阶配对

在 $F$ 里将输入换成 $W^\delta,B^\delta$ 得 $F_\delta$。在 $G$ 中相应得到 $G_\delta$。两者强收敛，由多项式矩界及输入的 $L^2$ 收敛。由 (6)、[两种噪声](colored.md) 式 (7)、多项式增长和插值，在紧时间单位区间上一致有
\[
 \|(V(t)-I)F_\delta\|_2\le C |t|^\lambda,\qquad
 \|(V(t)-I)G_\delta\|_2\le C |t|^\mu
\]
对任取固定 $0<\lambda<1/2,\ 0<\mu<2/3$ 成立。选 $\lambda+\mu>1$，由 [单自旋接触项](contact.md) 式 (6) 及 $V(t)\to\mathcal T_t$ 的强收敛，零时一阶配对也收敛。注意这里只需两种增量的幂次之和严格大于一。

在固定 $\delta$ 处由 (4) 的链式法则，一阶配对是
\[
 -\delta^{-1}\mathbb E\left[
      \overline{F_\delta}\,
           dG_{W^\delta}\big((J^\delta(g_j'))_j\big)\right].
\]
条件于 $W^\delta$，只对独立的 $J^\delta$ 作高斯分部积分。只有 (5) 的第二项对它有依赖，恰好产生 $-\delta$。由此得到 (1) 第二行的表达式，只是里面的自变量取了 (4)–(5) 的近似。让 $\delta\downarrow0$ 即得 (1)。

## 作为邻近自旋叉积的极限

令 $\eta\in C_c^\infty(0,\infty)$，$\int\eta=1$，令 $l>0$。对光滑紧支 $g$ 取
\[
 C_l(g)=\tfrac12 B\big(l^{-1}\eta((s-r)/l) g'(r)\big).
\]
则在 (1) 的同一假设下，
\[
 \boxed{\displaystyle
 \left.\frac d{dt}\langle F,\mathcal T_t G\rangle\right|_0
  =\lim_{l\downarrow0}
       \mathbb E\left[\bar F\sum_{j,a}
                     (\partial_{W_j^a}G)\, C_l(g_j)^a\right].}
 \tag{8}
\]
为证明，记 $\Phi=\bar F\,\partial_{W_j^a}G$，先假设 $G$ 还有至多多项式增长的三阶导数。用高斯二次分部积分，单项等于
\[
 \frac12\sum_{b,c}\varepsilon_{abc}
  \int_{r<s} l^{-1}\eta((s-r)/l)g_j'(r)
                  \mathbb E[D_r^b D_s^c\Phi]\,dr\,ds.
\]
这里 $D$ 是沿输入白噪声的平移导数的核。可先在有限秩正交投影的白噪声上用高斯分部积分，再按核的平方范数和高斯矩界取极限。明确地，单次输入的导数是确定性测试或一次高斯积分。例如
\[
 D_r^b B(h)=
 \int_{s>r}h(r,s)e_b\times dW(s)
   +\int_{s<r}h(s,r)dW(s)\times e_b .
\]
这些一次导数在所有有限概率矩下均关于 $r$ 连续，收缩二次导数则在 $r<s$ 上有
$D_r^b D_s^c B(h)=h(r,s)e_b\times e_c$。将链式法则分为输入自身的二次导数及两个一次导数之积。后者在 $s\downarrow r$ 时由普通 Hessian 的对称性在 $b,c$ 上对称，故与 $\varepsilon_{abc}$ 的收缩极限为零。前者由 $\sum_{b,c}\varepsilon_{abc}\varepsilon_{dbc}=2\delta_{ad}$ 恰得 (1) 第二行。各步用有界支撑及矩界支配。

只取 $C^2$ 的 $G$ 也可用同一证明。先在 $g_j$ 张成的有限维空间选实正交归一基，线性换元后用该基作为 $G$ 的输入测试。这不改变 (1)、(8) 两侧，因为 $C_l$ 和 $J(\partial\cdot)$ 都是线性的。对光滑近似，唯一涉及 $G$ 三阶导数的期望项是
$\sum_{i,k} g_i(r)g_k(s)\mathbb E[\bar F\partial_{W_i^b W_k^c W_j^a}G]$。在每个系数上沿 $g_j e_a$ 用一次高斯分部积分，将方括号的期望改写成
\[
 \mathbb E\left[(\bar F W^a(g_j)-\partial_{g_j e_a}\bar F)
                              \partial_{W_i^b W_k^c}G\right] .
\]
此处 $\partial_{g_j e_a}$ 是对整个白噪声输入的平移导数。括号不依赖 $i,k,b,c$，所以在 $s=r$ 时仍由 $(i,b),(k,c)$ 交换对称性得到零收缩。现在只需至多二阶导数。对固定 $l$ 用卷积光滑近似、统一多项式界及支配收敛去掉额外假设，再按前段求极限。

式 (8) 的归一化也可用两种有序二重积分的等距核验。$C_l(g)$ 的普通二阶矩在 $g'\ne0$ 时为 $l^{-1}$ 量级。这里未证明把 $F$ 换成任意非零时间演化后的向量仍能使用 (8)，也没有假设该测试类是生成元的形式核。因而它本身尚不是对两点函数闭合的时间方程。
