# 正窗首根锥的二次夹逼及森林检验

取[首根余弦稿](span.md)末节的闭非负锥 $\mathcal C$。令 $\mathcal B$ 为
$$
             -X(p)X(q)+E[X(p)X(q)]\qquad(p,q\ge0)
$$
生成的闭非负锥，$\mathcal B^*=\{U:E[UV]\ge0\ \forall V\in\mathcal B\}$。所有读数用同一有界开集。

在任意实际切线上有
$$
                         \mathcal B\subset\mathcal C
                                      \subset\mathcal B^*.         \tag{1}
$$
左边由[首根余弦稿](span.md)末节。右边由[逐键删除 (2)–(3)](../../20261211-conformal-locality/choice/magnetic/delete.md)，如[热首根稿](../zero/thermal.md)的弱符号步骤，先把任意一对格站的自旋积与第一枚根之前的余弦配对，按非负窗求和，再传向切线与首根。此项依赖同题前件。一般图与实际切线的 $\mathcal C\subset\mathcal C^*$ 已由 [09 端正窗余弦锥 (4)](../../20261211-ising-c4-09/cosine/cone.md)给出候选证明。实际切线上的严格配对另见[该端严格版](../../20261211-ising-c4-09/cosine/strict.md)。该两页不依赖下节的森林归纳。

## 有限森林上的直接结论

对有限森林 $T$ 上零场、自由边界、非负耦合 Ising，任意非负窗 $f,g$ 各自在第一枚根之前或恰在首根时，有
$$
        \operatorname{Cov}(\cos \sigma(f),\cos \sigma(g))\ge0 .     \tag{2}
$$
事实上有更强的逐系数公式。对非负形式变量 $x_j,y_j$，置
$$
 U_T(x)=\prod_{j\in T}(1+i x_j\sigma_j),\quad
 P_T(x)=E U_T(x),\quad
 K_T(x,y)=\frac{E[U_T(x)\overline{U_T(y)}]}{P_T(x)P_T(y)} .
$$
共轭只改 $i$ 的符号。$K_T$ 在零点的全部多元幂级数系数非负。这里也允许在同一站放多枚独立变量，两个因子在归一后等同于放一枚变量
$$
                    (x+x')/(1-xx')
$$
的因子，替换级数非负。这一合并同时适用于 $x$ 和 $y$。

证明按站数归纳。各连通块相乘，单站为 $1+xy$。取叶 $b$ 与其父站 $a$，记 $S=T\setminus b$，$\tau=\tanh J_{ab}$。以 $x^0$ 表示去掉叶变量的表，$x'$ 表示在 $x^0$ 上另给父站添加变量 $\tau x_b$。同理定义 $y^0,y'$。给定父站，叶自旋均值为 $\tau\sigma_a$，故
$$
 \begin{split}
 P_T(x)&=P_S(x'),\\
 K_T(x,y)&=K_S(x',y')+(1-\tau^2)x_b y_b
    \frac{P_S(x^0)}{P_S(x')}
    \frac{P_S(y^0)}{P_S(y')}K_S(x^0,y^0).
 \end{split}                                                        \tag{3}
$$
第二式来自条件乘积中 $x_b y_b$ 的系数为一，而两份条件均值相乘的相应系数为 $\tau^2$。

若 $e_a$ 只在父站取一，则
$$
       m_a(x^0)=\frac{E[\sigma_a U_S(x^0)]}{iP_S(x^0)}
                         =[z]K_S(x^0,z e_a)
$$
逐系数非负，故 $P_S(x^0)/P_S(x')=(1-\tau x_b m_a(x^0))^{-1}$ 也逐系数非负。按 (3) 归纳完成。

代入 $x_j=\tan(t f_j)$、$y_j=\tan(u g_j)$，均为非负系数展开，所得
$$
       \frac{E e^{i t \sigma(f)-i u \sigma(g)}}
                     {E e^{it\sigma(f)}E e^{iu\sigma(g)}}
$$
在 $t,u$ 零点逐系数非负。该商的偏于两变量皆偶的部分正是两余弦配对除以两均值之积，常数为一。由有限图 Lee–Yang，各一维分母在以第一正根为半径的开圆盘内无零，故二元展开在所需开矩形收敛，乘回两个正均值后再按连续性到端点，得 (2)。

本页森林结论不能直接施于题定的三维格。若删除的站有若干邻居，其条件均值不再为单个父站自旋的常系数倍，且消元会修改保留站的相互作用，(3) 的证明不再适用。
