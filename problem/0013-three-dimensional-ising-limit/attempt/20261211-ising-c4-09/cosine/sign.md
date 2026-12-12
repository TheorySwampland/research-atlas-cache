# 固定符号型下的精确最差配分模

按[差窗极值法](difference.md)和[正虚窗稿 (1)][tube]。此处只用非负键的单色比较作输入。比较图是某些正边子图，补充[全模上盖版本](../signed.md)。以下有限图证明尚待独立审读。

## 可减弱的键与场

给定有限图上的实键 $J$ 和虚部实向量 $w$，符号任意。允许
$$
         K_e=t_e J_e,\quad u_i=s_i w_i,\qquad 0\le t_e,s_i\le1.
$$
每一站、每一键的因子各自选择。$Z_K$ 采用零场归一，$M_K(v)=Z_K(\mathrm i v)$。对每枚自旋符号表 $\xi\in\{-1,1\}^V$，记
$$
           J^\xi_{ij}=(\xi_i\xi_j J_{ij})_+,\qquad
           w^\xi_i=(\xi_i w_i)_+,\qquad a_+=\max(a,0).
$$
若每枚 $w^\xi$ 都在铁磁图 $J^\xi$ 的第一正根之前，则有
$$
     \boxed{\quad
     \min_{K,u}\ \min_{h\in\mathbb R^V}
           \frac{|Z_K(h+\mathrm i u)|}{Z_K(h)}
                    =\min_\xi M_{J^\xi}(w^\xi)>0 .
     \quad}                                                       \tag{1}
$$
式中 $h$ 不受限制，$K$ 为边表。若任一枚 $w^\xi$ 不在首根前，则左边为零。因此这是全体允许减弱下无零的充要条件，同时给实背景最坏时的精确下界。

## 取等与下界

给定 $\xi$，只保留 $\xi_i\xi_j J_{ij}>0$ 的键以及 $\xi_i w_i>0$ 的场。作自旋代换 $\sigma_i\mapsto\xi_i\sigma_i$ 后，在 $h=0$ 得 $M_{J^\xi}(w^\xi)$。若越过首根，取统一缩小倍数回到根即可。

证明下界。按站数归纳，在删去一些站之后，任一余图符号表均可延为原图符号表。由 [删图系数 (2)–(3)][delete]，每个余图的相应正虚窗仍在首根前，右侧最小值不会减小。因此在实背景的钉死边界可用归纳。取 $B=1/\min_\xi M_{J^\xi}(w^\xi)$。

如[差窗稿](difference.md)先将允许的 $s_i$ 限于 $[0,t]$，在第一个可能零点之前极大化
$$
        \frac{Z_K(h)}{|Z_K(h+\mathrm i u)|}
             \exp\big(-\epsilon\sum_e |K_e|\big) .
$$
若最大值大于 $B$，则极大点实背景有限。令 $L$ 为比值的对数，不含惩罚。写 $q_j=\Im\partial_j\log Z_K(h+\mathrm i u)$。由差窗稿 (2) 的同一实坐标论证，$q_j\ne0$。取 $\xi_j=\operatorname{sgn} q_j$，得到
$$
   \partial_{u_j} L=q_j,\qquad
   \partial_{K_{ij}}L=\partial_{h_i h_j}^2 L+q_i q_j,
      \qquad |\partial_{h_i h_j}^2 L|\le |q_i q_j| .
$$
故 $\xi_j w_j<0$ 的站必须 $u_j=0$。若 $K_{ij}\ne0$ 且 $\xi_i\xi_j J_{ij}<0$，沿减弱此键方向 $L$ 的一阶变化非负，惩罚项严格改善，亦矛盾。于是自旋代换后实际图为非负键且不超过 $J^\xi$，实际虚窗非负且不超过 $w^\xi$。由 [正虚窗稿 (1)][tube] 及删图单调性，比值至多 $B$。余下按差窗稿送 $\epsilon\downarrow0$，用统一下界排除第一个可能零点，得到 (1)。

## 单站磁化的符号上盖

在 (1) 的严格范围内，记 $q^\xi_j=\Im\partial_j\log Z_{J^\xi}(\mathrm i w^\xi)$。对每组允许的 $K,u,h$ 有
$$
 -\max_{\xi_j=-1} q^\xi_j\ \le
     \Im\partial_j\log Z_K(h+\mathrm i u)
                           \ \le\ \max_{\xi_j=1} q^\xi_j .          \tag{2}
$$
两个界均能分别取到。确实向正方向增加第 $j$ 个虚部 $s>0$，将新向量 $u+s e_j$ 自身用作未减弱的虚窗。新的比较向量在 $\xi_j=-1$ 时仍逐项不超过 $w^\xi$，在 $\xi_j=1$ 时至多为 $w^\xi+s e_j$。故按 (1) 仍对一切实背景无零，只要
$$
          0\le s<\pi/2-\arctan\max_{\xi_j=1} q^\xi_j
$$
即可，见 [坐标角 (1)](../angle.md)。对单站配分 $A e^{z_j}+B e^{-z_j}$，若一项为零则虚磁化为零。否则如 [坐标角 (4)](../angle.md)，写 $a_j=\tanh(b+\mathrm i\theta)$，$|\theta|<\pi/2$，其中 $b$ 可由本站实场任意平移。若 $\theta$ 大于上式的反正切，则移至 $b=0$ 再增加虚部 $\pi/2-\theta$ 将产生零点，矛盾。负方向同理。取等沿用上一节删去符号不匹配的键与窗之后的代换，本站虚磁化为 $\xi_j q^\xi_j$。

这些公式对给定符号且允许逐项减弱的全类给出最坏情形。若要求保留每个虚部的全部强度和每条原键，不能据此把 (1) 的最差值当作该固定图固定窗的精确值。

[tube]: ../tube.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
