# 任意非负磁源的相对三阶界

这里加强[相对三阶 (4)](relative.md)。第三个位置可以比两个观测点之间的距离近得多。无需为此加上[分段漂移 (4)](record.md)的第二行。

## 条件分解

设有限铁磁 Ising 表加任意实场。$X_i,X_j$ 为自旋乘正数。在 $i,j$ 两处各取一块内部，允许为空，各自含自己的站或把自己的站留在外部。两块互不相交，没有边相连，且都不含对方的站。记外部自旋生成的过滤为 $\mathcal E$，写
$$
  u_i=E[X_i\mid\mathcal E],\qquad u_j=E[X_j\mid\mathcal E],
  \qquad \operatorname{osc} u_i\le M_i,\quad
         \operatorname{osc} u_j\le M_j .
$$
若两站重合，直接把两个站都留在外部。设 $F$ 是非负系数自旋线性组合。则
$$
 \boxed{\quad
    |\kappa(F,X_i,X_j)|
       \le M_j\operatorname{Cov}(F,X_i)
                       +M_i\operatorname{Cov}(F,X_j).
 \quad}                                                            \tag{1}
$$
任一块只用有限的局部图即可。若 $F$ 为两块各自及外部的递增函数之和，允许每项依赖外部和一块内部，同一结论仍成立。

证明。置 $w=E[F\mid\mathcal E]$，$C_i=\operatorname{Cov}(F,X_i\mid\mathcal E)$，$C_j$ 同理。给定 $\mathcal E$，两块独立，$F$ 没有同时含两块内部的项，故
$$
 \begin{split}
  \kappa(F,X_i,X_j)&=\kappa(w,u_i,u_j)\\
   &\quad+E[C_i(u_j-Eu_j)]+E[C_j(u_i-Eu_i)] .
 \end{split}
$$
由条件 FKG，$C_i,C_j\ge0$。$w,u_i,u_j$ 都随外部自旋递增。在两变量各自振幅区间的矩形上，
$$
              M_j u_i+M_i u_j\ \pm (u_i-Eu_i)(u_j-Eu_j)
$$
均为逐坐标非减。故主项绝对值至多 $M_j\operatorname{Cov}(w,u_i)+M_i\operatorname{Cov}(w,u_j)$。再加 $M_j E C_i+M_i E C_j$，用全协方差公式即证 (1)。这种分解尤其保留了来自同一小盒内的源与站的条件协方差。

## 在原格上的形式

采用[无界倍率稿](uniform.md)的层别距离与弱竖键条件。对 $d=d_{i_e j_f}\le C_M h$，若 $d$ 大于充分大固定倍粗格距，取两块由完整粗胞组成的两层小盒，半径与 $d$ 的小固定倍可比。由[局部边界振幅](relative.md#小盒中的弱竖键)，可用 $M_i,M_j\le C_M L_d$。若 $d\lesssim1/R$，直接保留粗站，仍需内盒的细站各用纯细盒，所有粗站留在外部。按[相对三阶 (4)](relative.md)的纯细盒估计，壁面与竖键两者仍给相同上盖。若距离已到相应单胞量级，直接保留该站。于是对任意非负源、任意实场、任意整数倍率有
$$
       |\kappa(F,\Xi_{i,e},\Xi_{j,f})|
           \le C_M L_d\,[\operatorname{Cov}(F,\Xi_{i,e})
                       +\operatorname{Cov}(F,\Xi_{j,f})] .          \tag{2}
$$
只看一张原格时，不需要竖键条件，可用本层的 $L_{e,d}$。有限局部区域加场后，可先取任意充分大的自由宿主，再耗尽到所需无限格边际。

按 $i,j$ 的方向分量展开并取绝对值，若 $D_i=\operatorname{Cov}(F,\Xi_i)$，$l_{ij}$ 用[无界倍率稿](uniform.md)的细胞截断，则
$$
 |\kappa(F,c_i\cdot\Xi_i,c_j'\cdot\Xi_j)|
 \le C_M l_{ij}
   [\|c_j'\|_1\,|c_i|\cdot D_i+\|c_i\|_1\,|c_j'|\cdot D_j] .     \tag{3}
$$
对站权可任意薄、源可随当前路径变化的情形同样成立，只须计算后验时把源固定。于是[分段漂移 (6)](record.md)中的方括号可以直接换成一，不再使用 $J(s)$ 的下尾控制源的局部费用。第一段中同样可删去所有 $\lambda_h/J(s)$ 项。

对[相对三阶 (1)–(3)](relative.md)的应用，$F$ 可以换成任意固定有限非负磁源。方差证明不变，(2) 的两项各保留一份小盒权，另一份求行和至多 $C h^3 L_h$，再除两份单位即可。所得倾斜尾界也不要求小盒与源相交。

本页为条件数学证明，(1) 只用有限图，(2)–(3) 的振幅估计沿用原格候选输入。
