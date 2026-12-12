# 穿过小片的右实空间与位置谱截断

**ising-c4-05 子研究，Lacia 的条件证明。** 采用[双侧面片 (2)–(3)](spot.md)、t16x [楔对偶与半圈](../../20261211-ising-kac-fold/modular/wedge.md)、08 [有号剖面代数 (1)–(3)](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md)和 02 [逐切线交换位置谱 (1)](../../20261211-ising-c4-02-entropy/balance/ward.md)的候选输入。本页在一次局域改动中只对一侧用有界算子，另一侧可在 Tomita 图域中。位置谱指光面交换概率 $\lambda(dy)=\mu(d(y-Y))$，包含中心 $Y$。

## 图上的交换式

$M$ 为右楔代数，$S$ 为其 Tomita 算子，$C\in M'$ 有界。令 $V$ 为保持真空且 $V M V^*\subset M$ 的酉。若有界 $X$ 与 $V M V^*$ 对易，则
$$
    \boxed{\quad
      \langle C\Omega,X V\psi\rangle
                       =\langle C V S\psi,X\Omega\rangle,
                 \qquad \psi\in\operatorname{Dom} S .
       \quad}                                                       \tag{1}
$$
对 $\psi=J\Omega$，$J\in M$，将 $V J V^*$ 越过 $X$ 移到第一槽，其伴随与 $C$ 对易，即得。按定义 $M\Omega$ 是 $S$ 的图核，故 (1) 无需 $\psi$ 有有界楔代表。同理 $V$ 将 $\operatorname{Dom}S$ 搬入自身，且 $S V\psi=V S\psi$。

## 穿片

局域面乘子 $F$ 满足 $E F=0$、$\|F\|_\infty\le1$，支在 $|x|\le c_0 s,\ |y-q|\le c_0s$，$0<s\le W\le1$。$X=B_t F B_t^*$。取 $L>2c_0+2$，置
$$
    Z=e^{-i L t W a},\qquad
    g_{s,W,q}(z)=\frac s t\,g\left(\frac{z-q}{\sqrt{sW}}\right),\qquad
    V=Z e^{iH_{g_{s,W,q}}}.
