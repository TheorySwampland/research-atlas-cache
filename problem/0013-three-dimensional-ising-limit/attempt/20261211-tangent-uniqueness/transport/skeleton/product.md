# 标记试验的乘积下盖与二次首项的系数

采用[单次复制 (1)–(11)](decision.md)、[三槽对称化 (1)–(7)](symmetry.md)、[二阶矩阵迭代 (1)、(5)](gram.md)和[整数标签 (1)–(9)](walk.md)的候选输入。三维精确临界单位最近邻零场无限自由态，固定倍率 $k$ 和一对共同极限 $X,Y$，$b_{kR}/b_R\to\lambda>0$。各次复制用同一立方。写 $d_X,d_Y$ 为两层立方平均按各自磁场单位计的方差，$T_i=-D^3 Q_i(0)$ 为相应的负三次磁荷导数张量，$\kappa_i=\|T_i\|_2^2/6$。为免与[行和稿 (1)](fisher.md)的总强度混淆，$T_i$ 在本页仅为张量，$i=X,Y$。

## 可同时选择的原格表

取 $\delta\downarrow0$，$j=j(\delta)$ 满足
$$
              t=j\delta^2\to\infty,\qquad
                  t\le C_0\log(1/\delta),
$$
$C_0$ 任意预给常数。起点为一对真站。先作一次强度比 $q_1=\delta$ 的规则复制，再作 $j$ 次强度比 $q_i=1+\delta$ 的复制，所得表记作 $E$。最后再作一次强度比一的常权复制得 $E'$，末层粗格半宽参数为 $R'$，标数为 $M'$。每一终深可重选整批半径。本页的强度比指 $N b_R^2/b_{\rm old}^2$ 的本步极限，不是几何半径比。实源 $f$ 按[一次复制 (3)](decision.md)选取。

