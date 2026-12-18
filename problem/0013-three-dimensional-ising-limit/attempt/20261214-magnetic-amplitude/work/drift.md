# 半径平方前后的归一磁矩差

本页用[一步响应](step.md)、[方向稿](tangent.md)的前件，不用横面和或最近邻剪切的定标。仍取固定分离的非负参考双窗，$F_R(\mathbf h)$ 为一步稿的归一磁矩，现在以下标表示实际半径。$\mathcal L_v$ 用[分离窗响应 (6)](contact.md)。

**结论。** 要么全部固定组分离磁矩都以正幂速度趋于极限，且纯幂成立，要么存在 $0<\kappa\le1$，$b>0$ 和单位向量 $u\in E$ 使
$$
 \boxed{\displaystyle
  F_R(\mathbf h)=F_*(\mathbf h)+
       b(\log B)^\kappa(\log R)^{-\kappa}\,
                     \mathcal L_u(\mathbf h)+o((\log R)^{-\kappa}) .} \tag{1}
$$
这里 $F_*=S(\mathbf h)S(\mathbf p)^{-n/2}$，每组固定分离窗都使用同一份 $b,\kappa,u$。固定端可选有限组，使至少一项系数非零。因此有固定有限表 $\mathcal P$ 使
$$
 \boxed{\displaystyle
  \liminf_{R\to\infty}(\log R)
       \max_{\mathbf h\in\mathcal P}
                      |F_{R^2}(\mathbf h)-F_R(\mathbf h)|=0
            \quad\Longrightarrow\quad\text{纯幂}.}                  \tag{2}
$$
此处不需要输入 $\Delta$ 或 $F_*$，倍率二次方也可改为 $R^\lambda$，$\lambda>0,\lambda\ne1$。若不想预选有限表，可逐项要求 (2)，允许**不同窗使用不同列**。沿一列的 $o(1/\log R)$ 足够，$O(1/\log R)$ 不足以排掉 $\ell=3$ 的慢支。这里 $\ell$ 是[方向稿](tangent.md)中由势决定的有理数。

## 与固定端比较

快支对几何格距用[固定倍率变差 (1)][bound]从无穷远求和即可，紧倍率同步改变全部窗有一致上盖。标记的位置偏移用光滑性和 Wick 上盖支付，故得快支结论。

慢支沿 $R_j=R_0 B^j$，$r_j=|x_j|\sim b j^{-\kappa}$。对每个固定整数 $l$，
$$
             q_{j+l}/r_j\to u,\qquad
             \|q_{j+l}\|/r_j\le C_\epsilon e^{\epsilon |l|} .
$$
第一式因双曲图为二次小及[跟踪 (8)](jet.md)。第二式只限已有的迭代指标。以固定端为另一条轨道，重复[一步稿 (7)](step.md)的正反向压缩。本次分母为 $r_j$，相减对象为常值序列。得
$$
  \frac{V_{j+l}-V(0)}{r_j}\to DV(0)[u],\quad
  \frac{\nu_{j+l}-\nu_*}{r_j}\to D\omega(0)[u],\quad
  \frac{d_{j+l}-\Gamma(0)}{r_j}\to D\Gamma(0)[u] .
$$
各商在所有已有的偏移 $l$ 上也有 $C_\epsilon e^{\epsilon|l|}$ 盖。以[一步稿 (4)](step.md)减去固定端的无限展开，(5) 中任意大的幂付清以上上盖及分母增益，故
$$
                 (T_j-T_*)/r_j\longrightarrow T'_u .
$$
只截到 $l\le j$ 留下的尾任意指数小。由该稿 (6) 和原格恢复，$F_{R_j}-F_*=r_j\mathcal L_u+o(r_j)$。


给 $R/R_j\in[1,B]$，同时换测试与参考窗，$h^\lambda(x)=\lambda^{-3}h(x/\lambda)$。上述各式一致于这个紧族，因每个固定深度上的收敛在收敛窗列上仍成立，分离距离统一有正下界。$\mathcal L_u$ 在全部窗同步换元时不变，挖孔半径换元产生的常数按腿数抵消。这给 (1)。取两份步长的差，(1) 右端的系数乘 $\lambda^{-\kappa}-1\ne0$。由[整体检出](contact.md)，至少一个窗口组速度不能为零，故 (2) 迫快支。

## 从原格不预先输入指数的读法

若 $c(u)\ne0$，一张双窗就足以测到这一支。对任意固定 $\lambda>0,\lambda\ne1$，$D(R)=E M_R(p_1)M_R(p_2)$，写
$$
   A_\lambda(R)=\frac{\log D(R)-\log D(\lambda R)}{2\log\lambda}.
$$
由 (1) 及[倍率导数 (7)](contact.md)，
$$
           A_\lambda(R)=\Delta-
              4\pi b(\log B)^\kappa c(u)(\log R)^{-\kappa}
                        +o((\log R)^{-\kappa}) .                   \tag{3}
$$
这也给同一 $\kappa$ 下 $A_\lambda(R^2)-A_\lambda(R)$ 的首项。若碰到零系数，(3) 只能判到这一阶。对[四次对数检验](layer.md)的正有限分支，令 $\beta=-2c(u)/C(u,u,u)$，便有
$$
               \lim_{R\to\infty}2\log R\,
                         (A_\lambda(R^2)-A_\lambda(R))=\beta .
$$
这个公式测的是第一个对数幂。即使等于零，[第二个对数](angle.md)仍可能有贡献。

[bound]: ../../20261211-ising-c4-07-radial-comparison/orbit/length.md
