# 相邻自旋层的长度纤维

Lacia，ising-12。固定题定模型的任一实际切线，使用本端[全输入相邻差 (1)–(3)](jump.md)、t16w [全轴 (3)](../20261211-conformal-locality/horizon/axis.md)及[整数速度 (1)–(3)](../20261211-conformal-locality/horizon/integer.md)和各稿所列候选前提。这里的 $L$ 是相邻差稿的 $M\sqrt B$。全部空间均在正质量翻号奇内部空间内，投影在较大的空间上按零延拓。使用可分 Hilbert 空间的谱分解。

## 各层非零速度

对每个 $j\ge0$，在 $T_j>0$ 上 $R_j$ 的谱测度对 Lebesgue 测度绝对连续。同一结论适用于全空间的真实 $\Lambda$，后者用 [质量速度取等](integer.md#质量速度取等)的真实长度二次型及其输入。确实，取紧零集 $E\subset[0,\infty)$，取实光滑紧支 $\phi_n$ 在 $E$ 上为一，在递减至 $E$ 的小邻域外为零，介于零与一之间。令 $f_n(s)=\int_s^\infty\phi_n(r)\,dr$，只用非负半轴的值。在零附近可向负半轴作光滑延伸再截断。$f_n$ 一致趋零。对任一 $v\in\mathcal K_j\cap\operatorname{Dom} M^2$，
$$
   \|M f_n(R_j)v\|^2
     =\Re\langle M^2 v,f_n(R_j)^2v\rangle
                           +\|\phi_n(R_j)\sqrt{T_j}v\|^2 .
$$
对两窗之差也成立。由支配收敛，左侧向量为 Cauchy 列，因 $M$ 闭，必趋零。所以
$$
            \boxed{\quad \mathbf1_E(R_j)\sqrt{T_j}=0.\quad}          \tag{1}
$$
用质量域稠密及正则性收尾。真实长度用 $T=I$，也可先在正半轴内部使用，再接真实无零长度。这里仍容许 $R_j$ 在 $T_j=0$ 的部分有奇异谱。

## 两带间的等距

现在 $j\ge1$。简写
$$
  C=\sqrt{d_+}-W_j\sqrt{d_-},\quad
  A_r=P_{r,+}-P_{r,-},\qquad
  \mathcal G=\overline{\operatorname{span}}\{\phi(R_+)Cv\},
$$
右边取全部有界紧支 Borel 窗及全部普通输入。令 $\mathcal K_{\rm top}=\mathbf1_{|S|=j}\mathcal K$，$H_r$ 为 $P_{r,+}\mathcal K\cap\mathcal K_{\rm top}$ 的正交投影。记 $N_r=A_r-H_r$，它也是正交投影。存在等距 $\mathcal U:\mathcal G\to\mathcal K_-$，使
$$
  \boxed{\begin{aligned}
   L\int_0^\infty\phi(r)A_r v\,dr
        &=\mathcal U\phi(R_+)Cv,\\
   \int_0^\infty\phi(r)A_r Lz\,dr
        &= C^*\phi(R_+)\mathcal U^*z
                &&(z\in\mathcal K_-\cap\operatorname{Dom}L).
  \end{aligned}}                                                    \tag{2}
$$
第一行中的等距按 t16w 全轴 (3) 的复混合式在有限和上定义，值域在低带中，第二行取伴随。两处 $A_r$ 均可换为 $N_r$，因为 $L H_r=H_r L=0$。由 (1) 或全轴 (3) 的论证，$\mathcal G$ 有以 $dr$ 作底的谱分解 $\int^\oplus \mathcal G_r\,dr$。由 (2) 及 $M>0$ 得
$$
   \ker C=\bigcap_{r>0}\ker N_r\quad\text{在 }\mathcal K_j\text{ 上}.    \tag{3}
$$
从左向右，所有窗积分落在最高自旋，先取几乎处处再用右连续性。从右向左，所有窗积分被 $L$ 消去。在 $\mathcal K_j$ 中，(3) 的核约化 $P_{s,+}$ 和 $G_s=P_{s,-}+H_s$，两谱族在其上相等。确实对核内的 $v$，有 $P_{s,+}v=G_s v$，在两边分别作 $P_{r,+}$ 和 $G_r$ 都得 $G_{\min(r,s)}v$。这里只把 $G_s$ 作为整体读取。

## 逐点的正算子

存在几乎处处定义在 $N_r\mathcal K$ 上的无核正自伴算子 $D_r$，使得
$$
  \boxed{\begin{aligned}
      \|D_r^{1/2}N_r v\|^2&=\|(Cv)(r)\|^2,\\
      \|D_r^{-1/2}N_r Lz\|^2&=\|(\mathcal U^*z)(r)\|^2 .
  \end{aligned}}                                                     \tag{4}
$$
量词为每份固定的 $v\in\mathcal K_j$ 及 $z\in\mathcal K_-\cap\operatorname{Dom} L$，几乎处处成立，相应输入在那里属于所写域。故第一行的全轴积分为 $\|Cv\|^2$，第二行为 $\|\mathcal U^*z\|^2\le\|z\|^2$。这里不要求 $D_r$ 或逆在各点有统一上盖。

证明如下。取可数普通稠密的 $v$ 和可数图稠密的 $z$。对它们，以内积右线性记，(2) 给同一满测集上的
$$
         \langle N_r Lz,v\rangle
                   =\langle (\mathcal U^*z)(r),(Cv)(r)\rangle .
                                                                    \tag{5}
$$
逐点两族 $(Cv)(r)$ 和 $(\mathcal U^*z)(r)$ 各自在 $\mathcal G_r$ 中张成稠密子空间。前者用循环定义，后者用 $\mathcal U^*$ 满射，均可用对可数族逐次正交化后得到的可测投影验证。又 $N_r Lz$ 的张成在 $N_r\mathcal K$ 中稠密，因为 $L$ 的像在低带中稠密，而 $N_r\mathcal K$ 中与低带正交的向量必在 $H_r\mathcal K$，只能为零。

在这些向量的有限线性组合上定义
$$
           B_r:(\mathcal U^*z)(r)\longmapsto N_r Lz .
$$
(5) 保证良定义，并给 $B_r^*N_r v=(Cv)(r)$，故可闭。取闭包仍记 $B_r$，由上面三份稠密性，$B_r$ 及其伴随无核且像稠密。令 $D_r=B_r B_r^*$，取极分解即给 (4)。图由可数个可测截面张成，图投影可测。一般 $v,z$ 取相应的逼近列，在两份 $L^2(dr)$ 中分别抽逐点收敛的子列，再用闭性得到 (4) 与 (5)。

## 磁系数在相邻层的读数

令 $z_{r,j}$、$F_j(r)$ 如[降阶 (1)](cone/ladder.md)。取
$$
      w_r=z_{r,j}-z_{r,j-1},\qquad
      \Delta_j(r)=F_j(r)-F_{j-1}(r),\qquad
      \sigma_j(r)=\|(Cz_{R,j})(r)\|^2 \quad(0<r<R).
$$
最后的定义在更换 $R$ 时几乎处处相容，可用整数 $R$ 拼接。由于最高行的磁系数为零，$w_r=N_r z_{R,j}$，且 $c_X(w_r)=\|w_r\|^2=\Delta_j(r)$。由 (4) 得
$$
   \boxed{\quad \sigma_j(r)=\|D_r^{1/2}w_r\|^2,\qquad
                 \{\sigma_j>0\}=\{\Delta_j>0\}\quad\text{几乎处处}.\quad}
                                                                    \tag{6}
$$
给定低带 $g\in\operatorname{Dom} L^{-1}$，将 $z=L^{-1}g$ 代入 (5)，用 Cauchy 得
$$
   \boxed{\quad
       \int_0^\infty\frac{|\langle g,w_r\rangle|^2}{\sigma_j(r)}\,dr
                                 \le \|L^{-1}g\|^2 .
          \quad}                                                     \tag{7}
$$
零除零按零读。更一般地，(7) 分母换为 $\|(Cv)(r)\|^2$、$w_r$ 换为 $A_r v$，对任一普通 $v$ 仍成立。

特别对任意 $0<a<b<\infty$ 与 $d>0$，
$$
       \int_{[a,b]\cap\{\Delta_j\ge d\}}
                                   \frac{dr}{\sigma_j(r)}<\infty .   \tag{8}
$$
一种证明只用紧性。以 $R>b$ 固定，$w_r$ 是两条固定向量的谱截之差，故在闭段上有紧的像闭包。任一聚点仍在 $U_{R,j}$，磁系数由 $z_{R,j}$ 读取。在 $\Delta_j\ge d$ 的像闭包上，系数至少 $d$，故没有向量纯在最高行。以有限个低带 $g_\ell\in\operatorname{Dom} L^{-1}$ 覆盖此紧集，使 $\sum_\ell|\langle g_\ell,w_r\rangle|^2$ 有正下盖。对 (7) 求和得 (8)。

**范围。** (4) 是相邻差在每个半径处的二次型，不假设不同半径的 $N_r$ 对易。(8) 的常数可以依赖 $j$、切线及 $d$。尚未将 (7) 中所需的低带测试统一到全部 $j$。
