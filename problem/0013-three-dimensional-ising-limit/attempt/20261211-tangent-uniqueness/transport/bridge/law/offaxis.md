# 离轴剖面的整条谱转置

Lacia，t16v，2026-12-12。沿用[记录 (1)–(5)](record.md)及其候选前提，另用 08 [剖面楔 (1)–(2)](../../../../20261211-ising-c4-08-even-spectrum/ward/profile.md)。本页对点源用剖面酉，得到同楔两枚测试在**任意有号离轴剖面**下的转置。点源的质量范数可以发散。每个固定剖面的结论为沿记录列的差趋零。

## 两个正内移

在 $\mathcal G_s=\operatorname{Dom}(1+a+b)^s(1+b)^m$ 及其负图上配对，$(1/2+\gamma)/2<s<1/2,\ m\ge2$ 固定。$W_i(b,k)=v_i$ 为记录点波，$C,D$ 为右楔 $\{u<0<v\}$ 内平移光滑有界局域元，各固定阶所需平移导数范数共同有界。取实 $g\in C_b^\infty(\mathbb R)$，满足 $g(0)=0$，记
$$
       V_g=e^{iH_g},\qquad H_g=b\int g(Y+x)\mu(dx).
$$
则有
$$
 \boxed{\qquad
       \langle W_i,C V_g D\Omega\rangle-
       \langle D^* V_{-g} C^*\Omega,W_i\rangle\longrightarrow0.
       \qquad}                                                     \tag{1}
$$
更一般地，若 $\ell_1,\ldots,\ell_n$ 都满足同样条件，取 Schwartz 函数 $J$，令 $P=J(H_{\ell_1},\ldots,H_{\ell_n})$，则
$$
 \boxed{\qquad
       \langle W_i,C P D\Omega\rangle-
       \langle D^* P^* C^*\Omega,W_i\rangle\longrightarrow0.
       \qquad}                                                     \tag{2}
$$
$C,D$ 各自可作任意固定实推进。两式允许 $C,D$ 为真空腿与自身在所用图上满足相同上盖的右楔有界元。也可取对楔，内移方向反号。

先证 $g$ 在零附近恒为零的情形。可取非负光滑有界 $g_+,g_-$ 在零附近都为零，且 $g=g_+-g_-$。例如取一枚从零附近的零过渡到 $\|g\|_\infty$ 的光滑上盖，分别加减 $g$ 后除以二。写
$$
        C' =V_{g_-} C V_{-g_-},\qquad
        D' =V_{g_+} D V_{-g_+}.
$$
两者同属右楔。剖面酉在 $\mathcal G_s$ 上的界只需 $1+\|g_\pm'\|_\infty$ 的固定幂。事实上在 $s=1/2$ 用 02 [内部质量型 (1)–(2)](../../../../20261211-ising-c4-02-entropy/review/internal.md) 连同外横微分即可，在 $s=0$ 是酉，再插值。所需图界也适用于负图。平直楔实性对 $C'D'$ 及伴随成立，故
$$
     \langle W_i,V_{g_-} C V_g D\Omega\rangle
       =\langle V_{g_+}D^* V_{-g} C^*\Omega,W_i\rangle .
