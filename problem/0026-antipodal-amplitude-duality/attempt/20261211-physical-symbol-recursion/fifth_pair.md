# 第五层的四大粒子和小片负幂

本稿使用 [扭度四规范](mass.md)、[负幂谱](negative.md)、[第四层的两种双粒子](cut.md) 和 [多中心消元](station.md)。记 $B$ 为四大粒子加小片负幂的第二 OPE 幂，按形式去掉正权常数。下标 $5$ 表示 $q^L$ 的长度 $2L-5$。本稿确定
$$
 \boxed{\quad [B_{5}]_{{\rm rat},>0}= A^2 S_2+A S_1 .\quad}
\tag{1}
$$
和 [第四层](depth.md) 一样，尚未乘一圈边界因子 $F_0$。这里是三点谱的结论，无须假定整个三点函数为六字母纯函数。比较纯张量时另需归权相容。

## 先不作共同时间导数

沿用 [两个极点式 (6)](cut.md) 的 $\mathscr J$。记 $\mathscr R$ 为中央点 $z=0$ 的留数，带两腿且总标签为一，以正线减负线写成。记 $F_+,F_-$ 为一条正线零标签或负线一标签的单腿，$F_{s t}=F_s F_t$ 是两独立腿。令
$$
 \mathscr H=(F_+-F_-)(F_+-F_-),\qquad
 \mathscr V=F_{--}-\tfrac12(F_{+-}+F_{-+}).
$$
约定所有式子共同带 $(c_2-c_0)(c_3-c_1)$，其中 $c_i$ 为热余切，第一对为 $0,1$，第二对为 $2,3$。合并的局域点也保留两腿。先展开热单项式，每条腿都有其相应的余切幂、热权和 Fourier 相位。两对的其它热因子、共同时间微分、异常传播和 $q^4$ 统一后加。

分别记四大粒子和小片负幂的正次数为 $F_k^{(4)},N_k$。无 $k>2$。设 $a,b$ 为第二对的两个 Mellin 变量，局域时令 $b=a$。固定时间的结果为
$$
\boxed{\begin{aligned}
 F_2^{(4)}&=-t_0\,\mathscr J\mathscr J,&
 F_1^{(4)}&=-3t_0\,\mathscr J\mathscr J-2\mathscr J\mathscr H,\\
 N_2&=\tfrac34t_0\,\mathscr R\mathscr J+
   \tfrac12(z-(a+b)/2)\,\mathscr R\mathscr J+\tfrac12\mathscr R\mathscr V,&
 N_1&=4N_2-t_0\,\mathscr R\mathscr J+\mathscr R\mathscr H .
\end{aligned}}
\tag{2}
$$
这里 $z$ 来自第一对的中央留数，积分中必须保留它。各乘子只在同一组热因子与交换平均下断言。

### 有理证书

[check_station.py](check_station.py) 验证 (2)。现列出全部输入和消元方法。

* 四大粒子用 [整树原始表](forest.py)。小片负幂用 [共同轮廓式 (7)–(9)](collapse.md) 的同一换根。那里的最高极部替换在本稿的形式投影下仍然有效，因为零点热函数的正则修正、零点两条反号非热源之和、BES 非恒等项都有正权常数。**余腿的移位没有作主部近似**。把 (9) 按 $z=0$ 展开，复原中央的四腿乘子。这个恒等式对余腿的位置逐点成立，交叉热多项式与竖线的移位相容。因此可在缩线以前使用 [两极点小片段](cut.md) 的两种分母及初始相位 $A^{j-3}$，$-1\le j\le3$。
* 两单腿用百分之一单位的实部 $150,150-100j\pm2$，取两次平均。非零 $j$ 时它们与原相对次序一致，$j=0$ 时恰是对称处方。两腿移位为 $-1,j-1$。局域线取 $50(3-j)-4$。整数中心取 $-6$ 至 $6$ 已含全部改变，中央点始终留在零。四大粒子用 [多中心稿的范围](station.md)。所有中心合计腿数为四，故检查 $1\le k\le34$ 已有余量。
* 对每棵树恰用两次 [消元式 (5)](station.md)。从长度 $2L-3$ 降二，单中心和仅降一次的部分在去常数后都不会混入。若一个时间标记首次乘其变量差，除去 $\delta t_0$ 时的剩余项仍带锚，必须继续计算。这正是成本二与简单断边的区别。留数乘子同样保留。各终端化为同一整数的标记差，再把各分量的相位及热号乘回。
* 对 (2) 右边各自展开固定正负线。与左边一样，依 [共同轮廓的有理消元](collapse.md) 排列各线、合并相邻异色留数，以全差积清分母。同一点的乘子幂相加。按线符号、标签、时间单项式、各坐标幂次逐项比较，差全为零。该程序也同时核验 [第四层](cut.md) 的两批结果。

这说明 (2) 是与共同时间及热修正阶数无关的有限有理恒等式。

