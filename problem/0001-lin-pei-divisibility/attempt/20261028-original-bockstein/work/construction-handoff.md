# 原始物理构造的交接

参考快照固定为 `ACACIA0047/lin-pei-divisibility@edd7239f8a61783a03d6cfcba003655f43e8bae1`。日期为 2026-10-28，按本任务客户端时区记录。

## 历史入口

已读参考主 unit 的完整 `ENTRY.md`、题面、相关历史状态和 2026-10-08 交接；已读 unit-3 的完整入口、第十五批交接、Owner 指定五稿及所需原始 residue、Gram、full-contact trace 证明。主 unit 的既有类别结果不提供本次所需的普适 integral Bockstein，未把这些类别结论扩展到任意 strongly rational holomorphic VOA。

工作仓库对应目录是 `problem/0001-lin-pei-divisibility`。既有尝试 [20261027-selected-source](../../20261027-selected-source/ATTEMPT.md) 接续参考 unit-2 的完整 Casimir／current arithmetic 路线，已到第九批；它并未构造本次 unit-3 的 selected character。本次因此新开独立目录，不覆盖该尝试。

指定五稿明确区分两件事：物理 secondary cap 的 \(n^2D^2/24\) 已有原始 endpoint 求值，但把它实现为普通 sphere \(H_1\) 上真正 character 的构造仍缺失。原始所需 cycle 是
\[
z_\Phi=A-\mathsf H(c)+\mathsf H(C_{\mathrm{ret}}),\qquad
[z_\Phi]=-[W_n].
\]
两个 creator 的实际 cap 相同，不能只保留一个来指定 \(\chi(W_n)\)。所有 lower dual 与 opposite reflection 均须从原始 incoming 引入。

## 固定的未完成原始 cochain

仍需构造
\[
c_{\mathrm{phys}}:C_2\to R,\qquad f:C_1\to K,
\qquad fd_2=c_{\mathrm{phys}},
\]
并证明其尊重原始 unit、Hasse、全部 incoming 与更高 relation syzygy。在实际有限 carrier \(R^b\xrightarrow A\mathcal E_S\to H\) 中，物理 relation vector \(y\) 必须由 source 求值产生并杀死每个 \(\ker A_K\)，才能写成 \(A^{\mathsf t}x=y\)。参考文稿只证明有限实际 relation packet 存在，没有提供适用于全部 VOA 的数值矩阵或有效停止界。

新 [source-defect.md](source-defect.md) 的 bounded packet 则不同：它明确列出 selected trace 必须探测的原始一周期，并给出 grade \(\le n-2\) 的上界；它不声称已经给出全体 \(H\) 的 presentation。

## 原始 \(\alpha\) 行仍含全部 descendant

