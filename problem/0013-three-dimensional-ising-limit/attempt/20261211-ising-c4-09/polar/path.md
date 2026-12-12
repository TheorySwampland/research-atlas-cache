# 分离胞上的三个外场导数共用同一份衰减

本页给[连续价格](../price.md)涉及的路径变差做磁模型一侧的传递。采用 t13v [内外组乘法 (5)–(6)][cut]、[有序投影 (1)][order]、[实场删除 (2)][delete]及[正硬钉损失 (1)](deletion.md)。路径变差本身不足以控制条件均值变差，见[连续价格反例 (3)](../price.md)。

## 一次通过空环

先用[顶点稿](../vertex.md)的原格记号，单位 $u=1/g_R$。$i$ 在 $B_r(x)$ 内，$H$ 为该盒内的任意正场，$W$ 是 $B_L(x)$ 外的正场，允许硬钉，$1\le r\ll L$。非负概率探针 $f$ 在 $B_L(x)$ 外，距 $x$ 至少 $cR$，并与 $H,W$ 的所有站均隔开至少 $cR$。它是一枚固定有界紧支物理概率密度的格胞权，故 $u^2G(f,f)$ 有共同上界。置
$$
       P_i(H)=(b_i(H), c_i(H),\ell_i(H)),
          \qquad b_i=\partial_i Q,\quad c_i=\partial_i m_f,\quad
                            \ell_i=-\partial_i b_f .
$$
$\partial_i$ 对应本站真实剂量增量 $u$，$Q$ 为原格磁荷除以 $u$，$m_f$ 含 $u$。则有某一 $\gamma>0$ 使
$$
       \boxed{\quad
          P_i(H+W)=b_i(H) P_x(W)+O((r/L)^\gamma).
         \quad}                                                     \tag{1}
$$
常数只依分离几何及探针的固定上盖。$H$ 不必在 $i$ 留空。只在把导数换成 $p_i=\tanh h_i$ 坐标时需另用单站分式。

### 第一、二项

第一项由[乘法 (5)][cut]，中心稍移后用同稿 (6)。第二项还可在任一 $j$ 离 $x$ 至少 $L$ 的位置作相对比较：
$$
   \big|\Gamma_{H+W}(i,j)-b_i(H)\Gamma_W(x,j)\big|
                \le C(r/L)^\eta\Gamma_W(x,j).                      \tag{2}
$$
具体地写 $T$ 为 $H$ 的归一权，$F=(\sigma_i-E_H\sigma_i)T$，$\nu$ 为 $W$ 下的期望。于是
$$
     \Gamma_{H+W}(i,j)=
          \frac{\operatorname{Cov}_\nu(F,\sigma_j)}{\nu T}
        -\frac{\nu F\operatorname{Cov}_\nu(T,\sigma_j)}{(\nu T)^2}.
$$
按[内外组证明][cut]首先把 $F,T$ 投到半径 $C_0 r$ 的界面，$i$ 到该界面仍有固定比例的距离。前者一次绝对矩至多 $C g_r$，均值零，磁荷 $b_i(H)$；后者一次矩为一，磁荷至多 $C/g_r$。$|\nu F|\le C g_L$，$|\nu T-1|\le Cg_L/g_r$。这些估计只用固定的盒比及任意实场的边界影响比较，允许 $H$ 非均匀和已钉。由[有序投影 (1)][order]，对 $T$ 的协方差有上盖 $C\Gamma_W(x,j)/g_r$，对 $F$ 则有
$$
        |\operatorname{Cov}_\nu(F,\sigma_j)-b_i(H)\Gamma_W(x,j)|
          \le C(r/L)^\eta\Gamma_W(x,j).
$$
只需将给定 $j$ 正负的外界面按 FKG 有序配对。代回即得 (2)。再乘 $u^2 f_j$ 求和，右端的归一化未扰动二点有固定上盖，给出第二项。

### 第三项

将第一项用于 $W+s u f$，$0\le s\le1$。对两边的 $b_i$ 或 $b_x$，沿 $s$ 的二阶导数一致有界。确实在有限自由宿主上先对归一二点比使用[双流删除 (2)][delete]。二阶导在被积式中多出
$$
              4(m_f-m_f^{D})^2-2(\Gamma_{ff}-\Gamma_{ff}^{D}),
$$
其中 $D$ 为删图，$m_f$ 含 $u$，$\Gamma_{ff}$ 含 $u^2$。正场下删图磁化由 GKS 上盖到原磁化，原磁化在零参数时由分离空盒控制，增加 $s u f$ 后最多再加 $u^2 G(f,f)$。两图的协方差分别由同一个 $u^2G(f,f)$ 上盖。故二阶导数一致有界，亦可直接以割线误差传递至无限体积和远端。沿 $s$ 作长度 $(r/L)^{\eta/2}$ 的右差，比较两边的一阶导，即得 (1) 第三项。无需在任意背景下使用相对导数的全纯延拓。

## 一条路径

令一个胞分层排列。第 $n$ 层任一胞 $C$ 在半径 $r_n$ 的球内，中心 $x_C$，本胞以外的全部源距 $x_C$ 至少为 $L_n\gg r_n$，探针满足上一节的分离条件。上层与下层都用同一份正场。写
$$
        A_C=P_{x_C}(h|_{C^c}),\qquad
        \beta_{D,C}=b_{x_D}(h|_{C\setminus D})
$$
其中 $D$ 是 $C$ 的一个子胞。中心可取胞内任意一站，若需逐路径读取，允许在各层的当前胞取该路径的实际观察站。由 (1)
$$
   A_D=\beta_{D,C} A_C+O((r_n/L_n)^\gamma),
                    \qquad 0\le\beta_{D,C}\le1 .                   \tag{3}
$$
因三项均非负且有共同上盖，沿任一路径的各项正变差至多为这些误差之和，负变差再多初始上界。尤其当 $\sum (r_n/L_n)^\gamma<\infty$ 时，全路径的总变差有同一常数上界。

写 $\mu=u^{-1}\sum_i \tanh h_i\,\delta_{i/R}$ 为物理质量。对给定路径选位置 $z$ 在所有所用胞内，并使 $x_D=z$。由[正硬钉损失 (1)](deletion.md)，一腿送到无穷远，用任一交叉配对积上盖，
$$
      1-\beta_{D,C}\le
         C\sum_{i,j\in C\setminus D}
                q_{\max(1,|i-z|,|j-z|)}
                              \tanh h_i\tanh h_j .                  \tag{4}
$$
在一条路径上，各层右端使用的源站组互不交。故从第 $n$ 层起的总和至多为
$$
            C\sum_{l:2^l\le C_0 r_n}
                  q_{2^l}\left(\sum_{i\in B_{2^l}(z)\cap C_n}
                                        \tanh h_i\right)^2 ,
$$
$r_n$ 缩小时这是局部平方势尾。取物理量记号后，$q_{2^l}$ 要乘 $u^2$，括号内改为对应 $\mu$。若终端再加回最后一个胞的场，同一论证给终端响应与外部预测的差由局部势尾和投影误差控制。

有理分离几何上的连续版本可先固定有限层、固定非负光滑窗与观察站的窄平滑，送格宽再作磨光和分层。只在实际取得各层读数及最后响应的同一收敛列上使用 (3)–(4)。这里没有以这些逐路径估计替代价格稿的条件均值鞅估计。

[cut]: ../../20261211-ising-kac-fold/cutoff.md
[order]: ../../20261211-ising-kac-fold/extremal/order.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
