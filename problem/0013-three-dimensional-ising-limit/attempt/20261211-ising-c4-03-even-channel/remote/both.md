# 非真空的两腿各有一个外横轴

ising-max-03，Lacia。沿用[慢倍率 (1)–(4)](slow.md)、[角频稿末段](angle.md#变尺度强紧的一个二择)、[分腿 (1)–(2)](column.md)、t16w [宏观零旋转 (1)–(3)][tilt]（`84de1b03`）及各自实际切线与候选前提。还使用[分裂振子 (3) 后](../cone/split.md)的逐实际切线外轴。记 $\mathcal T=P\mathcal T_n$，原单位 $2ab=k^2+M^2$、$Q=b(Y^2+\Lambda^2)$，第一腿内、第二腿外。

## 纵动量归属

取 $z=[z_i]\in\mathcal T$ 为单位波，$\mathcal V$ 是预先指定含 $z$ 的可分闭子空间。在[慢倍率稿](slow.md)选一份好倍率，对 $\mathcal V$ 用同一收缩列给出等距
$$
      \mathcal C:\mathcal V\longrightarrow
                    \prod_\omega(\mathcal H_i\otimes\mathcal H_i),
                 \qquad \mathcal C z=\zeta=[\zeta_i].
$$
确实给稠密表取公共内外圈，按分腿稿 (1) 对每一份及其有限线性组合渐近保范，收缩性补完即可。记 $p_{j,i}$ 为第 $j$ 腿上原列真空投影。写 $a_\Sigma,b_\Sigma,Q_\Sigma$ 表两份相应的和，带 $i$ 时为逐项和。由几何交织有
$$
     \boxed{\qquad
         \operatorname{law}_{\zeta}(a_\Sigma,b_\Sigma)
                =\operatorname{law}_z(a,b),\qquad
           b_2=0,\qquad b_1=b_\Sigma\quad\text{于 }\zeta .
                    \qquad}                                        \tag{1}
$$
后两式按联合谱支撑，$b_2=0$ 指原单位的极限，绝不表示第二腿在原真空上。

具体用[分腿 (2)](column.md)处理原单位任意有界平移列，包括趋零参数列。这些变换在宏观 $(u,v_{\rm lab}/R_i^2,y_{\rm lab}/R_i)$ 中均有界。两腿总平移有原单位一致小参数连续模，给出总能量谱紧，两份分别紧，由固定参数矩阵元得到 (1) 首式。由 t16w 宏观零旋转稿 (3)，对任意 $\epsilon>0$，
$$
      \|\mathbf1_{\{R_i^2 b_{2,i}>\epsilon a_{2,i}\}}\zeta_i\|
                                       \longrightarrow_\omega0 .
$$
该式的输入仅为 $\mathcal T$ 和所取空环，**不需要** $\ker A$。第二份 $a_{2,i}$ 紧，因此 $R_i^2 b_{2,i}$ 在此波上也趋零，得 (1)。若 $\mathcal V$ 对原 $b$ 平移不变，等价地有
$e^{it b_1}\mathcal C=\mathcal C e^{it b}$，因为原列总平移的真酉交织已成立。

若 $z$ 支在 $b>0$，则 $\|p_{1,i}\zeta_i\|\to_\omega0$，由 (1) 先在零附近取一枚固定连续上窗再缩点。若 $z\perp\mathcal H_X$，可先用[角频稿末段](angle.md)的热紧性选择 $D_i\to_\omega\infty$，要求好倍率不超过 $D_i$，则 $\|p_{2,i}\zeta_i\|\to_\omega0$。该末段只用弱零、原能量谱紧和已知空环。确实 $p_{2,i}$ 给只读内盘的行平均，分腿等距对行平均的内积与原 $z_i$ 对同一内盘波的内积相差 $o(1)$，由无条件密度比。原文用了 $\mathcal E$ 取得空环，这里改用慢倍率稿。选 $D_i$ 可以先于 $\mathcal V$ 中其余波的任何倍率选择。综上，
$$
       \boxed{\quad
          b>0,\ z\perp\mathcal H_X
          \quad\Longrightarrow\quad
           \|\zeta_i-(1-p_{1,i})(1-p_{2,i})\zeta_i\|
                                      \longrightarrow_\omega0
          \quad\text{于上述慢倍率}.
                \quad}                                              \tag{2}
$$

## 横轴下界

现在只要求 (2) 右侧、$a_{\Sigma,i}$ 和 $Q_{\Sigma,i}$ 在 $\zeta$ 上各自谱紧。则在极限型上，
$$
      \boxed{\qquad
         \|\sqrt{a_\Sigma}\,\zeta\|^2+
                   \tfrac12\|\sqrt{Q_\Sigma}\,\zeta\|^2
                                           \ge\|\zeta\|^2 .
                \qquad}                                             \tag{3}
$$
这里不将逐项一阶矩的下界沿错误的半连续方向传递。逐项投到两腿都非真空，保留同一超积向量。在第 $j$ 腿的 $b_{j,i}>0$ 分解上取
$$
        P_{j,i}=k_{j,i}/\sqrt{b_{j,i}},\qquad
                     X_{j,i}=\sqrt{b_{j,i}}\,Y_{j,i}.
$$
逐项无非真空的零射线谱。由外标架 $Y=i\partial_k$，这是一对标准 Weyl 生成元，即使 $b_{2,i}$ 正趋零亦然。有
$$
       \sum_j P_{j,i}^2\le 2a_{\Sigma,i},\qquad
              \sum_j X_{j,i}^2\le Q_{\Sigma,i}.
$$
每列横变量与本式右边强对易。故各轴在 $\zeta$ 上分别谱紧。在同一条不等式中读相应的联合概率极限，得到
$$
      \sum_j\|P_j\zeta\|^2\le2\|\sqrt{a_\Sigma}\zeta\|^2,\qquad
             \sum_j\|X_j\zeta\|^2\le\|\sqrt{Q_\Sigma}\zeta\|^2.
$$
可先对连续有界紧支函数取联合极限，再用闭谱条件和单调截断。若右边均有限，Weyl 关系使四个轴的酉共同保留各自连续向量的交，在此交上仍有标准 Weyl 关系。对 $\zeta$ 用
$2\|P_j\zeta\|\|X_j\zeta\|\ge\|\zeta\|^2$，可在两个参数的交换差中分别除以参数再趋零，不要求乘积算子域。逐轴相加即得 (3)。

## 接口

因此若针对给定 $z$ 能先选可分 $\mathcal V$，使好倍率的等距另满足
$$
 \boxed{\quad
     Q_{\Sigma,i}\text{ 于 }\zeta\text{ 谱紧},\qquad
                  \|\sqrt{Q_\Sigma}\,\zeta\|^2\le\|\sqrt Q\,z\|^2 ,
       \quad}                                                       \tag{4}
$$
则对 $\mathcal T\cap\mathcal H_X^\perp$ 内支在 $b>0$ 的该波，有
$$
                    h[z]\ge\|z\|^2,\qquad h=a+Q/2 .                 \tag{5}
$$
此处仅需单侧谱比较，不需两份能量逐点相加为原能量，也无需每腿的纵推进有单独连续模。(4) 是 t16w 双腿模图步骤要给的输入。没有把 [对楔检验 (1)](dual.md) 的两份余量共同核结论用于一般 $\mathcal T$。

[tilt]: ../../20261211-conformal-locality/marginal/tilt.md
