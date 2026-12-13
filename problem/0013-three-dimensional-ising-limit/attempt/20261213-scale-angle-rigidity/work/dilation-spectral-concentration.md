# Dilation Spectral Concentration and Universal Two-Trace Asymptotic

* **状态**　条件证明（候选推导，与 [heat-angle-slope.md](heat-angle-slope.md) 共用同一组 `02`、`03`、`t16w` 上游候选输入，不额外假设固定点无维数三边际标量或 $\langle T\,T\,O_3\rangle_{X_*}=0$，未作 Lean 形式化）。
* **核心结论**　在不作任何固定点边际谱假设的前提下，证明三项新结论：(1) 对固定点集 $F=\{b=0\}$ 的每个开邻域 $\mathcal O\supset F$，外部迹积分满足一致纯夹角上界 $\int_{\mathcal O^c}b\,dm\le C_{\mathcal O}\int_{\mathcal K}E_1\,dm$（消去外部区域的 $|\dot B_1|^2$ 项）；(2) 在允许 $m(\{b>0\})=\infty$ 的任意 $\sigma_\tau$ 不变正测度 $m$（$\int b\,dm<\infty$）上，对数导数 $g_B=-\dot B_1/B_1$ 与 $g_A=-\dot A_1/A_1$ 在 $L^2(m)$ 中的酉伸缩谱测度无零频原子 $E_{g_B}(\{0\})=E_{g_A}(\{0\})=0$，且满足一致谱乘子界 $\int_{\mathbb R}\frac{\omega^2}{1+\omega^4}(dE_{g_B}(\omega)+dE_{g_A}(\omega))\le C_*\int_{\mathcal K}E_1\,dm$；(3) 沿任一满足 $\int b\,dm_i=1$ 且 $\int E_1\,dm_i\to 0$ 的伸缩不变正测度列 $m_i$（无需回归平衡），双迹积分收敛到精确普适常数 $\lim_{i\to\infty}\int_{\mathcal K}C(X)D_{0,X}(1)\,dm_i(X)=\frac{9}{8\pi}>0$，因此只要 $\int_{\mathcal K}C(X)D_{0,X}(1)\,dm\le(\frac{9}{8\pi}-\eta_0)\int_{\mathcal K}b\,dm$（特别包含零双迹分支 $\overline D(1)=0$ 及其邻域），即无条件成立一致纯夹角下界 $\int_{\mathcal K}E_1\,dm\ge c(\eta_0)\int_{\mathcal K}b\,dm$。

## Unconditional Exterior Pure-Angle Bound

沿用 [heat-angle-slope.md](heat-angle-slope.md) 的全部记号。以下设 $m$ 为 $\mathcal K$ 上满足 $\int_{\mathcal K}b\,dm<\infty$ 的任意 $\sigma_\tau$ 不变正 Borel 测度（可以将 $m$ 限制于 $S=\{X\in\mathcal K:b(X)>0\}$，允许 $m(S)=\infty$）。

**定理 1（固定点邻域外的无条件纯夹角上界）**　对固定点集 $F=\{b=0\}$ 的任意开邻域 $\mathcal O\supset F$，存在仅依赖 $\mathcal O$（不依赖 $m$）的常数 $C_{\mathcal O}<\infty$，使一切满足 $\int_{\mathcal K}b\,dm<\infty$ 的 $\sigma_\tau$ 不变正测度 $m$ 均有
$$
\int_{\mathcal O^c}b(X)\,dm(X)\le C_{\mathcal O}\int_{\mathcal K}E_1(X)\,dm(X),\qquad \int_{\mathcal O^c}E_1(X)\,dm(X)\le C_{\mathcal O}'\int_{\mathcal K}E_1(X)\,dm(X). \tag{1}
$$

**证明**　第二式平凡（$C_{\mathcal O}'=1$），证第一式。因 $\mathcal K\setminus\mathcal O$ 紧且不交 $F$，有 $\epsilon_{\mathcal O}:=\min_{X\in\mathcal K\setminus\mathcal O}b(X)>0$。反设第一式不成立，则存在 $\sigma_\tau$ 不变正测度列 $m_i$ 使 $\int_{\mathcal O^c}b\,dm_i=\eta_0>0$（先按 $\int b\,dm_i=1$ 归一，必要时抽子列使 $\int_{\mathcal O^c}b\,dm_i\ge\eta_0>0$）且 $\varepsilon_i^2:=\int_{\mathcal K}E_1\,dm_i\to 0$。

