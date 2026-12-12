# 磁荷比的极值只需很稀疏的观测集

采用[磁荷比极值](extremum.md)的原格输入、记号和翻号约定。这里稀疏的是读取初值 $Z_i=T_i V$ 的指标，不要求 $V$ 本身只读一站。写 $g_d^2=G(\lfloor d\rfloor e_1)$，$g_0=1$。特别使用
$$
          g_s/g_t\le C(t/s)^b,\qquad 1\le s\le t,\qquad b<3/4.
$$

## 两种稀疏条件

给定任意 $\epsilon>0$，以及任意趋于无穷的 $\omega(d)\ge1$。固定两整数步长 $m,n$ 时，令
$$
    w(d)=g_d^2/\omega(d),\qquad
    e_w(S)=\max_{i\in S}\sum_{j\in S\setminus\{i\}}
                                      w(|i-j|_\infty) .
$$
只在 $e_w(S)<\epsilon$ 的有限集中取[极值稿 (1)](extremum.md)的下确界，记为 $\rho_w(V)$。严格不等号给有限次复制留余量。

**固定倍率。** 若 $\rho_w(V)>0$，则
$$
      d(\mu_{mR},\mu_{nR})\to0,\qquad
               u_{mR}/u_{nR}\to \rho_w(V).                         \tag{1}
$$
因全格二点同轴向二点可比，权 $w$ 可直接使用 $G(i,j)/\omega(|i-j|_\infty)$。特别地，可以要求每行任意固定 $p>1$ 次幂的二点和很小。

**全极限。** 取 $m=1,n=k$，用[极值稿 (6)](extremum.md)的初值 $V_k=C b_k\sigma_0+\overline\tau^{(k)}_0$，$1<C<\infty$ 固定。这里 $b_k=\liminf_{R\to\infty}u_R/u_{kR}$。将该式中的 $\rho$ 换为 $\rho_w$ 后，仍是 C 的充分条件，只要同一 $\epsilon>0$ 用于全部 $k$，并在下列条件中任选其一。

* 给定任意固定 $p>1$，取 $w(d)=g_d^{2p}$。
* 给定上述 $\omega$，取 $w_k(d)=\min\{g_d^2,(g_{kd}/g_k)^2\}/\omega(d)$。

每个 $k$ 的下确界都只需为正，没有要求它们本身有共同的正下界。上述下界均未在实际格上证明。特别应区分，稀疏仍允许读点数乘以 $g_R^2$ 缓慢趋于无穷。

## 一次稀疏复制

令 $W$ 为支撑指标 $S$ 固定的有限读数，$\alpha,\beta$ 是它的两枚原格磁荷。用非负光滑概率窗在宽度 $R$ 取平移概率 $a_i$，可直接取格胞积分，故 $a_i\le C R^{-3}$，支在 $|i|\le C R$。独立抽 $N$ 枚中心 $I_j$，定义
$$
       W_R^*=\frac1N\sum_{j=1}^N T_{I_j} W,\qquad
       \overline W_R=\sum_i a_i T_i W,\qquad
       S^*=\bigcup_{j=1}^N(I_j+S).
$$
对任一选择，磁荷仍为 $\alpha,\beta$。记 $P_X W=W-E[W\mid\tau]$，$P_Y W=W-E[W\mid\sigma]$。抽样与原格独立，所以
$$
    E_I\|P_X(W_R^*-\overline W_R)\|_2^2
               \le N^{-1}\|P_X W\|_2^2,                            \tag{2}
$$
另一层同理。必须分别使用两个投影，当其中一枚系数很小时不能改用总方差。

