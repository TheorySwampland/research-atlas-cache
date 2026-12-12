# 无全局弱荷条件的饱和独删下盖

Lacia，ising-09。接[任意强度外部比较 (2)–(5)](../exchange/response.md)、[近远混合 (1)](../cosine/conditional.md)、[随机切口 (1)–(4)](../exchange/cut.md)、[体位置读数](ambient.md)、[粗常数的磁荷版 (3)](../tail/local.md)及所引候选。为处理仅有局部启用的原质量费用，此处不要求所有细球上的 $X$ 归一荷一致小。代价是只留下充分小的正幂增长指数。全局弱荷成立时仍可用[精确的单胞费用 (5)](saturate.md)。

## 假设与结论

取有界域内支撑的非负体表 $h$，与固定非负紧支光滑体概率窗 $f$ 保持正距。写 $Q=Q_X$，对 $r_i=2^{-i}$ 有 $g_i^2=K_i=K_X(r_i)$。用任意固定参照格的 $E_i=K_i\sum_P Q(h|_P)^3$，并要求
$$
            \sum_{0\le i\le J}E_i\le C(1+J)^{p_0},\qquad
                          0<p_0\ll1 .
$$
因固定倍覆盖及 GHS 次可加，这一结论可在任意平移格上使用。$A$ 如[独删稿](saturate.md)，$-A$ 中的 $X$ 胞价按独立平移 $\tau$ 求和，导数为 $p_i(q)$，$q=g_i Q(h|_P)$。要用的条件仅为 $0\le p_i(q)\le C q^2$ 和 $|p_i(q)-p_i(q')|\le C(q+q')|q-q'|$。写
$$
  \mathcal F=-A_{\le J}
   =\epsilon\{Q+m[f]\}-b[f]+\Lambda_{\le J},\qquad
     D_C(h)=\mathcal F(h)-\mathcal F(h-h_C),\qquad
              h_C=h|_C,\quad x_C(h)=Q(h_C).
$$
$C$ 是平移 $\sigma$ 的 $J$ 胞，$\rho_C$ 是[体位置稿](ambient.md)的任一允许体窗。固定充分大常数 $B_0$，令
$$
     M_i(C;h)=Q(h|_{B_{B_0r_i}(o_C)}),\qquad
            S_C(h)=1+\sum_{i=0}^J K_i M_i(C;h)^2 .
$$

存在依赖几何和模型的 $\lambda>0$，只要 $p_0$ 充分小，在 $N\le J<2N$ 均匀取层、$\sigma$ 均匀时，
$$
   \boxed{\qquad
   \mathbb E_{J,\sigma}\sum_C
        \frac{(x_C(h)D\mathcal F(h)[\rho_C]-D_C(h))_+}{S_C(h)}
                              \le C N^{-\lambda},\qquad
                      \lambda>2p_0 .
   \qquad}                                                          \tag{1}
$$
右边对所述原表一致。只需要 $J$ 足够大。分母是**同一枚**胞在各粗层的局部荷平方和，上盖 $O(J)$ 本身不够。后文将按原质量去掉该因子。

## 先保留一段空环

取 $m=\lceil \delta\log_2(2+J)\rceil,\ k=J-m$，$\delta\in(0,1/12)$ 固定。以 $P$ 表含 $C$ 的同一平移 $k$ 层祖先。$P^*$ 是其固定大奇数倍放大，中心相同。以 $U=h_C,\ V=h|_{P^*\setminus C},\ W=h|_{(P^*)^c}$。对
$$
               F=Q,\quad m[f],\quad -b[f]
$$
任一项，有一份非负上盖 $e_C$，使
$$
       \Delta_U F(V+W)\ge x_C(h) DF(h)[\rho_C]-e_C ,
                \qquad\Delta_U F(v)=F(v+U)-F(v).                    \tag{2}
$$
对 $Q$，其余背景 $V,W$ 还可任意向下限制，右边梯度相应在限制后的整表上计算，仍使用相同 $e_C$。这个量词供所有独立收费胞同时使用。