记 $P(X)=\sum_{n\in\mathbb Z}e^{-\delta|n|}\sqrt{b(\sigma_n X)}$，$Q_E(X)=(\int_{\mathbb R}e^{-2\delta|\tau|}E_{e^\tau}(X)\,d\tau)^{1/2}$。在 $\mathcal K$ 上成立 $\int P^2\,dm_i\le D_\delta^2$ 与 $\int Q_E^2\,dm_i=\varepsilon_i^2/\delta\to 0$。取固定 $K>0$ 使 $D_\delta^2/K^2\le\eta_0/4$，考察集合
$$
\Omega_i:=\left\{X\in\mathcal O^c:P(X)\le K\sqrt{b(X)},\ Q_E(X)^2\le\frac{4\varepsilon_i^2}{\eta_0\delta}b(X)\right\}.
$$
在测度 $b\,dm_i$ 下，$\int_{\mathcal O^c\setminus\Omega_i}b\,dm_i\le\frac{1}{K^2}\int P^2\,dm_i+\frac{\eta_0\delta}{4\varepsilon_i^2}\int Q_E^2\,dm_i\le\frac{\eta_0}{2}$，故 $\int_{\Omega_i}b\,dm_i\ge\frac{\eta_0}{2}>0$，特别每个 $\Omega_i$ 非空。任取 $X_i\in\Omega_i$，则 $r_i=\sqrt{b(X_i)}\ge\sqrt{\epsilon_{\mathcal O}}>0$、$P(X_i)\le K r_i$ 且 $Q_E(X_i)^2=o(r_i^2)$，与 [heat-angle-slope.md](heat-angle-slope.md) 定理 3 第 1 项矛盾。$\square$

## Spectral Multiplier Bound on Infinite-Mass Invariant Measure

定义轨道对数导数
$$
g_B(X):=\left.\partial_\tau\right|_{\tau=0}\log B_1(\sigma_\tau X)=-\frac{\dot B_1(X)}{B_1(X)},\qquad g_A(X):=\left.\partial_\tau\right|_{\tau=0}\log A_1(\sigma_\tau X)=-\frac{\dot A_1(X)}{A_1(X)}.
$$
由 $A_1,B_1\ge c_*>0$ 及 [both.md](../../20261211-ising-c4-03-even-channel/ray/both.md) 式 (1)，当 $\int_S b\,dm<\infty$ 时，即使 $m(S)=\infty$，仍有 $g_B,g_A\in L^2(S,dm)$ 且 $\|g_B\|_{L^2(m)}^2+\|g_A\|_{L^2(m)}^2\le C\int_S b\,dm<\infty$。伸缩群 $(U_\tau h)(X)=h(\sigma_\tau X)$ 在 $L^2(S,dm)$ 上构成强连续酉群，由 Stone 定理记 $g_B,g_A$ 对自伴生成元 $-i\partial_\tau$ 的谱测度分别为 $dE_{g_B}(\omega),dE_{g_A}(\omega)$（$\omega\in\mathbb R$）。

**定理 2（零频原子消失与全局谱乘子界）**　存在与测度 $m$ 无关的绝对常数 $C_*>0$，使对每个满足 $\int_S b\,dm<\infty$ 的 $\sigma_\tau$ 不变正测度 $m$，均有
$$
E_{g_B}(\{0\})=E_{g_A}(\{0\})=0,\qquad \int_{-\infty}^\infty\frac{\omega^2}{1+\omega^4}\big(dE_{g_B}(\omega)+dE_{g_A}(\omega)\big)\le C_*\int_S E_1(X)\,dm(X). \tag{2}
$$
进而结合 [angle.md](../../20261211-ising-c4-03-even-channel/ray/angle.md) 式 (3) 与热时积分式，存在绝对常数 $c,C,C'>0$，使对一切 $\delta_0\in(0,1]$ 有频率截断下界
$$
c\int_S b(X)\,dm(X)\le\frac{C}{\delta_0^4}\int_S E_1(X)\,dm(X)+C'\int_{0<|\omega|<\delta_0}dE_{g_B}(\omega). \tag{3}
$$