则可以选择原格表使
$$
 \boxed{\quad
   \limsup_{\delta\downarrow0}
   \frac{-\log\mathcal J_*(E)}{j\delta^2}
        \le \frac{\kappa_X}{24d_X^2}+\frac{\kappa_Y}{24d_Y^2},
       \qquad
      \frac{J_f(E')}{M' b_{R'}}\asymp\mathcal J_*(E).
 \quad}                                                            \tag{1}
$$
若二点已经不同，选足够大立方，左边改为下极限有严格正下盖。一般 $2m+1$ 阶足以分辨时的反向估计是 $\mathcal J_*(E)\le C\exp(-c j\delta^{2m})$。小剂量首步用来避免最初实际自旋测量太强，不要在同一公式中将它误作 $1+\delta$。相比[行和亏损 (2)–(3)](fisher.md)所给的独立单层几何平均，(1) 中的系数从 $1/4$ 降到 $1/24$，本页只对指定剂量和深度选择作此比较。

## 实际 Gram 递推与一个求和恒等式

每步取[一次复制稿](decision.md)的 $H$，在逐次大半径极限中依次记为 $H_1,\ldots,H_{j+1}$。此处给的是**输入**报告矩阵，下一矩阵再乘新的 $1+\delta$。于是
$$
 H_1=\frac{\delta}2
       \begin{pmatrix}1&\lambda\\\lambda&\lambda^2\end{pmatrix},
            \qquad H_{l+1}=(1+\delta)\mathcal G(H_l).
                                                                    \tag{2}
$$
这里两层报告用和而非差。可用第二层全翻号把跨层元改成相反数，故[二阶矩阵稿](gram.md)的相应结果适用。具体地，起点 $F_X=F_Y=(x+y)/2$。对任一固定有限旧表用[差表实现 (1)–(2)](gram-table.md)的证明，擦除率改为一，中心按[平移分数稿 (2)](score.md)取整，矩阵乘本步强度比。远端测试通过整表双向转换，不需要最优费用的函数类稠密性。因此 (2) 给出各步归一磁荷二次矩的迭代极限。所有 $j,\delta$ 先固定后做每一步极限。

由 $\|\mathcal G(H)\|\le\|H\|-c\|H\|^2$，取 $\delta$ 足够小，有 $\sup_l\|H_l\|\le C\delta$。记 $a_{l,i}=(H_l)_{ii}$，$z_l=(H_l)_{XY}$，$i'$ 表另层。由[矩阵展开 (5)](gram.md)，
$$
  a_{l+1,i}=a_{l,i}+\delta a_{l,i}-
                  d_i a_{l,i}^2-d_{i'} z_l^2+O(\delta^3).
$$
对 $l=1,\ldots,j$ 求和，首末差为 $O(\delta)$，配方得
$$
 \boxed{\quad
   \sum_{l\le j} a_{l,i}^2+
   \sum_{l\le j}(a_{l,i}-\delta/d_i)^2+
            2(d_{i'}/d_i)\sum_{l\le j} z_l^2
              = j\delta^2/d_i^2+O(j\delta^3+\delta).
 \quad}                                                            \tag{3}
$$
在末尾再纳入 $l=j+1$ 只增加 $O(\delta^2)$。

## 乘积试验

每步用[对称化 (5)](symmetry.md)的 $\tilde p_{X,z},\tilde p_{Y,z}$，视为关于位置和白噪声乘积参考 $dz\,d\Gamma$ 的两份概率密度，简记 $p_l,q_l'$。它们取自**实际**各步表，先不送极限。对不同步取独立参考。这是用来评价下盖的概率试验，不声称不同尺度原站记录独立。可依次选择各步，使各自的报告输入矩阵与 (2) 任意接近，同时保留张量估计及费用误差。具体按每终深固定有限项，令每一步 (5) 中的 $o(1)$ 至多 $\delta^{b_0}$，$b_0\ge4$ 为预选整数。按[一次复制 (1)](decision.md)的凹函数，起点单对真站时恰有 $\mathfrak J(a,b)=\min(a,b)$，因为两层对和表读数完全对称，允许全部常数斜率。反复使用[对称化 (5)](symmetry.md)即得
$$
        \mathcal J_*(E)
          \ge E\min\left(\prod_l p_l,\prod_l q_l'\right)
                                        -C_{b_0}(j+1)\delta^{b_0}.
                                                                    \tag{4}
$$
各步加性误差只支付两侧入参之和，其余各步的相应概率密度积分恰为一。

下面算清楚 (4) 中的常数。写 $p=p_l,q=q_l',\,D_l^2=E(p-q)^2$。由[对称化 (3)、(5)](symmetry.md)的证明有 $\|p-1\|_4+\|q-1\|_4\le C\delta$。置
$$
      A_l=E\sqrt{p q},\qquad
        d\Pi_l=A_l^{-1}\sqrt{p q}\,dz\,d\Gamma,\qquad
          L_l=\log(p/q) .
$$
在 $pq=0$ 处将 $L_l$ 定为零。由二阶 Taylor 展开，
$$
      -\log A_l=\tfrac18 D_l^2+O(\delta^3),\quad
            E_{\Pi_l} L_l=O(\delta^3),\quad
            E_{\Pi_l} L_l^2=O(\delta^2).                            \tag{5}
$$
具体地，在 $1/2\le p,q\le3/2$ 上，
$\sqrt{pq}=(p+q)/2-(p-q)^2/8+O((|p-1|+|q-1|)^3)$，
$\sqrt{pq}L_l=p-q+O((|p-1|+|q-1|)^3)$。
余集概率 $O(\delta^4)$，用 $\sqrt{pq}(1+|L_l|^2)\le C(p+q)$ 和四阶估计，所需各项在余集贡献 $O(\delta^4)$。特别地这里不要求任一密度有负矩。

取 $\Pi=\bigotimes_l\Pi_l$，则
$$
 \begin{split}
   E\min\left(\prod_l p_l,\prod_l q_l'\right)
      &=\left(\prod_l A_l\right)
                       E_\Pi\exp\!\left[-\tfrac12|\sum_l L_l|\right]\\
      &\ge\exp\left[-\tfrac18\sum_l D_l^2
                              -C(j\delta^3+\sqrt{j\delta^2})\right].
 \end{split}                                                       \tag{6}
$$
这里用了独立方差相加、Cauchy 与 Jensen。未用平方亲和度下盖，它会在指数上多损一个二。

## 系数及严格性

按[对称化 (6)](symmetry.md)，各步使矩阵与投影张量的极限误差充分小后，
$$
 \begin{split}
 \tfrac18\sum_l D_l^2
    &= \sum_{i=X,Y}\frac{\kappa_i}{24}
                             \sum_l a_{l,i}^2
       -\frac{\langle T_X,T_Y\rangle}{72}
                                  \sum_l z_l^2+O(j\delta^3)\\
    &= j\delta^2\left(\frac{\kappa_X}{24d_X^2}
                        +\frac{\kappa_Y}{24d_Y^2}\right)
      -\sum_{i=X,Y}\frac{\kappa_i}{24}
                         \sum_l(a_{l,i}-\delta/d_i)^2\\
    &\quad
      -\left(\frac{\langle T_X,T_Y\rangle}{72}
               +\sum_{i=X,Y}\frac{d_{i'}\kappa_i}{12d_i}\right)
                                     \sum_l z_l^2
                       +O(j\delta^3+\delta).
 \end{split}                                                       \tag{7}
$$
最后一式即 (3)。$\kappa_i>0$ 且 $\langle T_X,T_Y\rangle>0$。各步固定深度可要求每一张量在二范数距极限至多 $\delta$，矩阵每元误差至多 $\delta^2$，因此已计入第一行误差，不要求随 $j$ 的网格统一速率。

记 (1) 右侧常数为 $C_*$。取 $b_0>4+C_0(C_*+1)$。因 $t\le C_0\log(1/\delta)$，(4) 的加性误差相对于 (6) 下盖趋零。由 (4)–(7) 得 (1) 第一项。最后一步输入矩阵为 $O(\delta)$，故可用[一次复制 (3)](decision.md)得到第二项。只需先按 (4) 挑好前面的表，已知其 $\mathcal J_*$ 严格正，最后一次取充分大的半径即可。若要保留[整数标签分解](walk.md)，第一步只作均匀平均，其零场方差除以新 $b_R^2$ 至多 $C/\delta$，归一两层磁荷仍各为一。由[规则中心联合极限](fisher.md#同一规则表上的历史分解)即得。取整数标签稿的 $K$ 足够大，随后 $j$ 步原样分解。每个终深的半径只加任意充分大的下限与有限组精度，故能同时选取。

式 (7) 保留两处能造成严格改善的量。若沿任何子列，$\sum_l z_l^2/(j\delta^2)$ 或任一层 $\sum_l(a_{l,i}-\delta/d_i)^2/(j\delta^2)$ 有固定正下界，则 (1) 的常数可沿该列严格降低。更强地，若 (1) 中的费用率达到 $C_*$，则沿该列 (4) 的乘积下盖与真实微分费用只差 $\exp(o(t))$ 倍，且两类非负修正除以 $t$ 都趋零。接下来说明为什么只靠矩阵取等条件还不够。

## 固定失配时两个修正项的大小

记 $\widetilde Z_Y=\lambda Z_Y$，也把磁荷按 $\lambda$ 调整以保留一次系数。若 $Z_X$ 与 $\widetilde Z_Y$ 在所用立方上有不同的小源磁荷，则在 (2) 中第一步即有
$$
                    H_2\succeq c\delta^p I
$$
对某个固定奇数 $p\ge3$。确实先把第二层振幅吸入场，读小剂量的纯差通道，用[逆矩阵跨层项 (8)](resistance.md)的首个失配阶 $p$。两个预测之和的平方范数为 $\asymp\delta^p$。对报告常数方向作线性投影，该方向给反向预测一个 $\asymp\delta$ 的 Gram 下盖，且与和方向正交。因此总 Gram 的行列式至少 $c\delta^{p+1}$。最大特征值至多 $C\delta$，固定可逆对角换元只改变常数。这给出所写下盖。

由[矩阵线性预测下盖 (5)](gram.md)，写 $D_1=\operatorname{diag}(d_X,d_Y)$，
$$
             H_l^{-1}\preceq
                     (1+\delta)^{-(l-2)}H_2^{-1}+D_1/\delta .
$$
故只要 $l\ge C_p\delta^{-1}\log(1/\delta)$ 就有 $H_l\succeq(1-o(1))\delta D_1^{-1}$。与 (3) 合用得到
$$
        \sum_l z_l^2+\sum_{l,i}(a_{l,i}-\delta/d_i)^2=o(t).
$$
于是 (7) 的乘积试验自身恰有首项 $C_*t$，不依赖固定失配到底有多小。若两层连同振幅都相同，矩阵始终秩一，[对称化 (7)](symmetry.md)使每一步的二次项都为零。旧表最优机理能否优于这个乘积试验，(4) 只给出一个方向。

本页证明也适用于两层有共同规则位置参数、但在原格采用不同固定可逆线性坐标变换的情况，只要相应的互换、二点和远端投影估计都按该变换作同样比较。这种形状差即使在同律的场上也能使拉回的二点不同。故本页的取等分析自身不能替代只针对固定比例伸缩的原格选择。
