# 磁指数代数的二次时钟谱截断

本端 ising-c4-07，Lacia。采用[磁面矩阵 (1)–(5)](matrix.md)、[伸缩配对 (3)、(7)](dilation.md)、[物理谱尾 (3)–(6)](frequency.md)、[变高度 (1)–(4)](diagonal.md)、[热流上确界 (1)](../exterior/ultracontract.md)及其候选前提。本页将磁线性窗的矩阵极限扩展到总张代数。代价是输出能量截断放慢。

真面二次空间保留常数，$G_s=e^{-sB}$，$\Pi_L=\mathbf1_{[0,L]}(B)$，$B=L_w$，$w=1+|y|^2$，$A$ 是物理传递的生成元。取任意光滑紧支实面窗 $f$，$E=\exp(i\xi(f))$，
$$
 \mathsf D E=i E \big(\xi(-\operatorname{div}(y f))+ V(f)\big).
$$
采用双线性配对，
$$
   \mathcal C(F,Z)=(BF,AZ)-(AF,BZ)
                             \qquad (F,Z\in\operatorname{Dom}B).
$$

## 结论

令 $L(s)\to\infty$ 且 $L(s)=o((\log(1/s))^{3/2})$。在全部二次空间定义有界算子 $D^{[s]}$，由
$$
     (Z,D^{[s]} F)=\tfrac12\mathcal C(G_s F,\Pi_{L(s)}Z).
$$
其矩阵是[磁面矩阵 (3)](matrix.md)第一式将左侧 $e^{-s\lambda_m}$ 换成 $\mathbf1_{\lambda_m\le L(s)}$。有
$$
 \boxed{\qquad D^{[s]} E\longrightarrow\mathsf D E
                         \quad\text{于 }L^2(\pi),\quad s\downarrow0 .
       \qquad}                                                     \tag{1}
$$
因此在由全部这种 $E$ 张成的稠密代数上，极限给出 t16x [磁面伸缩 (4)](../../20261211-ising-kac-fold/generator/velocity.md)的可闭反对称导子。对每个 $s$ 的两侧平滑不同，未断言 $D^{[s]}$ 自身反对称。

## 不经过物理高度比较的链式近似

记 $Y_s=Y_s(f)$、$\mathcal R_s=\mathcal R_s(f)$ 如[变高度稿](diagonal.md)，$\mathcal E_s=\exp(iY_s)$。对每个固定 $j<\infty$ 有
$$
 \begin{aligned}
   \|A Y_s\|+\|B Y_s\| &\le C_f s^{-\beta},\\
   \left\|\int w|DY_s|^2dM\right\|_{L^j(\pi)}
                     &\le C_{f,j}s^{1-2\beta},\qquad 0<s\le1 .
 \end{aligned}                                                       \tag{2}
$$
首行对 $A$ 由[变高度 (3)](diagonal.md)的 Fourier 展开和等高窗的 $\|A X_t(h)\|\le C_K g(t)\|h\|_\infty$，参照[伸缩配对 (7)](dilation.md)。按 $q$ 分部时出现的 $(s A)^m$ 可在保留半高后按谱上盖支付。再用 $\mathcal R_s$ 的界得 $B$ 一项。第二行在固定紧区同[伸缩配对 (7)](dilation.md)的网格证明。因为高度介于 $s$ 与 $C_f s$，每个点的标记响应都只用同一尺度的正低窗作比较，保持卷积上盖。大环 $J_R$ 上按[伸缩配对 (9)](dilation.md)证明中的远端比较有 $|D Y_s|\le C_f g(s)(s/R)^p b_R$，$b_R$ 为高度 $R$ 的归一正参考梯度。故加权能量在各阶范数有 $C_{f,j}s^{2p-2\beta} R^{1-2p}$ 上盖，可和。对 $\mathcal E_s$ 应用链式法则，
$$
       (\partial_s+B)\mathcal E_s
               =\mathcal E_s \left(i\mathcal R_s+\int w|D Y_s|^2dM\right).
$$
确实 $Y_s$ 属于算子域，(2) 给二次可积的平方梯度，先对有界型域测试。$s\downarrow0$ 有 $\mathcal E_s\to E$ 强。因此用 Duhamel 和半阶谱界，记 $F_s=G_s E-\mathcal E_s$，得到
$$
 \boxed{\quad
      \|(1+B)^{1/2}F_s\|\le C_f s^\delta,\qquad
      \|(1+B)F_s\|\le C_f/s,\qquad
                       \delta=3/2-2\beta>0.
       \quad}                                                     \tag{3}