**证明**　先证零频原子消失。因 $S=\bigcup_{k=1}^\infty E_k$，其中 $E_k:=\{X\in S:b(X)\ge 1/k\}$ 满足 $m(E_k)\le k\int_S b\,dm<\infty$，故有限测度指示函数的线性张成 $\operatorname{span}\{\mathbf 1_E:E\subset S,\ m(E)<\infty\}$ 在 $L^2(S,dm)$ 中稠密。记 $P_{\{0\}}$ 为 $L^2(S,dm)$ 向酉群 $U_\tau$ 不动子空间的正交投影。对 $f_B(X)=\log B_1(X)$（一致有界 $|f_B(X)|\le M_*$），由 Hilbert 空间上的 von Neumann 平均遍历定理，$\frac1T\int_0^T U_\tau g_B\,d\tau\to P_{\{0\}}g_B$ 按 $L^2(m)$ 范数强收敛（$T\to\infty$）。对任一 $m(E)<\infty$ 的可测集 $E\subset S$，
$$
\left|\langle\mathbf 1_E,P_{\{0\}}g_B\rangle_{L^2(m)}\right|=\lim_{T\to\infty}\left|\int_E\frac{f_B(\sigma_T X)-f_B(X)}{T}\,dm(X)\right|\le\lim_{T\to\infty}\frac{2M_* m(E)}{T}=0.
$$
由稠密性得 $P_{\{0\}}g_B=0$，即 $E_{g_B}(\{0\})=0$；将 $f_B$ 换为 $\log A_1$ 同证 $E_{g_A}(\{0\})=0$。

次证 $g_B$ 的谱乘子界。由 $L_X(t)=f_B(\sigma_{\frac12\log(4t)}X)$，对一切 $t_1,t_2>0$，[heat-angle-slope.md](heat-angle-slope.md) 式 (1) 可表为紧支阶梯核卷积
$$
\mathcal D(L_X)(t_1,t_2)=\big(L_X(t_{\rm harm})-L_X(\bar t/2)\big)-\big(L_X(t_1)-L_X(\bar t)\big)-\big(L_X(t_2)-L_X(\bar t)\big)=\int_{\mathbb R}K_{t_1,t_2}(\tau)(U_\tau g_B)(X)\,d\tau.
$$
其谱乘子 $\widehat K_{t_1,t_2}(\omega)=\int_{\mathbb R}K_{t_1,t_2}(\tau)e^{i\omega\tau}\,d\tau$ 在 $\omega\ne 0$ 时显式为
$$
\widehat K_{t_1,t_2}(\omega)=\frac{1}{i\omega}\mathcal D\big(t\mapsto(4t)^{i\omega/2}\big)(t_1,t_2), \tag{4}
$$
且在 $\omega=0$ 处连续取零。将 [heat-angle-slope.md](heat-angle-slope.md) 式 (2) 平方后对 $dm$ 积分，由 $m$ 的 $\sigma_\tau$ 不变性知 $\|\sqrt{E_u}\|_{L^2(m)}=\|\sqrt{E_1}\|_{L^2(m)}$，故
$$
\int_{-\infty}^\infty|\widehat K_{t_1,t_2}(\omega)|^2\,dE_{g_B}(\omega)=\|\mathcal D(L_X)(t_1,t_2)\|_{L^2(m)}^2\le 9C^2\left(\frac{t_1}{t_2}+\frac{t_2}{t_1}\right)^{1/2}\int_S E_1\,dm. \tag{5}
$$
取紧矩形 $B=[2,4]\times[1,3/2]$，定义非负光滑函数 $\Psi(\omega):=\frac{1}{|B|}\int_B|\widehat K_{t_1,t_2}(\omega)|^2\,dt_1\,dt_2$。检验三段频率下界：