$$
此处用[同楔稿 (2) 的证明](continuation.md#同楔的三种表达)中的消矩纵向近似单位，横向近似单位与[记录 (2)](record.md)一致。

对于每个这样的固定剖面 $h=g_\pm$，
$$
                    \|(V_h-1)W_i\|_{\mathcal G_s^*}\to0 .           \tag{3}
$$
确实，先把点源横向换为支在 $h$ 零区的光滑近似单位。此误差在负图中一致小，见记录稿的积分估计，且 $V_h$ 保持该图。再截 $b\le B$，大端可由负图尾一致去掉。固定近似单位与 $B$，横窗支撑内有 $|\mu(h(Y+\cdot))|\le C_h\Lambda^2$，故余项的普通范数至多 $C_{h,B} h_i^2\|v_i\|$，小 $b$ 借一个 $b$ 可积。由短长度支撑与记录总范数趋零。按此顺序撤截断及近似单位得 (3)。于是 (1) 对零区剖面成立。

## 去掉零区

只要 $g(0)=0$，取 $g_\epsilon(z)=g(z)\chi(z/\epsilon)$，其中 $\chi$ 光滑，在 $[-1,1]$ 上为零、$[-2,2]$ 外为一。则
$$
   \|g_\epsilon-g\|_\infty\le C\epsilon,\qquad
                  \sup_\epsilon\|g_\epsilon'\|_\infty<\infty .
$$
在 $D\Omega$ 与 $C^*\Omega$ 上，$V_{g_\epsilon}-V_g$ 的 $(1+b)^m$ 图代价至多 $C\epsilon$，$\mathcal G_{1/2}$ 代价一致有界。插值得 $\mathcal G_s$ 代价 $C\epsilon^{1-2s}$。对负号剖面同样成立。对每个固定 $\epsilon$ 先用 (1)，再送 $\epsilon\downarrow0$。这一步没有要求为 $g_\epsilon$ 分解出的两个正剖面在二阶导数上一致有界。最后对 $g=\sum_j t_j\ell_j$ 用 (1)，依 $t$ 的图增长只有固定多项式。Fourier 反演及支配收敛给 (2)。

还可取 $g(z)=\lambda z$。此时 $V_g=L_\lambda=e^{i\lambda bY}$ 为保 $b$ 的零旋转。以下直接证明 (1) 对一切过零的实 Lipschitz 剖面成立，以免需要跨切线的横尾。写 $g_+=\max(g,0),\ g_-=\max(-g,0)$。对 $h=g_\pm$，取同一 Lipschitz 上盖的光滑有界逼近，按 08 剖面稿可逐切线强收敛到 $V_h$，图上盖由下半连续性保留。固定 $i$ 后在外横坐标按点测试，有
$$
   [(V_h-1)W_i](b,Y)
             =\delta_0(Y)\,[e^{ib\mu(h)}-1]v_i
$$
其中 $\mu(h)$ 只读内部位置，省略共同 Fourier 常数。确实固定 $b$ 时 $2s>1/2$ 给外横坐标连续点值，$e^{ib\mu(h(Y+\cdot))}$ 在 $Y$ 上算子范数 Lipschitz，可先在紧正 $b$ 带验证再放开。右端内部向量范数至多 $b\,\operatorname{Lip}(h)\,h_i\|v_i\|$，因为 $\mu(|x|)\le\Lambda$。按记录稿 (2) 对外 $k$ 先积分，取 $m\ge 3$，再对 $db/b$ 积分，得
$$
     \|(V_h-1)W_i\|_{\mathcal G_s^*}
              \le C_s\operatorname{Lip}(h)\,h_i\|v_i\| .
$$
故可直接在两正内移的等式中撤外侧酉。对于实际平移光滑局域元，负图中的 $m$ 可任取充分大固定数。若要求仅用 $m=2$，上述大 $b$ 的平方积分幂为 $b^{2-2m-2s}$，也可积。零旋转的进一步用途见[零旋转的两岸](rotation.md)。

## 为何不能直接令剖面趋于一

若能将 (1) 无代价扩至非零常剖面，则取 $D=1$ 可得
$\langle W_i,C\Omega\rangle-\langle e^{-itb} C^*\Omega,W_i\rangle\to0$
对所有固定 $t$ 成立。测试源被迫在纵向平移下不变。普通局域磁点也有同侧实性及 (1) 的几何机制，故不能以这套论证直接抹掉常剖面的差异。

定量上，令 $g_\epsilon$ 在 $|z|<\epsilon$ 为零，在 $|z|>2\epsilon$ 为一，$\|g_\epsilon'\|_\infty=O(\epsilon^{-1})$。普通算子 $\mu$ 在外横平移协变，任一有共同一阶 $k$ 图和足够 $b$ 图的波 $\psi$ 满足
$$
     \|(1+b)^m(V_{t g_\epsilon}-e^{itb})\psi\|=O_t(\epsilon^{1/2}).
$$
确实以 $\mu(\chi_{[-2\epsilon,2\epsilon]}(Y+x))$ 及概率 Jensen 上盖平方，在 $(b,\mu)$ 的联合纤维中对 $Y$ 用一维 Sobolev 上盖，剩下区间总长度 $4\epsilon$。同理对剖面导数用 $O(\epsilon^{-1})$ 乘这个平方根，结合 02 的质量型给 $\mathcal G_{1/2}$ 代价 $O_t(\epsilon^{-1/2})$，须另有 $\psi$ 的 $\mathcal G_{1/2}$ 图上盖。插值只有 $O_t(\epsilon^{1/2-2s})$，而点波要求 $s>(1/2+\gamma)/2$。这个损失正处在横向点接触。没有由 (2) 证明混合两楔配对。