## 词上的微分

用 $P=(Q-X_0)/2,\ J=P+X_0$。对单项式 $c_0^i c_1^j$，$\mathscr J,\mathscr R$ 各给 [两个极点式 (9)](cut.md) 的 $\mathcal C(X_0^i J X_0^j)$ 和 $\mathcal C(X_0^i X_0 X_0^j)$。用 $C$ 表示删去 $\log(A/(1+A)^2)$ 的末字。由单腿 $F_+=A f_i/(1+A),\ F_-=-f_i/(1+A)$ 以及 [标记式 (5)](primitive.md)，
$$
 \mathscr H=f_i f_j=C\mathscr J,\qquad
 \mathscr V=\frac{1}{1+A}C\mathscr J .
$$
这是因为 $C$ 给 $X_0$ 零、给 $Z$ 一半，切口两侧共给一个对偶 $n_*$。$C\mathscr R=0$。在 (2) 中 $2z$ 等于第一对的 $A\partial_A$，$a+b$ 等于第二对的 $A\partial_A$，都不动外部热乘子。令 $\partial_i$ 为固定外相位时第 $i$ 对删去 $X=\log A$ 末字，采用 $X,\log(A/(1+A)^2)$ 基。则 $A\partial_A=\partial_i+(1-A)C_i/(1+A)$。所以 $N_2$ 中除 $t_0$ 外的两项恰为
$$
 \tfrac14(\partial_1-\partial_2+C_2)\mathscr R\mathscr J .
\tag{3}
$$
特别地，$1/(1+A)$ 在这个层次严格消掉了。

取 [第四层](depth.md) 的 $D,T,C,E=T-C,\lambda,L_1,R_1,p$，并令
$$
 M=\mathcal B(P,P),\qquad N=\mathcal B(X_0,P),\qquad
 \nu_j=\operatorname{Res}_{\kappa=0}
  \kappa^j e^{\lambda/\kappa}(\kappa-L_1)(\kappa-R_1)d\kappa
 \quad (j=-1,0,1).
$$
$\nu_0$ 即该稿的 $-H$。含两份 $X_0$ 而无 $P$ 的输出只是 $L_v,X$ 多项式。用 $\equiv$ 模去此类普通对数。则
$$
\boxed{\begin{aligned}
 S_2&\equiv D M+\tfrac54 D N-\tfrac14 E N
       +\tfrac14\mathcal I[p\nu_0+4q\nu_{-1}-2\nu_1],\\
 S_1-4S_2&\equiv -(D+C)(M+N).
\end{aligned}}
\tag{4}
$$

证明如下。$-t_0$ 经共同热演化变成 $D$，由 [第一幂的时间交换](second.md) 知此步对任意数目的共同时间词均成立。$F_2^{(4)}$ 的给出为 $D(M+2N)$，$N_2$ 的首项给 $-3DN/4$。对 (3)，$\partial_1+\partial_2$ 变成 $T$ 减去相位插入 $p+2\kappa$。在 [第四层式 (6)](depth.md) 的中央变量 $s=\kappa/(q-\kappa^2)$ 中，固定外相位的 $\partial_1$ 单独作用在 $e^{2X/s}$，给 $2/s$。所以 (3) 中的微分部分为 $-E$ 加上
$$
 4/s+p+2\kappa=p+4q/\kappa-2\kappa .
$$
插入都在 $\kappa$ 留数以内执行。将剩余的 $P$ 改为 $Q/2$ 只补普通对数，故得第一行。第二行由 (2) 相减和对 shuffle 乘积的 Leibniz 律立即得出。上述化简保留了 $\partial_1$ 作用在中央词上的导数，它在首个 $q^4$ 项已经不为零。

式 (4) 尚须和非负幂的单对项、坐标与框架变换结合，方能比较 [第五层末槽](fifth_suffix.md) 的 $P_2,P_1$。尤其没有从第二共线幂推出连续五次相同末槽的相等。

## 加入单对并转到固定比值

给出可复算的完整第五层正次数公式，仍模去 $L_v,X$ 的普通多项式。把 $A$ 改作 $w/u$，将 $L_v$ 改作 $\log v$。在 [Laurent 原函数](laurent.md) 的标记代数中置
$$
 E_m=\exp\Theta((m-a_*)^{-1}),\qquad
 V_+=\sum_{i,j\ge0}\binom{i+j}i b_*^i n_* a_*^j,\qquad V_-=\operatorname{rev}V_+ .
$$
写 $\mathcal Y[K;W]$ 为 [单对谱](sister.md) 的 $\mathcal I[W]$，但在实线完成时插入标记 $K$。即在每个切口删去 $K$ 所读的连续块，左段与反序右段 shuffle。$K$ 内的时间也参与共同时间微分，$W$ 内的外相位最后才乘。可把 $Q/2$ 换成 $P$，两者之差经这些操作仍只有普通对数。省略 $W$ 表示取 $1$。令
$$
 K_2=-\tfrac18 E_1 E_2,\qquad
 K_1=-\tfrac12 E_1-\tfrac18(V_+E_2+E_2 V_-) .