* **低频 $\omega\to 0$**：在 (4) 中展开 $(4t)^{i\omega/2}=1+\frac{i\omega}{2}\log(4t)-\frac{\omega^2}{8}(\log(4t))^2+O(\omega^3)$，零阶与一阶由 $\mathcal D(1)=\mathcal D(\log(4t))=0$ 消失，故 $\widehat K_{t_1,t_2}(\omega)=\frac{i\omega}{8}\mathcal D((\log t)^2)(t_1,t_2)+O(\omega^2)$。在内点 $(t_1,t_2)=(3,1)\in B$ 处直接计算得 $\mathcal D((\log t)^2)(3,1)=(\log\frac34)^2-(\log 3)^2+2(\log 2)^2=2\log 2\,\log\frac89\ne 0$，故 $\lim_{\omega\to 0}\Psi(\omega)/\omega^2>0$。
* **中频 $\omega\in\mathbb R\setminus\{0\}$**：若某 $\omega\ne 0$ 使 $\Psi(\omega)=0$，则连续性迫使 $\widehat K_{t_1,t_2}(\omega)=0$ 在开集 $B$ 上恒成立，由 $(t_1,t_2)$ 实解析性延至全象限 $(0,\infty)^2$，于是 $t^{i\omega/2}-1$ 的实部与虚部均满足 [heat-angle-slope.md](heat-angle-slope.md) 引理 2 的方程，与 $\omega\in\mathbb R\setminus\{0\}$ 时 $i\omega/2\notin\{0,-1\}$ 矛盾。故 $\Psi(\omega)>0$ 于一切 $\omega\ne 0$。
* **高频 $|\omega|\to\infty$**：在 $B=[2,4]\times[1,3/2]$ 上 $t_1>t_2$，记五枚相位 $\alpha_1=\frac12\log(4t_{\rm harm})$，$\alpha_2=\frac12\log(4t_1)$，$\alpha_3=\frac12\log(4t_2)$，$\alpha_4=\frac12\log(2\bar t)$，$\alpha_5=\frac12\log(4\bar t)=\alpha_4+\frac12\log 2$。除常相位差 $\alpha_5-\alpha_4\equiv\frac12\log 2$ 外，其余各对 $\alpha_j-\alpha_k$ 在 $B$ 上的梯度处处非零，故对 $(t_1,t_2)\in B$ 应用 Riemann–Lebesgue 引理消去全部振荡交叉项，得
$$
\liminf_{|\omega|\to\infty}\big(\omega^2\Psi(\omega)-3-|2e^{i\omega(\log 2)/2}-1|^2\big)=0\quad\Longrightarrow\quad \liminf_{|\omega|\to\infty}\omega^2\Psi(\omega)\ge 3+(2-1)^2=4>0.
$$

合并三段渐近与正性，存在绝对常数 $c_1>0$ 使一切 $\omega\in\mathbb R$ 满足 $\Psi(\omega)\ge c_1\frac{\omega^2}{1+\omega^4}$。将 (5) 对 $(t_1,t_2)\in B$ 平均即得 $\int_{\mathbb R}\frac{\omega^2}{1+\omega^4}\,dE_{g_B}(\omega)\le C_0\int_S E_1\,dm$。记 $h_E(X):=\log(1+E_1(X))$，因 $0\le h_E\le E_1\le C_*^2$，有 $\|h_E\|_{L^2(m)}^2\le C_*^2\int_S E_1\,dm$ 且 $g_A+g_B=\partial_\tau h_E$，故 $dE_{g_A+g_B}(\omega)=\omega^2 dE_{h_E}(\omega)$，从而 $\int_{\mathbb R}\frac{\omega^2}{1+\omega^4}dE_{g_A+g_B}(\omega)=\int_{\mathbb R}\frac{\omega^4}{1+\omega^4}dE_{h_E}(\omega)\le\|h_E\|_{L^2(m)}^2\le C_*^2\int_S E_1\,dm$，三角不等式把同界传给 $g_A$，证得 (2)。