先取 $N=\lceil A/g_R^2\rceil$，$A$ 任意固定。给定任意一枚中心及 $s,s'\in S$，对另一枚独立中心有
$$
    E_I[w(|I_l+s'-I_j-s|_\infty)^q\mid I_j]=o(g_R^{2q}),
                    \qquad l\ne j,\quad q=1,2.                    \tag{3}
$$
把距离零的权改为一。确实在距离 $d\asymp 2^{-h}R$ 的一层，抽样概率至多 $C 2^{-3h}$，相对磁幂至多 $C 2^{2bqh}$，由 $4b<3$ 可求和。每一固定相对距离上再由 $\omega(d)\to\infty$ 得小量。最内一格的 $O(R^{-3})$ 也是小量。

给定 $I_j$ 后，对固定 $s$，跨副本的行和均值为 $o(1)$，方差至多 $|S|^2 N\,o(g_R^4)$，因为按 $l\ne j$ 独立。固定任意 $\eta>0$，用 Chebyshev 再对 $N|S|$ 行相加，得到
$$
          \Pr\{e_w(S^*)>e_w(S)+\eta\}\longrightarrow0.              \tag{4}
$$
碰撞的概率至多 $C_S N^2 R^{-3}=o(1)$，也可以另要求各副本之间任意固定正距。故只要 $e_w(S)<\epsilon$，对充分大的 $R$ 可确定地选中心，使 $e_w(S^*)<\epsilon$ 且 (2) 的两份平方界同时成立，右侧各乘四。所有估计对固定上盖的 $|S|$、支撑半径及固定正行和余量一致。

对任意固定的近极值 $W$，把[极值稿 (3)](extremum.md)的平滑换为 $u_{nR}W_R^*$，窗的总质量可吸收到外层 Lipschitz 函数的自变量中。误差的二阶范数至多 $C_{W,m,n} A^{-1/2}+o_R(1)$。由[有号远端的一阶范数界](../transport/charge.md)和 Lipschitz 代换，可在相同的子列上先送 $R\to\infty$ 再送 $A\to\infty$，得到该稿 (4) 原式。其后的线性取等及正负扰动只对同一读数逐项作用，不扩大支撑。于是得到 (1)。

## 无界倍率只需有限次复制

以下给出全极限版本。固定 $k$ 时，两种权都满足 (3)，所以 (1) 先给 $\rho_w(V_k)=b_k$ 和全部固定倍率的伸缩。由[有限根稿末节](finite-root.md)，有同一 $\Delta$ 使
$$
      \lim_{k\to\infty} g_{kd}/g_k=d^{-\Delta}\quad(d\ge1\text{ 固定}),
          \qquad      g_d=d^{-\Delta+o(1)} .
$$
若存在两枚不同聚点 $X,Y$，就取 $k\to\infty$ 沿 $\mu_k\to Y$，另取无界的整数尺度 $R$ 沿 $\mu_R\to X$。每个所选 $R$ 先固定，$\mu_{kR}\to Y$，故 $d(\mu_R,\mu_{kR})\ge\delta$ 在所有充分大的所选 $R$ 及随后充分大的 $k$ 上成立。

在这种顺序下，稀疏复制改用
$$
           h_k(R)=\min(g_R,g_{kR}/g_k),\qquad
                        N=\lceil A/h_k(R)^2\rceil .
$$
对第二种权，(3) 中的 $g_R$ 可换为 $h_k(R)$，并且对 $k$ 一致。因为 $h_k(d)/h_k(R)\le C(R/d)^b$，同一证明即可。对第一种权先令 $k\to\infty$，$h_k(R)$ 的极限是 $R^{-\Delta+o(1)}$。对 $q=1,2$，每一距离层的概率至多 $C(d/R)^3$，故
$$
   E_I[w(|I_l+s'-I_j-s|_\infty)^q\mid I_j]
       \le R^{-\min(3,2p q\Delta)+o(1)}
          =o\!\left(R^{-2q\Delta+o(1)}\right)
$$
因为 $4\Delta<3$ 且 $p>1$。因此 (4) 在此顺序下也成立。对每个先选定的 $R$，副本数仍有与随后 $k$ 无关的有限上盖。

从 $V_k$ 开始，像[有限根稿 (3)–(4)](finite-root.md)那样只选择一支。具体地，归纳时父节点 $W$ 的指标支在某个已固定的半径内，行和比 $\epsilon$ 小一个固定正余量，且
$$
         \|P_X W\|_2\le C_0\alpha,\qquad
         \|P_Y W\|_2\le C_0 g_k\beta .
$$
初值由格胞行和成立。取相距 $\delta$ 的两律所需的[有限分支表 (8)](../transport/tree.md)，用选定的窗把 $W$ 平滑到上述足够大的新 $R$。稠密平滑与两份线性磁窗的二阶误差可以分别做到 $\eta\alpha g_R,\eta\beta g_{kR}$，$\eta$ 预先给定。这是[相对平滑的格上版](../transport/mesh.md)，支撑半径已固定，且 $g_{kr}/g_k$ 对每个固定 $r$ 有一致正下界，可先把归纳上盖换算到父半径的单位。取 $A$ 充分大，(2) 及 $N$ 的选择使稀疏替换也在相同相对精度内。这些选择均不依赖随后取的 $k$。余量分配可例如每次取所剩行和余量的一半。

故[相对分支 (6)–(9)](../transport/tree.md)仍可用，取 $\eta$ 充分小，使一支的 $\alpha/\beta$ 至少按固定比例 $1-c_\delta$ 压低。每一支的两个系数分别至少为父系数四分之一，响应后的偏差范数由 Lipschitz 性至多为 $C\alpha g_R,C\beta g_{kR}$，因而归纳上盖仍成立，允许更换固定常数。对每个 $k$ 可在有限表中各选合适的一窗，几何及范数的估计只依赖整张有限表。

只需预先选固定整数 $J$ 使 $C(1-c_\delta)^J<1$。依次固定 $J$ 个充分相隔且 $\mu_R$ 靠近 $X$ 的半径，再沿上述 $k$ 的序列取充分大者，得到 $\alpha/\beta\le C b_k(1-c_\delta)^J<b_k$。这违反 $\rho_w(V_k)=b_k$，证明全极限判据。这里不需要在不断增大的点集上重复使用同一个分离倍率。
