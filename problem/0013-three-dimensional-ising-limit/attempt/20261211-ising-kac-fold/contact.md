# 一条弱正键及其能保持的跨枝关联

用[单公共点](pivot.md)中的单点外读数，把一枚公共自旋分成两枚，之间只留一条可任意弱的铁磁正键。下述临界相关系数完全由两张有限读数表的正磁响应决定。采用 t13s 的[树分支 (5)–(12)][tree]、[原格对齐][mesh]及 t13t 的[对偶末窗收缩][dual]。所有前件按各稿当前的核验口径使用。

## 原格的有限问题

取 $S=kR$，$R,k\ge1$ 都为整数。单位立方 $D$ 内取固定的非负光滑概率窗 $g$，支撑紧含于 $D$。仍用探针标准差规范 $X_R=u_R\sigma_{\lfloor R\,\cdot\rfloor}$、$Y_S=u_S\tau_{\lfloor S\,\cdot\rfloor}$。在 $D$ 内只读粗格胞的差表
$$
 z_i=|B_i|^{-1}\int_{B_i}(X_R-Y_S),\quad
 B_i=R^{-1}(i+[0,1)^3),\qquad
 L(z)=\sum_i w_i z_i,\quad w_i=\int_{B_i}g.
$$
令 $L_X,L_Y$ 分别是该正权给两层的线性读数，$L=L_X-L_Y$。$E_0$ 表未加边的两个原格乘积律。外站取 $p=\lfloor R^2\rfloor e_1,\ q=\lfloor S^2\rfloor e_1$，定义
$$
 h_X=E_0[L_X\sigma_p],\qquad h_Y=E_0[L_Y\tau_q],\qquad
 d=\tfrac12\min(h_X,h_Y),\qquad
 \alpha=d/h_X,\quad \beta=d/h_Y .
$$
两层响应分别定标，特别不要求 $h_X/h_Y$ 在有界区间。

在实表上取一切奇函数 $T$，要求 $T,L-T$ 均逐坐标递增，不要求严格。即对 $z'\ge z$ 有
$$
                     0\le T(z')-T(z)\le L(z')-L(z).
$$
记
$$
         a(T)=\frac{E_0[T(z)\sigma_p]}{h_X},\qquad
         b(T)=-\frac{E_0[T(z)\tau_q]}{h_Y}.                          \tag{1}
$$
由原格两层各自的 FKG，有 $a,b\in[0,1]$。取互补读数会将它们换成 $1-a,1-b$。

## 只有中间的正键发生变化

取两枚自旋 $H_X,H_Y$，之间的边有 $\tanh J=\rho\in[0,1]$，一表示合并。取两个独立搭建的原格对，组号 $j=1,2$，将两份 $\sigma_p$ 分别接到 $H_X$，两份 $\tau_q$ 分别接到 $H_Y$，四条边的双曲正切分别用 $\alpha,\beta$。全图零场。因为各枝只接一次，两枚中间自旋的边际仍是均值零、乘积期望 $\rho$ 的二元表。给出两枚自旋后各枝独立。奇性给
$$
        E[T(z^{(j)})\mid H_X,H_Y]=d(aH_X-bH_Y).
$$
由此
$$
 \boxed{\quad
 \frac{\operatorname{Cov}\big(T(z^{(1)}),(L-T)(z^{(2)})\big)}{d^2}
        =a(1-a)+b(1-b)-\rho[a(1-b)+b(1-a)] .
 \quad}                                                             \tag{2}
$$
定义 $\rho_*(R,k)$ 为所有这类读数都使 (2) 非负的最大 $\rho\in[0,1]$。在 $\rho=0$ 总成立，在 $\rho=1$ 右边为 $-(a-b)^2$。设
$$
               \delta_*=1-\sup_T|a(T)-b(T)|.
$$
则
$$
          \boxed{\qquad
                  \delta_*\le \rho_*(R,k)\le 2\delta_* .
          \qquad}                                                   \tag{3}
$$
事实上，若 $u=|a-b|>0$，记 $B=a+b-2ab$，则 $u\le B\le(1+u^2)/2$。本组测试许可的最大 $\rho$ 是 $1-u^2/B$，介于 $1-u$ 与 $(1-u^2)/(1+u^2)$。$u=0$ 时许可上限为一。取下确界就得 (3)。

## 与单点差输运精确相接

另外取两端乘积律
$$
            dP^\pm=(1\pm\alpha\sigma_p)(1\pm\beta\tau_q)dP_0 ,
$$
记 $\mathcal W$ 为差表 $z$ 的这两个边际之间的普通最小输运费用，按 $\sum_i w_i|z_i-z'_i|$ 收费。则
$$
                 \delta_* = 1-\frac{\mathcal W}{4d}.              \tag{4}