$$
$g\ge0$ 取固定实光滑紧支，在充分大的中心段等于 $2c_0+2$，其支撑位于 $[-D,D]$。仍有 $V M V^*\subset M$，并与 $X$ 对易。确实反移后的 $u'$ 满足 $0<u'<(L+c_0)t W$，$|v|\le c_0s/t$，故在 $|z-q|>D_0\sqrt{sW}$ 时
$$
         v-\frac{(y-z)^2}{2u'}<0
$$
只需 $(D_0-c_0)^2>2c_0(L+c_0)$。在其余区域用 $g$ 的平台，按[面片稿 (3)](spot.md)即得。这里 $Z$ 对所有 $s\le W$ **完全相同**。

固定 $l>0$，取
$$
   \psi=e^{il b}\xi,\qquad \xi\in\operatorname{Dom}S,\qquad
   P=\mathbf1_{\{G_{g_{s,W,q}}\le l\}},\quad G_h=\int h\,d\lambda .
$$
$G_h$ 的谱投影保持 $S$ 的域并与 $S$ 交换。事实上推进同比伸缩 $H_h$ 与 $b$，模共轭分别保持这两者，故比值在真空外与两份模数据强交换，真空上置零。于是
$$
       \eta=e^{-iH_{g_{s,W,q}}}P\psi
                   \in\operatorname{Dom} S,\qquad
       S\eta=e^{-iH_{g_{s,W,q}}}P S\psi .
$$
证明时用 $P$ 上非负的 $l-G_{g_{s,W,q}}$，以非负简单函数逼近，按每个谱片用向右楔内移的 $e^{ib l'}$，$l'\ge0$。由 (1) 后的性质和 $S$ 闭性得结论。另有 $S\psi=e^{il b}S\xi$。故 (1) 应用于 $\eta$ 给出
$$
  \boxed{\quad
      \langle C\Omega,X Z P\psi\rangle
                 =\langle C Z P S\psi,X\Omega\rangle .
        \quad}                                                      \tag{2}
$$
$P$ 在日后换不同 $s,q$ 时可以各自变化，$Z$ 留在 $P$ 左侧，不交换 $Z$ 和 $P$。特别不要求 $P$ 保持 $\sqrt a$ 的域。

若 $C$ 对横向平移共轭一阶范数可微且 $S\psi\in\operatorname{Dom}k$，有
$$
 \begin{aligned}
   |\langle C\Omega,X Z\psi\rangle|
     &\le C_{C,\psi}\sqrt s+
                \|C\|(\|(1-P)\psi\|+\|(1-P)S\psi\|),\\
   1-P &\le\mathbf1_{\{\lambda([q-D\sqrt{sW},q+D\sqrt{sW}])
                                    > l t/(s\|g\|_\infty)\}} .
 \end{aligned}                                                       \tag{3}
$$
为证第一行，对 (2) 两侧补回 $1-P$。对其右边补回后的完整向量使用
$$
    |\langle z,X\Omega\rangle|
                            \le C_{c_0}\sqrt s\,\|(1+|k|)z\| .
                                                                    \tag{4}
$$
说明比[面片稿 (2)](spot.md)更强的横向上盖。横向平移距离 $r\gg s$ 时，中心化的两枚面读数的协方差至多 $C(s/r)^{2\alpha}$，$\alpha>1/2$。在原格给出第一枚读数周围半宽 $r/3$ 的三维立方壁，内外条件独立。由[双向相对混合 (4)](../../20261211-tangent-uniqueness/fk/mixing.md)，两枚读数各自对该壁的预测绝对值至多 $C(s/r)^\alpha$。以有限面柱传递并取有界逼近即可。故该自相关函数的一次范数至多 $C s$。用面片稿的 Gaussian 测试得 $\|\mathbf1_{|k|\le K}X\Omega\|^2\le C K s$。按二幂频带及 Cauchy 即 (4)。取 $z=C Z S\psi$，$Z$ 与 $k$ 交换，得 (3)。不使用角谱的质量密度。

## 只涉及位置支撑的版本

对内部概率 $\mu$，记其支撑为 $E_\mu$，$E_\mu^{+r}$ 为 $r$ 开邻域。令
$$
   \mathcal B_{\theta,K}=
       \left\{ |E_\mu^{+r}|\le K r^\theta\quad(0<r\le1)\right\},
                \qquad 0<\theta\le1,\quad K<\infty .                 \tag{5}
$$
这些事件可测。支撑邻域为 $\{x:\mu((x-r,x+r))>0\}$，取有理半径并用从下逼近即可。它们不依赖 $Y$，改变 $Y$ 只平移整个支撑，故也由 $\lambda$ 给出。谱投影与 $S$、$k$、$b$ 交换。$\theta=1$ 的并恰好是有限原子谱，因任意 $n$ 个互异支撑点在充分小半径给出至少 $2nr$ 的邻域长度。

若 $\psi$ 支在 (5) 且 $\psi,S\psi\in\operatorname{Dom}k$，则
$$
      \boxed{\quad
          |\langle C\Omega,X Z\psi\rangle|
                     \le C_{C,\psi,\theta,K,c_0}(sW)^{\theta/4} .
             \quad}                                                 \tag{6}
$$
事实上 $1-P$ 所在位置要求 $Y$ 落在 $q-E_\mu$ 的 $2D\sqrt{sW}$ 邻域，不论 $t$ 是多少。固定 $b$ 和内部共同谱点，$Y$ 的一维 Sobolev 估计使两向量的平方在该邻域上的积分至多 $C_{\theta,K,D}(sW)^{\theta/2}$ 乘各自的 $H^1_Y$ 范数平方。半径超过一时调常数。积分后代 (3)，用 $\sqrt s\le(sW)^{\theta/4}$ 得证。$l>0$ 仅用于推出光面权足够小的区域能用 (2)。在 (6) 中，甚至可以用 $l=0$ 并令 $P=\mathbf1_{\{G_{g_{s,W,q}}=0\}}$，这时 $\psi$ 可取 $\operatorname{Dom} S$ 中满足上述支撑及横向条件的任意向量。

**界限。** (6) 将在[有限原子及稀疏支撑](sparse.md)中用于纵向位置能量。一般满支撑概率不满足 (5)，但 (3) 在这种情形仍保留局部质量门槛。