[selected-single-factor-period.md](https://github.com/ACACIA0047/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-3/work/selected-single-factor-period.md) 的原始 holomorphic 行不能当成 \(\alpha W_n\) 的独立 primitive。

在其额外实际 current-free 域内，\(\alpha=2a\)、\(d_\circ W'=-aT\omega\)。完整已证关系是
\[
\begin{aligned}
\alpha W_n
&+\frac D6\sum_{s=0}^{n-3}\binom{n-s-1}{2}
\Theta_s(d_\circ W')\\
&=d_2\left[\frac D6a\left(B_{\mathrm{tri}}
+\binom n2B_\omega^{(2)}\right)\right],
\qquad d_2B_\omega^{(2)}=2q_\omega.
\end{aligned}
\]
因此 \(c_{\mathrm{phys}}\) 对右侧 primitive 的值包含完整 descendant sum 的 \(f\)-值。不能将其除以 \(\alpha\) 后宣称得到了 \(\chi(W_n)\)，也不能换取更深 clearing。离开该额外 current-free 域还必须使用完整原始 state row，不能沿用这里的简化。

## 最新完整 exchange 条件

指定五稿后的 [full-exchange-cap-defect.md](https://github.com/ACACIA0047/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-3/work/full-exchange-cap-defect.md) 已计算原始 Gram 的完整 exchange contraction：
\[
C_\Phi=\operatorname{Tr}_{S_{2,K}}(\Phi\rho),\qquad
\mathsf K(X)=\sum_a\rho(e_a)X\rho(e^a).
\]
这里 \(e^a\) 是实际物理 dual，不能升格为 primal current。对原始 selected creator
\[
G=(f_n+D)I_{\mathbf1\wedge P}-I_{\Lambda^2P},\qquad
f_n=n(2n+1),\qquad P=S_n,
\]
其完整 cap defect 为
\[
\delta(G)=C_\Phi-s-2(f_n+D)\mathsf d_n(I)-2t_G,
\quad s=B(\tau,\tau)=nD^2/12,
\quad t_G=D(f_n+D)-\binom D2.
\]
对 \(n\) 奇、\(D\) 偶，保留的 descendant 项在 \(8R\)，并有
\[
\boxed{\delta(G)\equiv C_\Phi-3s\pmod{4R}.}
\]
这是实际 fractional cap lattice 中的同余，没有先假定 \(C_\Phi\) 整。指定 degree-zero prescription 若要进入 sharp relative correction 域，必须通过该条件。当前没有证明其普适成立。

完整 creator-kernel 检验还要求
\[
\mathsf A_Y^{\mathrm{full}}
=Y-\mathsf K(Y)+\mathsf d_n(Y)I\in2\operatorname{End}_R(P),
\qquad
\operatorname{Tr}(Y\mathsf A_Y^{\mathrm{full}})\in4R.
\]
对于实际 physically skew \(Y\)，\(\mathsf d_n(Y)=0\) 是精确值，lower-vacuum cap 不能补偿该 exchange 缺陷。原 field 与其全部 current contact 仍保留。正 current、Hasse 或 cap-zero homotopy 无法修改固定 degree-zero cap 缺陷；若改道引入新的 contact，必须实际给出它及全部 coherence。

## 改道后的首个实际方程

[source-bockstein.md](source-bockstein.md) 已排除仅依赖 raw endpoint、selected conformal scalar 或 relative integral curvature 的提取。首个应构造的输入改为实际 strong-generator 状态映射
\[
X_{m+1}(g)=g_me\in S_{\mathrm{wt}(g)-m-1}\otimes K/R.
\]
它必须由原始 nonconformal exchange／额外点 source 的实际求值产生。完整 collision 方程为
\[
X_{m+1}(a_{-1}b)
=\sum_{j\ge0}a_{-j-1}X_{m+j+1}(b)
+\sum_{j\ge0}b_{m-j-1}X_{j+1}(a),
\]
并须保留
\[
X_{m+1}(T^{[r]}a)=(-1)^r\binom mr X_{m-r+1}(a)
\]
以及实际 integral strong-generator syzygy。不能由指定 selected value 反向选取这些状态。

若取得非零真实 \(X\)，下一步先计算其原始 \(\Gamma_a\) 值；未通过便拒绝。通过后使用 [endpoint-state.md](endpoint-state.md) 的规范 \(\mathcal R_2\) 修正问题，而不是再作一个 scalar Gram 配对。更高 stage 用同一 extension 的实际状态递推至 [endpoint-window.md](endpoint-window.md) 的有限阶数。整个过程中，selected value 的阶为二与 character 本身被二杀死必须分别核验。

## 终点边界

本批给出的是新的数学归约与原始源障碍，没有声称已经找到物理 \(c_{\mathrm{phys}}\) 或消掉了实际 endpoint residual。没有任何步骤从缩放后的 integrality 代换原始目标。

即使后续消除了本次二进分支，仍须另行证明普适 \(\mathcal T_2=nD^2/12\) 的积分性或提供覆盖其他分支的直接算术论证；完整 \(12\mid nD\) 不能由本批结果宣布解决。
