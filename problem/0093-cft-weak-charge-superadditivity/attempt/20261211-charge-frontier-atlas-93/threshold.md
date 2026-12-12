# 只需控制一个谱阈值

这里继续用[固定点理论](cone.md)的 $F=0$ 空间，$Q$ 是 $SO(3)$ 的一个 Cartan，$f(q)$ 为最低维数。以下三个判据是精确的谱论结论。它们可分别代替[完整的逐荷展开](match.md)，无需同时成立。记 $\mu=\sqrt{\delta}$，也可换成任何正实数。

## 序列判据

由于 $D$ 的每个本征空间是有限维 $SO(3)$ 表示，若出现权 $q>0$，就同时出现 $0,1,\ldots,q$。故 $f(q)$ 在非负整数上单调不降。若 #93 对某个整数 $k$ 成立，则

$$
\lim_{q\to\infty}\frac{f(q)}q
=\sup_{n\ge1}\frac{f(nk)}{nk}\in(0,+\infty].
\tag{1}
$$

确实，对 $k$ 的倍数应用超加序列的 Fekete 引理，再用相邻两倍数夹住其间任一荷，分母相对误差趋于零。特别地，任意一列 $q_i\to\infty$ 满足 $\liminf f(q_i)/q_i\le\mu$ 即迫使每个 $k$ 的倍数满足 $f(nk)\le\mu nk$。

**推论。** 若存在上述一列，且 $f(q)-\mu q$ 在正整数的自然密度一子集上严格为正，则每个 $k$ 都失败。后一个条件可以进一步削弱为 $\{q\ge1:f(q)\le\mu q\}$ 的下自然密度为零。也可以直接在 $n!$ 上证明一列严格正超额。无需同一列承担两个条件。

## 本质谱判据

在 $F=0$ 的全空间定义 $H=D-\mu Q$，用联合本征基上的乘法算子及其自然定义域。设

$$
-\infty<\inf\sigma(H),\qquad
0<\inf\sigma_{\rm ess}(H)<\infty.
\tag{2}
$$

则 #93 失败。事实上，$q\le0$ 部分有紧预解式，每个固定正荷部分也有紧预解式。对任意有限实数 $a$，$H$ 在 $(-\infty,a]$ 的谱空间无穷维，当且仅当有无穷多个 $q\ge1$ 满足 $f(q)-\mu q\le a$。故在半有界条件下

$$
\inf\sigma_{\rm ess}(H)=\liminf_{q\to\infty}(f(q)-\mu q).
$$

由 (2) 便有任意大荷的一列有界超额，以及所有充分大荷的严格正超额，应用 (1)。

### 可检验的二次型条件

给出一种不用预设 $H$ 半有界的充分条件。令 $\mathcal D$ 为联合本征态的有限线性组合。设存在紧算子 $K_0$，常数 $c>0$，使

$$
\langle v,Hv\rangle\ge c\|v\|^2-\|K_0 v\|^2,\qquad v\in\mathcal D.
\tag{3}
$$

另有一列单位向量 $v_i\in\mathcal D$ 弱收敛到零，且 $\sup_i\langle v_i,Hv_i\rangle<\infty$。则 (2) 成立。证明如下。式 (3) 给半有界性。低于 $c-\epsilon$ 的无穷正交本征向量列会使紧算子项趋零，矛盾。若所有有界能窗的谱投影均有限秩，则对任意固定 $M$，$v_i$ 在 $(-\infty,M]$ 中的范数趋零，能量下极限至少为 $M$，也矛盾。

还可只给出一个到比较空间的等距映射 $J$。若 $H_{\rm comp}\ge c$ 且 $J$ 在 $\mathcal D$ 上满足

$$
\langle v,Hv\rangle\ge \langle Jv,H_{\rm comp}Jv\rangle
-\varepsilon\|v\|^2-\|K_0 v\|^2,\qquad \varepsilon<c,
$$

则所需下界成立。用高斯谱作比较时，可以损失一个小于[式 (4) 正界](fluctuation.md)的固定常数。尚无完整 WZ 理论上的此类估计。

## 固定温度的迹判据

定义正迹，先限于 $F=0,Q>0$，

$$
Z_\beta(\epsilon)=
\operatorname{Tr}_{F=0,\ Q>0}
\exp[-\beta(D-\mu Q)-\epsilon Q].
$$

假设对某个 $\beta_0>0$ 与所有 $\epsilon>0$ 有 $Z_{\beta_0}(\epsilon)<\infty$。再假设对某个 $\beta_1>\beta_0$ 有 $Z_{\beta_1}(0)=+\infty$，且

$$
\liminf_{\beta\to\infty}\liminf_{\epsilon\downarrow0}
\epsilon Z_\beta(\epsilon)=0.
\tag{4}
$$

则 #93 失败。若 $\liminf f(q)/q>\mu$，则存在 $a>0$ 使大荷尾部每个本征态都满足 $D-\mu Q\ge aQ$。这使 $Z_{\beta_1}(0)$ 的尾部被 $Z_{\beta_0}((\beta_1-\beta_0)a)$ 控制，有限个其余荷的迹亦有限，矛盾。因此 (1) 在合法单位 $k$ 下给出 $f(nk)\le\mu nk$，从而

$$
\epsilon Z_\beta(\epsilon)
\ \ge\ \epsilon\sum_{n\ge1} e^{-\epsilon nk}
=\frac{\epsilon}{e^{\epsilon k}-1}\longrightarrow\frac1k ,
$$

与 (4) 矛盾。这里不需要单独假设普通热迹的一切温度下收敛，也没有交换两个极限。若有固定温度留数
$\lim_{\epsilon\downarrow0}\epsilon Z_\beta(\epsilon)=e^{-\beta C}Z_{\rm osc}(\beta)$，且 $C>0$、$0<Z_{\rm osc}(\beta)\to1$，就满足后两个条件。

必须先固定 $F$。若先在未投影理论用 $\mu$ 作实化学势，再尝试 Fourier 投影，$X_+^n$ 塔的 $Q=F=n$ 和能量 $\delta n$ 使未投影的正迹在 $\epsilon<\beta(\sqrt\delta-\delta)$ 时已经发散。扭转一个不收敛的迹没有提供上述假设。
