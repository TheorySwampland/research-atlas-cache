# 固定磁化坐标下的相对压强方程

取[零场二点包络](response.md)下的两枚实际切线 $X,Y$，假设二点相同，记共同核为 $K$。以下固定有界开盒 $D$，以实 $\mathcal H=L^2(D)$ 为空间，所有磁源在盒外取零。$b$ 为有界非负乘子。对一份场 $X$ 写
$$
 P_X(h)=\log E e^{X(h)},\quad u_X(h)=D P_X(h),\quad C_X(h)=D^2 P_X(h).
$$
这里的 $u_X$ 是真实磁化。取正数 $\epsilon$，给两份压强加上同一项 $\epsilon\|h\|_2^2/2$ 后作 Legendre 变换，分别记为 $\Gamma_X,\Gamma_Y$。这等同于先给磁场加一份独立方差 $\epsilon$ 的白噪声。用 $m$ 表示含噪磁化，设
$$
 h_i=D\Gamma_i(m),\qquad u_i=m-\epsilon h_i,\qquad
 A_i=\epsilon I+C_i(h_i),\quad i=X,Y,\qquad J=\Gamma_X-\Gamma_Y.
$$
两份真实磁化的差为 $-\epsilon D J$。在原外场 $h$ 固定时，真实磁化的差通常没有这个小因子。

## 有号场下的迹

对每个实 $h\in\mathcal H$，有
$$
 \begin{aligned}
 0&\preceq C_X(h)\preceq\|K\|_{\rm op}I,\\
 \|K-C_X(h)\|_1&\le 2\|u_X(|h|)\|_2^2
             \le 2\|K|h|\|_2^2,\\
 \operatorname{Tr}\big(b(K-C_X(h))\big)&=\int_D b\, u_X(h)^2 .      \tag{1}
 \end{aligned}
$$
$\|\cdot\|_1$ 在这里表示迹范数。虽然 $K$ 本身的迹无穷大，差的迹是普通算子迹。没有把任意有号场下的 $K-C_X(h)$ 当作正半定。

先说明输入。[任意实场下的逐项比较][dss]和 FKG 给 $0\le C_X(h)\le K$ 的逐核比较，因此有算子范数上界，沿正场积分得 $0\le u_X(|h|)\le K|h|$。[双钉的 Schur 补][schur]另给
$$
       C_X(|h|)\preceq C_X(h),\qquad C_X(|h|)\preceq K .             \tag{2}
$$
为明确这一步，有限图上加两只鬼点 $a,b$，它们分别向原顶点接键 $(|h|+h)/2,(|h|-h)/2$，另取正 $ab$ 键。全图在零场下 $-\kappa_4(\sigma_a,\sigma_b,\cdot,\cdot)$ 是正半定型，因为在任意实场方向上 $\operatorname{Cov}(\sigma_a,\sigma_b)$ 在零处取最大值。对 $a,b$ 的两行取 Schur 补，所得为 $(1-G_{ab}^2)/2$ 乘异号钉协方差减同号钉协方差。第二式也可直接取绝对值上盖场为 $|h|$，被比较场为零。对有限光滑窗将上盖场和被比较场分别传到原格，取自由耗尽和场极限。绝对值与一般 $L^2$ 源用逼近处理，非负组合 $(|h|\pm h)/2$ 可分别用非负光滑测试逼近。Wick 上界给 $E|X(v)|^{2n}\le (2n-1)!!\|K\|_{\rm op}^n\|v\|_2^{2n}$，足以传递指数权和任意固定阶导数，也给 $P_X$ 在实 $\mathcal H$ 上的局部解析性。

对紧支于盒内的非负有界 $b$，将 (1) 的最后一式先对两腿同时磨光。记 $e_{z,a}$ 如[平方稿](square.md)。则
$$
 \int b(z)\big(K-C_X(h)\big)(e_{z,a},e_{z,a})\,dz
                   \longrightarrow \int b\,u_X(h)^2 .