再证 (3)。对原函数差 $f_B(\sigma_\tau X)-f_B(X)=\int_0^\tau(U_u g_B)(X)\,du$，利用 $E_{g_B}(\{0\})=0$ 与谱表示得
$$
\|f_B(\sigma_\tau\cdot)-f_B\|_{L^2(m)}^2=\int_{-\infty}^\infty\left|\frac{e^{i\omega\tau}-1}{\omega}\right|^2 dE_{g_B}(\omega)\le\tau^2\int_{0<|\omega|<\delta_0}dE_{g_B}(\omega)+4\int_{|\omega|\ge\delta_0}\frac{dE_{g_B}(\omega)}{\omega^2}, \tag{6}
$$
其中高频尾项直接由 $\omega^{-2}\le\frac{1+\delta_0^{-4}}{c_1}\Psi(\omega)$（$|\omega|\ge\delta_0$，$0<\delta_0\le 1$）受纯夹角控制：
$$
\int_{|\omega|\ge\delta_0}\frac{dE_{g_B}(\omega)}{\omega^2}\le\frac{1+\delta_0^{-4}}{c_1}\int_{-\infty}^\infty\Psi(\omega)\,dE_{g_B}(\omega)\le\frac{C_1}{\delta_0^4}\int_S E_1\,dm. \tag{7}
$$
在正比例中心 $\mathcal C_K:=\{X\in S:P(X)\le K\sqrt{b(X)}\}$（取 $K$ 使 $\int_{\mathcal C_K}b\,dm\ge\frac12\int_S b\,dm$，见 [relative.md](../../20261211-ising-c4-03-even-channel/ray/relative.md) 式 (2)）上对 [angle.md](../../20261211-ising-c4-03-even-channel/ray/angle.md) 第 60–65 行取 $L^2(\mathcal C_K,dm)$ 范数（无需经过 $|\dot B_1|^2$）：左端由 [angle.md](../../20261211-ising-c4-03-even-channel/ray/angle.md) 式 (3) 至少为 $\frac{c_K}{\sqrt 2}(\int_S b\,dm)^{1/2}$；右端用 Minkowski 积分不等式放大到 $L^2(S,dm)$，将 $|B_s-B_1|\le C_*|f_B(\sigma_{-\log s}\cdot)-f_B|$ 代入 (6)、(7)，因标量权 $\int_0^\infty s^{-5/2}e^{-1/(4s^2)}(1+|\log s|)\,ds<\infty$，两边平方即得 (3)。特别对任一固定的不变测度 $m$，因 $E_{g_B}(\{0\})=0$，令 $\delta_0\downarrow 0$ 使 (3) 末项小于 $\frac{c}{2}\int_S b\,dm$，即独立于局部对易子链直接证得 $\int_S b\,dm>0\implies\int_S E_1\,dm>0$。$\square$

## Exact Universal Two-Trace Limit in the Small-Angle Regime

记 $C(X):=2\langle T_{12}^E(0)T_{12}^E(e_3)\rangle_X$（在 $\mathcal K$ 上连续且满足 $0<C_{\min}\le C(X)\le C_{\max}<\infty$），$D_{0,X}(1)=\int_0^1 A_X^\Theta(1,w)\,dw$ 为双迹二阶系数（[slope.md](../../20261211-conformal-locality/ray/slope.md)）。

**定理 3（小夹角极限下的普适双迹常数与无条件纯夹角判据）**　设 $m_i$ 为 $\mathcal K$ 上任意一列 $\sigma_\tau$ 不变正测度（**无需**满足回归平衡），满足 $\int_{\mathcal K}b\,dm_i=1$ 且 $\int_{\mathcal K}E_1\,dm_i\to 0$。则：

1. 对任意 $\epsilon>0$ 与 $T>0$，坏集 $G_{T,\epsilon}^c:=\{X\in\mathcal K:\sup_{t\in[0,T]}W_{\rm env}(\sigma_t X)>\epsilon\}$ 的测度本身趋零：$\lim_{i\to\infty}m_i(G_{T,\epsilon}^c)=0$；
2. 剪切归一双迹系数的积分收敛到精确普适常数
$$
\lim_{i\to\infty}\int_{\mathcal K}C(X)D_{0,X}(1)\,dm_i(X)=\frac{9}{8\pi}. \tag{8}
$$
3. **无条件纯夹角推论**：对任意 $\eta_0>0$，存在仅依赖 $\eta_0$ 的常数 $c(\eta_0)>0$，使对**一切**满足 $\int_{\mathcal K}b\,dm<\infty$ 及
$$
\int_{\mathcal K}C(X)D_{0,X}(1)\,dm(X)\le\left(\frac{9}{8\pi}-\eta_0\right)\int_{\mathcal K}b(X)\,dm(X) \tag{9}
$$
的 $\sigma_\tau$ 不变正测度 $m$（特别涵盖全部 $\overline D(1)=0$ 零双迹测度，无需任何固定点维数三边际标量假设），无条件成立
$$
\int_{\mathcal K}E_1(X)\,dm(X)\ge c(\eta_0)\int_{\mathcal K}b(X)\,dm(X). \tag{10}
$$