取 $V=0$ 时按[单组 (3)](../exchange/response.md#一枚源和一个探针)，$W$ 的距离至少 $c r_k$，增量为 $x_C(h) DF(W;o_C)$，误差 $O(2^{-\gamma m}x_C(h))$。空球位置模给出将胞心换为 $\rho_C$ 的同阶误差，可用[分离 (1)](../polar/path.md)取空内场。对 $Q,m[f]$，GHS 允许在右边改用更大的全场，给下盖。对 $-b[f]$ 的 $\ell$，用[单侧删根式](../exchange/slope.md#x-侧只用一个方向的曲率)，
$$
       \ell(h)\le \ell(W)+2(m(h)[f]-m(W)[f]) b(W)
                          \le\ell(W)+C M_k(C;h).
$$
末步用 [环带 (4)](../annulus.md) 及 GHS。

为补回 $V$，记 $D_W^F(U,V)=\Delta_U F(W)-\Delta_U F(W+V)$。由[混合 (1)](../cosine/conditional.md)把全部 $W$ 置于远组，对 $Q,m[f]$ 分别有
$$
        0\le D_W^F(U,V)
            \le D_0^F(U,V)+ C I(U,W)M_k(C;h).
$$
$-b[f]$ 用[外部费用 (2)](../exchange/response.md)的 $Q$ 上盖再加 $C x_C(h) M_k(C;h)$。又 $D_0^Q(U,V)$ 不超过 $P^*$ 中的 $J$ 格切分损失 $L(P^*,J;h)$。对 $m[f]$ 的零背景项可用同心、半径 $C r_k$、探针距离固定的单组近似，得 $C D_0^Q(U,V)+C 2^{-\gamma k} M_k(C;h)$。按[分环的交叉压强](../exchange/response.md#混合损失的求和)，
$$
       I(U,W)\le C x_C(h)
                \left(1+\sum_{i=0}^k K_i M_i(C;h)\right).
$$
这三项在 $Q$ 情形均可由未限制的原表支付。$P^*$ 的固定倍数与 $B_0$ 在此预留余量。于是可以取
$$
  e_C=C_1\left\{2^{-\gamma m}x_C(h)+L(P^*,J;h)
      +2^{-\gamma k} M_k(C;h)
      +M_k(C;h)^2\left(1+\sum_{i=0}^k K_i M_i(C;h)\right)\right\}.
                                                                    \tag{3}
$$

记 $H_{k,J}=\sum_{i\ge0}2^{-\gamma_0{\rm dist}(i,[k,J])} E_i$，$\gamma_0>0$ 充分小。每枚 $P$ 至多有 $2^{3m}$ 个 $C$，$M_i(C;h)$ 在 $i\le k$ 时可在 $P$ 上按固定倍邻域上盖。分别用[切口 (2)](../exchange/cut.md)、[外部费用 (5) 及远环求和](../exchange/response.md#远环的几何权)、总荷 $T_j\le C(1+j)^{p_0}$，有
$$
       \mathbb E_\sigma \sum_C e_C
          \le C\big[ 2^{-\gamma m}(1+J)^{p_0}
                 +2^{3m}(H_{k,J}+2^{-\gamma_0 k})\big].              \tag{4}
$$
允许减小 $\gamma_0$ 吸收多项式。对最后乘积项，只用所引远环段以 $k$ 作截断层、$h$ 作原表即可。此处没有对宽度 $m$ 的各个 $J$ 胞要求独立的邻近背景。

## 同一胞与所有粗层

对任意 $i\le J$ 的独立收费平移，先考虑同时完整包含 $C$ 和 $\operatorname{supp}\rho_C$ 的收费胞 $P'$。用 $q=g_iQ(h|_{P'})$。由 $p_i$ 的增长和 Lipschitz 上盖，
$$
 \begin{aligned}
   &\frac{\Phi_i(q)-\Phi_i(g_i Q((h-h_C)|_{P'}))}{g_i}\\
   &\qquad\ge p_i(q)\big\{x_C(h) b(h|_{P'})[\rho_C]-e_C\big\}
                                   - C K_i M_i(C;h)x_C(h)^2 .
 \end{aligned}
$$
事实上先线性化单胞费，磁荷变化至多 $x_C(h)$。再在 $Q$ 上用 (2) 的限制背景版本。这里无须 $P'$ 完整包含 $P^*$。在 $i<0$ 时以统一容量上盖 $M_i$，$\sum_{i<0}K_i<\infty$。其余情况下舍弃实际非负节省；只在碰到体窗时需要支付梯度。若未同时完整包含，发生概率至多 $C\min(1,2^{i-J})$，所有涉及的收费胞都在同一固定倍邻域内。

令 $b_C$ 为上述线性化余项和切开代价的总和。有
$$
 \begin{aligned}
 b_C&\le C x_C(h)\left[x_C(h)+2^{-J}
           +\sum_{i=0}^J K_i
                 \left(M_i(C;h)x_C(h)+2^{i-J}M_i(C;h)^2\right)\right],\\
   \mathbb E_\sigma\sum_C b_C
       &\le C\left(2^{-\gamma_0 J}
                            +\sum_{i\ge0}2^{-\gamma_0|i-J|}E_i\right).
 \end{aligned}                                                       \tag{5}
$$
为说明第二式不需局部弱荷，固定 $i\le J$，先按同一摊开平移的祖先 $P_i$ 取 $M_i$ 的大盒上盖。用
$\sum_{C\subset P_i} x_C(h)=Q(h|_{P_i})+L(P_i,J;h)$，第一项用固定倍覆盖与立方和，第二项用 $g_i M_i\le C$ 和[切口 (2)](../exchange/cut.md)，得
$$
 \mathbb E_\sigma\sum_C x_C(h) K_i M_i(C;h)^2
            \le C\left(\sum_{l=i}^J E_l+
                          \sum_{l>J}2^{-\gamma_0(l-J)}E_l\right).
$$
按 $g_i/g_J\le C2^{-\alpha(J-i)}$ 及
$K_i M_i x_C\le(g_i/g_J)\{(g_iM_i)^2+(g_Jx_C)^2\}$，两笔和均可乘几何权收下。负层费用用 $\sum_C x_C(h)^2\le C(1+J)^{p_0}/g_J$ 等。此证明只用[祖先稿 (7)][ancestor]中的切口上盖，不用该稿要求弱荷的外梯度比较。

[ancestor]: ../../20261211-ising-c4-10-replica-coupling/tilt/ancestor.md

所有整胞收费系数之和至多 $C S_C(h)$。所以 (2)、(5) 给
$$
            x_C(h)D\mathcal F(h)[\rho_C]
                  \le D_C(h)+C S_C(h)e_C+b_C .
$$
当 $N\le J<2N$ 取平均，$H_{k,J}$ 的平均至多 $C N^{p_0-1}\log(2+N)$，由各层的部分和及几何尾。由 (4)–(5)，(1) 的左端至多
$$
        C\big(N^{p_0-\gamma\delta}
                +N^{3\delta+p_0-1}\log(2+N)\big).
$$
只要 $3p_0<\min\{\gamma\delta,1-3\delta\}$，即可选到 (1) 的 $\lambda$。

## 取饱和极限后移去分母

设 $\mu_n\Rightarrow\mu\ne0$ 满足[有限三点能量尾紧](station.md)、$h_n=\mu_n/t_n$ 满足上文的分胞总量前提，$t_n\downarrow0$。再要求 $b_Y(\mu_n)\ge d_0>0$ 在原质量下成立，$Y$ 与 $X$ 的二点核双向常数可比。记 $x_C=Q_X(\infty\mu|_C)$，$H_*(z)$ 是[体位置稿](ambient.md#先固定一枚体窗)的全价，$V_C=A_{\mu-\nu_C}(0)-A_\mu$，假定 $A_\mu$ 有穷。则在相同的层、平移和 $M_C/|\mu|$ 取胞下，有某个 $\lambda_0>0$ 使
$$
    \boxed{\qquad
       \frac{(x_C H_*[\rho_C]-V_C)_+}{M_C}
                           =o_{\Pr}(N^{-\lambda_0}).
     \qquad}                                                        \tag{6}
$$
可以把 $V_C$ 换为只有粗胞费的 $V_C^{\le J}$。这给[体位置稿 (7)](ambient.md)在原质量抽样下的替代。

具体地，先取 $h=s\mu_n$，固定 $J$ 和 $s$ 送 $n\to\infty$，再送 $s\to\infty$。充分晚 $h\le h_n$ 故所需原表上盖保留。对几乎处处的平移，全部所用胞及中心球壁对 $\mu$ 是零测，(1) 的各项用[有限剂量传递 (6)](station.md)及[梯度方向 (2)](../entropy/trace.md)传递，体方向只需把体积加给参考测度。$H_*$ 的 $L^1$ 传递证明只要分盒总荷上盖及各固定层的容量，不要求全局弱荷。对任意有限固定层的饱和读数有同样的分胞能量上盖，由磁荷单调性传递再作有限和。因此 Fatou 给出 (1) 的饱和版，分母记为 $S_C^*$。在梯度中补回 $i>J$ 的代价，只需 $p_i(q)\le C q^2$ 和[自选胞 (4)](../exchange/select.md)的细层计数。即每层胞上的 $x_C\rho_C$ 合量的立方和有几何衰减，$Q_X(\infty\mu|_{P'})$ 用自身层的 $E_i$，由 Hölder 和层平均，所加总费用至多 $C N^{p_0-1}$。这一步也不需要摊开后的等价荷下盖。

对每个粗层 $i$ 先按同一平移的 $i$ 层祖先分组，$\mu(P_i)\le C Q_X(\infty\mu|_{P_i})$，由 $Y$ 活跃条件、容量比较和固定剂量传递。故固定倍覆盖与三数乘积上盖给
$$
             \sum_C M_C S_C^*
                   \le C\left(1+\sum_{i=0}^J E_i^*\right)
                   \le C(1+J)^{p_0},
$$
$E_i^*$ 表该层饱和荷立方和乘 $K_i$，可以取固定参照格或平移平均。于是 $S_C^*>N^{2p_0}$ 的抽样概率趋零，在余下胞上由 (1) 和 Markov 不等式得到 (6)，取 $0<\lambda_0<\lambda-2p_0$。

按二进区间相加，(6) 也可在 $[\sqrt N,N]$ 中按 $1/J$ 归一抽样，减小 $\lambda_0$ 即可。其对 $X$ 的输入只用了每层的总量，没有把未知强球强度设为小量。若 $X=Y,\ A=1-\epsilon Q_X-\Lambda$，证明中只要删除 $m[f],-b[f]$ 两项即可；因此 (6) 仍只是单表条件。