\tag{5}
$$
这两个标记分别给 $\mathcal I_2$ 的 $A^2,A$ 系数。确实，[Laurent 递推 (3)](laurent.md) 先给 $F_2=(E_2-1)/8$，再给 $[A]Q_1=-V_+ E_2/8$ 和 $[A^0]Q_1=-V_+/2$。代入该稿 (4)，在 $x=1$ 收集两项即得 (5)。反序对 $E_2$ 无影响。

在一列两个 Laurent 系数上，设
$$
 \mathcal D=\begin{pmatrix}2+E&0\\2C&1+E\end{pmatrix},\qquad
 \mathbf f[W]=\begin{pmatrix}\mathcal Y[K_2;W]\\\mathcal Y[K_1;W]\end{pmatrix},
 \qquad \mathbf f=\mathbf f[1] .
$$
用 $\langle\cdot\rangle_j$ 表示 $q^L$ 处取长度 $2L-j$。对 [三点 BDS-like 比率](depth.md) 有
$$
\boxed{\quad
 \begin{pmatrix} [A^2]_{\rm rat}\\ [A]_{\rm rat}\end{pmatrix}
 [v^2]\left\langle F/F_0\right\rangle_5
 \equiv
 \left\langle
 (\mathcal D^2+2q)\mathbf f-\mathbf f[W]
 +\begin{pmatrix}0\\(\tfrac12+D)\mathcal Y[E_1]\end{pmatrix}
 \right\rangle_5+\begin{pmatrix}S_2\\ S_1\end{pmatrix}.
 \quad}
\tag{6}
$$
$W=2(L_1^2+R_1^2)-p^2-4q$。这里 $\mathcal D$ 是 $A\partial_A-2qX$ 在两个最高次数上的作用。因 $(1-A)/(1+A)=-1+2/A+O(A^{-2})$，非对角元为 $2C$。$2q$ 抵消微分提前作用于 $2q X$。用 [框架换算](match.md) 后，第二幂中第一 OPE 幂所给的项是
$$
 (1+A\partial_A+\partial_{L_v}-2q(X+L_v))\mathcal I_1 .
$$
与 [Laurent 稿 (13)](laurent.md) 的第一项合为 $(1/2+D)\mathcal I_1$，其 $A$ 系数由 [第一幂标记 (11)](primitive.md) 给出。剩余无谱项是普通对数。由此得到 (6)。

### 对旧三点表的独立核验

[复核程序](check_fifth_pair.py) 先从 (4)–(6) 和 [两对词](gas.md) 计算全部非普通对数。时间多项式对 $E_m$ 的偏导总权为 $d>0$ 时，读标记长度 $j$ 的系数是 $\binom{d+j-1}j m^{-d-j}a_*^j$。对词 $X_0,Z$，$a_*$ 分别读 $-1,1$。这实现了 (5)，无须手工列举五层短标记。另一侧直接用 [反足猜想提出前的附件](data.md)。设 $d_w$ 表示自最右起收缩串 $w$ 后的归一化边界，$l=\eta,\ y=\lambda_y,\ R=R_+$。用以下两式投影两项，
$$
\begin{aligned}
 \sum_{i\ge0}\frac{d_{l^i R}}{(2+D)^{i+1}}
 +\sum_{i,j\ge0}\frac{d_{l^i R l^j R}}
   {(2+D)^{i+1}(1+D)^{j+1}},\qquad
 2\sum_{i,j\ge0}
 \frac{d_{l^i R l^j y}+d_{l^i y l^j R}}{(2+D)^{i+1}(1+D)^{j+1}} .
\end{aligned}
$$
逆算子按 $D$ 的非负次展开。左式分别是一次读二次字母和两次读一次字母，右式只有后者。两侧最终都在 $X_0,Z$ 基上比较含 $Z$ 的词，未把实数拟合作为符号比较。

~~~sh
uv run python check_station.py
uv run python check_fifth_pair.py /path/to/old-unit/work
~~~

第三、四层用相同的非负幂公式，双对贡献分别为零及 [断边式 (2)](cut.md)。二至五圈的每个正次数 $A^2,A$ 各有如下非零位置数，逐项差均为零。

| 层 | 二圈 | 三圈 | 四圈 | 五圈 |
| --- | ---: | ---: | ---: | ---: |
| 3 | 1 | 11 | 55 | 239 |
| 4 | 0 | 4 | 26 | 118 |
| 5 | 0 | 1 | 11 | 57 |

这只核验三点一端。若要与振幅一端相比较，[五格端点判据](fifth_suffix.md) 给出了在额外条件下消除普通对数的方法。