**证明**　先证第 1 项。利用单侧递减不等式 $b(\sigma_u Y)\le e^6 b(Y)$（$0\le u\le 1$，[record.md](../../20261211-conformal-locality/ray/record.md) 第 75 行），将 $[0,T]$ 分入整数格点 $m\in\{0,\ldots,\lceil T\rceil\}$、将负半轴分入 $s\in[k-1,k]$（$k\ge 1$），对一切 $X\in\mathcal K$ 有纯正时移控制
$$
\sup_{t\in[0,T]}W_{\rm env}(\sigma_t X)^2\le e^6\sum_{m=0}^{\lceil T\rceil}b(\sigma_m X)+e^6\sum_{k=1}^\infty e^{-2\delta(k-1)}b(\sigma_{-k}X)=:\sum_{n=-\infty}^{\lceil T\rceil}w_n b(\sigma_n X),
$$
其中 $S_T:=\sum_{n=-\infty}^{\lceil T\rceil}w_n<\infty$。令 $B_{\max}:=\max_{Y\in\mathcal K}b(Y)<\infty$，取有限整数 $N=N(T,\epsilon)\ge 1$ 使确定性尾和 $B_{\max}\sum_{n<-N}w_n\le\epsilon^2/2$。于是 $X\in G_{T,\epsilon}^c$ 必迫使有限和 $\sum_{n=-N}^{\lceil T\rceil}w_n b(\sigma_n X)>\epsilon^2/2$，从而至少存在一个 $n\in\{-N,\ldots,\lceil T\rceil\}$ 使 $b(\sigma_n X)>\eta_1:=\epsilon^2/(2S_T)>0$。由有限并界、$\sigma_\tau$ 不变性以及定理 1 应用于开邻域 $\mathcal O=\{b<\eta_1\}\supset F$：
$$
m_i(G_{T,\epsilon}^c)\le(\lceil T\rceil+N+1)\,m_i\big(\{Y\in\mathcal K:b(Y)\ge\eta_1\}\big)\le\frac{\lceil T\rceil+N+1}{\eta_1}\int_{\{b\ge\eta_1\}}b\,dm_i\le\frac{(\lceil T\rceil+N+1)C_{\mathcal O}}{\eta_1}\int_{\mathcal K}E_1\,dm_i\longrightarrow 0.
$$

次证第 2 项。在 $G_{T,\epsilon}$ 上逐点调用 [slope.md](../../20261211-conformal-locality/ray/slope.md) 式 (3)（取区间 $I=[0,T]$，余项系数 $\eta(\epsilon)\to 0$ 与 $T,X$ 无关）：
$$
\left|\frac1T\int_0^T C(\sigma_t X)D_{0,\sigma_t X}(1)\,dt-\frac{9}{8\pi}\frac1T\int_0^T b(\sigma_t X)\,dt+\frac{3}{16\pi}\frac{b(\sigma_T X)-b(X)}{T}\right|\le\eta(\epsilon)\!\left(\frac{W_{\rm env}(X)^2}{T}+\frac1T\int_0^T b(\sigma_t X)\,dt\right).
$$
对 $G_{T,\epsilon}$ 按 $dm_i$ 积分：因 $|C(X)D_{0,X}(1)|\le C_{\max}C' B_{\max}=:M_0<\infty$ 且 $b(X)\le B_{\max}$，在 $G_{T,\epsilon}^c$ 上补齐整空间积分的误差至多为 $(M_0+B_{\max})m_i(G_{T,\epsilon}^c)\to 0$；由 $\sigma_t$ 不变性，整空间时间平均分别还原为 $\int_{\mathcal K}C(X)D_{0,X}(1)\,dm_i$ 与 $\int_{\mathcal K}b\,dm_i=1$；端点差项满足 $\int_{G_{T,\epsilon}}|b(\sigma_T X)-b(X)|/T\,dm_i\le\frac1T\int_{\mathcal K}(b(\sigma_T X)+b(X))\,dm_i=2/T$；右端积分由 $\int_{\mathcal K}W_{\rm env}^2\,dm_i\le C_\delta\int_{\mathcal K}b\,dm_i=C_\delta$（[record.md](../../20261211-conformal-locality/ray/record.md) 第 75 行）至多为 $\eta(\epsilon)(1+C_\delta/T)$。先令 $i\to\infty$，得
$$
\limsup_{i\to\infty}\left|\int_{\mathcal K}C(X)D_{0,X}(1)\,dm_i(X)-\frac{9}{8\pi}\right|\le\frac{3}{8\pi T}+\eta(\epsilon)\!\left(1+\frac{C_\delta}{T}\right).
$$
再依次令 $T\to\infty$、$\epsilon\downarrow 0$ 即证 (8)。

第 3 项由 (8) 直接反证即得。$\square$