$$
磨光磁化在 $L^2$ 收敛。两份未截断平方矩之差趋零由[平方的均方消失](../field/first-zero.md)乘可积指数密度得到，允许有界 $b$，因为融合上盖可逐项对绝对值积分。对正算子 $B$，左边型式中的 $K-C_X(h)$ 换成 $B$ 后是 $\|B^{1/2} S_a^* b^{1/2}\|_{\rm HS}^2$，其中 $S_a$ 为卷积取值算子。$S_a$ 及其伴随一致有界且强趋恒等。先把 $B$ 取为 (2) 中的两个正差。由上述有限极限、平方和的 Fatou 及 $b\uparrow1$ 得到它们都是迹类。再用迹类强逼近，对这两个差分别取得迹等式。相减给 (1)，迹范数由两正差的迹之和控制。

## 共同磁化下的方程

设
$$
 A_s=\big((1-s) A_X^{-1}+s A_Y^{-1}\big)^{-1},\quad 0\le s\le1 .
$$
对于所有 $m\in\mathcal H$，有
$$
 \boxed{\quad
 \int_0^1\operatorname{Tr}(b A_s D^2J(m) A_s)\,ds
              +\epsilon\,\langle b(u_X+u_Y),D J(m)\rangle=0 .
 \quad}                                                               \tag{3}
$$
这里 $u_i$ 均按本页开头的 $h_i$ 取值。若原二点相同，$J(0)=D J(0)=D^2J(0)=0$。

事实上加了 $\epsilon$ 后各压强全局强凸，给定 $m$ 的极值由强制性、弱下半连续性和严格凸性唯一取得。Hessian 在 $\epsilon I$ 和 $(\epsilon+\|K\|_{\rm op})I$ 之间，逆映射定理给 $\Gamma_i$ 局部解析且 $D^2\Gamma_i=A_i^{-1}$。由 (1)，$A_X-A_Y$ 和 $D^2J$ 都是迹类。又
$$
 \partial_s A_s=A_s(D^2J) A_s,\qquad
 \operatorname{Tr}[b(A_Y-A_X)]=\int b\,(u_X^2-u_Y^2)
                =-\epsilon\langle b(u_X+u_Y),D J\rangle .
$$
立即得到 (3)。

## 共同磁化插值的严格损失

取 $0<s<1$，记 $\Gamma_s=(1-s)\Gamma_X+s\Gamma_Y$，$P_s=\Gamma_s^*-\epsilon\|\cdot\|_2^2/2$。固定 $m$，对应的外场为 $h_s=(1-s)h_X+s h_Y$。则 $D P_s(h_s)=(1-s)u_X+s u_Y$，$D^2P_s(h_s)=A_s-\epsilon I$。记 $M_s=s A_X+(1-s) A_Y$。有精确式
$$
 \begin{aligned}
 &\operatorname{Tr}\big(b[K-D^2 P_s(h_s)]\big)
                     -\int b\, (D P_s(h_s))^2 \\
 &\quad=s(1-s)\left[
       \epsilon^2\|b^{1/2}D J(m)\|_2^2+
       \|M_s^{-1/2}(A_X-A_Y)b^{1/2}\|_{\rm HS}^2\right].            \tag{4}
 \end{aligned}
$$
这个计算使用了对任意不必交换的正可逆算子成立的恒等式
$$
 (1-s)A_X+s A_Y-A_s
       =s(1-s)(A_X-A_Y)M_s^{-1}(A_X-A_Y).
$$
可在两边同取 $A_X^{-1/2}$ 的合同变换后用单算子的标量函数演算验证。再代入 (1) 和两磁化的平方差公式即得 (4)。特别是中间压强若满足原场的无损平方恒等式，取 $b=1$ 即可同时消去响应差和磁源差。两项非负，在固定 $\epsilon$ 时第二项还下盖 $\|(A_X-A_Y)b^{1/2}\|_{\rm HS}^2/(\epsilon+\|K\|_{\rm op})$。

实际的局限在插值本身。两条原切线各自满足 (1)，它们在共同磁化下的 Legendre 插值没有已知的原格实现。不能把 (4) 左边直接定为零。(3) 也不能直接令 $\epsilon\downarrow0$，因为 $h_i$ 的初步上界为 $\|m\|_2/\epsilon$，且 $K$ 在无限维空间没有有界逆。

[dss]: https://arxiv.org/abs/2107.09243
[schur]: https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md