$$
第二项直接分别估两项，无需时间端点的奇异积分。

## 反对称配对的误差

令 $\mathcal N(Z)=\|BZ\|+\|Z\|_\infty$。对有界 $Z\in\operatorname{Dom}B$ 有
$$
    |\mathcal C(F_s,Z)|
        \le C_f\,s^\delta (1+|\log s|)^{1+\beta_*}\mathcal N(Z),
               \qquad 0<s\le1/2 ,                                 \tag{4}
$$
其中 $\beta_*<1/2$ 同[物理谱尾稿](frequency.md)。先归一 $\mathcal N(Z)\le1$。写 $U=\sqrt w D F_s,\ T=\sqrt w D Z$，则
$$
    \|U\|\le C_f s^\delta,\qquad
     \mathfrak h(U)^{1/2}\le C_f/s,\qquad
     \|T\|+\mathfrak h(T)^{1/2}\le C
$$
由共同图。[物理谱尾 (4)](frequency.md)的逐环重权对 $T$ 同样成立，因证明只用 $Z$ 的有限高矩与 $A$ 图上盖。按[伸缩配对 (3)](dilation.md)合并差。相距 $d\ge s^6$ 的位置按[物理谱尾 (5)–(6)](frequency.md)逐环求和，只须把 $\|U\|\le C\sqrt E$ 换为 $C_f s^\delta$，对数改为 $1+|\log s|$。对 $d<s^6$ 以 $\omega=(w_z-w_y)/\sqrt{w_z w_y}$，该稿近距离的跳率估计给
$$
      \int_{d<h} k\,\omega^2 |U_z|^2d\nu
               \le C(h^2\mathfrak h(U)+h\|U\|^2)
$$
及对 $T$ 的相同式。取 $h=s^6$。未乘 $\omega$ 的一份跳差由联合型和二次量控制。故总费用至多 $C_f(s^{-1}\sqrt h+h/s+\sqrt h\,s^\delta)$，得 (4)。

同一个证明还给
$$
  |\mathcal C(F,Z)|\le C_\epsilon
        \|(1+B)^{1/2+\epsilon} F\|\,\mathcal N(Z)
                         \qquad(F\in\operatorname{Dom}B,\ \epsilon>0).
                                                                    \tag{5}
$$
只需按 $B$ 的二幂谱段逐段使用[物理谱尾 (1) 的证明](frequency.md)，每档费用为 $\sqrt E(1+\log E)^{1+\beta_*}$ 乘该档范数。在 (4) 保留对数，便不用插值。

## 取强极限

仍取有界 $Z\in\operatorname{Dom}B$，置 $U_s=i\mathcal E_s Z$。同[伸缩配对 (4)](dilation.md)，反对称差中乘积链式法则的附加项相消，故由[变高度稿](diagonal.md)给
$$
 \begin{aligned}
    \mathcal C(\mathcal E_s,Z)
           &=\mathcal C(Y_s,U_s)\\
           &=(\mathcal R_s,A U_s)
                      +(\mathcal R_s'(f/w),U_s).
 \end{aligned}                                                       \tag{6}
$$
为免混淆，首项取 $\mathcal R_s(f)$，末项的导数取窗 $f/w$。$U_s$ 仍在 $B$ 算子域，且 $\|A U_s\|+\|B U_s\|\le C_f s^{-\beta}\mathcal N(Z)$。确实乘积的两项分别由共同图及 (2) 控制，混合能量按逐记录的 Cauchy、[物理谱尾 (4)](frequency.md)与 (2) 证明中同一远环的可和余量支付。

取 $Z=\Pi_{L(s)} Z_0$，$\|Z_0\|\le1$。按[热流上确界 (1)](../exterior/ultracontract.md)，$\mathcal N(Z)\le \exp(C(1+L(s)^{2/3}))=s^{-o(1)}$，故 (4) 和 (6) 首项费用一致趋零。末项对应的向量是
$$
           \Pi_{L(s)} i\mathcal E_s\,\mathcal R_s'(f/w)
                       \longrightarrow 2 i E\,\mathsf D\xi(f)
$$
于二次空间。此步仅用乘子的有界及依概率收敛和[变高度 (1)](diagonal.md)的强极限，不须给强极限指定速率，也不将其误差乘上 $\mathcal N(Z)$。结合 (4) 及定义的 $1/2$，证 (1)。

(1) 没有给 $D^{[s]}$ 的统一图上盖或其伴随的同域极限，未用于断言幺正群实现。这里的磁指数域与 t16w [正高度切向生成元](../../20261211-conformal-locality/choice/comparison/generator.md)所用的域不同。