$$
将 $w_i=0$ 的项去掉。对偶可只取奇的一阶 Lipschitz 函数，因为两端差表互为翻号。每个这样的函数恰为 $2T-L$。两端期望差为 $4d(a-b)$，乘积二次项抵消，得到 (4)。本式没有要求将一个粗胞内的细自旋和看成 Holley 坐标。本式亦不依赖最优计划有序。

## 分离的历史迫使中间键趋零

取[原格比较][mesh]的方差归一场律 $\mu_t$ 及距离 $\mathfrak d$。设
$$
        H_\epsilon(R,k)=\int_1^R
           {\bf1}_{\{\mathfrak d(\mu_t,\mu_{kt})\ge\epsilon\}}\,
                                                  \frac{dt}{t}.
$$
对任意固定 $\epsilon>0$ 有 $C_\epsilon,c_\epsilon>0$，对 $R,k$ 一致满足
$$
            \boxed{\quad \rho_*(R,k)
                     \le C_\epsilon e^{-c_\epsilon H_\epsilon(R,k)} .
                   \quad}                                          \tag{5}
$$
这里不宜把 $P^\pm$ 直接代入已有的绝对误差上盖再除以 $d$。$d$ 可以任意小。

所需第一点是对于 $D$ 内的任意平方可积函数 $U$，原格上有
$$
     |E_0 U\sigma_p|\le C h_X\|U\|_2,\qquad
     |E_0 U\tau_q|\le C h_Y\|U\|_2 .                                 \tag{6}
$$
若只看一层，第一式由[远端响应 (2)][charge]和 $|\ell(U)|\le C E|U|/g_R$ 直接得到，$h_X\asymp u_R G(p)$，因为 $L_X$ 是质量为一的非负窗，其二阶矩一致有界。第二层同理，$L_Y$ 用粗胞平均的窗密度，上确界至多 $\|g\|_\infty$，质量仍为一。对两层函数先积掉另一层。有限个小 $R$ 可在 (5) 末端调整常数。因而 (6) **各用自己的** $h$，不损失倍率。

所需第二点是从[树分支 (10)–(12)][tree]和[对偶测试][dual]直接取到一份奇的一阶 Lipschitz 函数 $F$，使
$$
       \|F(z)-L_X-L_Y\|_{L^2(P_0)}
                           \le C_\epsilon e^{-c_\epsilon H_\epsilon}.
                                                                    \tag{7}
$$
说明与所引稿的唯一窗差。取 $g$ 紧支于 $D$，从最小尺度的粗胞均值开始，最末半径 $l=l_0 e^{-cH_\epsilon}$。按[原格对齐][mesh]取格平移，末窗用 $(g-C_0l)_+$。逐层把平滑移给末窗，每支路径的总位移至多 $C_1 l$。取 $l_0$ 充分小使路径均在 $D$，$C_0$ 足够大则回推到粗胞 $i$ 的上盖至多为 $w_i$，因为 $R^{-1}\lesssim l$，整个粗胞振幅至多 $C_g/R$。只要减小 $l$ 的衰减指数即可保 $R^{-1}\lesssim l$。原格窗取点值乘 $R^{-3}$ 与取精确 $w_i$ 的均方根误差为 $O_g(R^{-1})$，由二点行和；截短的费用 $O_g(l)$ 同理。所引两稿的单调分支总增量等于输入增量，因而所有路径合起来仍由这一份权上盖。所引树的第二层输入翻号，取两叶组之差即为 (7)，各步都翻号奇。若 $H_\epsilon$ 有界只需增大常数。

现在令 $T=(L+F)/2$。由 (7) 得 $T(z)=L_X+O_{L^2}(e^{-cH_\epsilon})$。用 (6) 分别投到两个外站，$a=1+O(e^{-cH_\epsilon}), b=O(e^{-cH_\epsilon})$。结合 (3) 就得 (5)。

## 两种下盖各解决什么

沿用[原格比较][mesh]中 (2)–(5) 的紧性和两条轨道反证，以下两项共同蕴涵 Comparator C。

* $k=2,3$ 各有 $\limsup_{R\to\infty}\rho_*(R,k)>0$。这使两个历史积分对每个 $\epsilon$ 都有界，给出任一实际切线的全部实倍率协变。
* 存在无界的一列 $R$，使 $\liminf_{k\to\infty}\rho_*(R,k)\ge R^{-o(1)}$。结合第一项，这排除极限律的慢漂移。

因此只要能保持一条足够弱的铁磁中间键，连同一小类跨枝协方差的符号，就有上述充分条件。取 $k=1$ 时 $\rho_*=1$，因为两层交换给 $a=b$。对不同格宽，$T$ 随第一层增加、随第二层减少，铁磁图对原坐标的正关联不能保证 (2) 的符号。尚未得到这两项下盖。

[charge]: ../20261211-tangent-uniqueness/transport/charge.md
[tree]: ../20261211-tangent-uniqueness/transport/tree.md
[mesh]: ../20261211-tangent-uniqueness/transport/mesh.md
[dual]: ../20261211-conformal-locality/choice/magnetic/distance.md
