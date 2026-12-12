# 每个共线幂的第三层反序

本节在 [末三槽引理](third.md) 的前提下证明其中的张量 $G$ 为零。新增的动力学输入是 [双标度谱](scaling.md) 和 [共同轮廓](collapse.md) 的扭度四谱。后三个微分槽全由两端独立的谱计算确定。特别地，取每个 $L\ge2$、$n=2L$ 的最大张量之差
$$
 \Delta=\mathcal S_n\widetilde F_3^{(L)}
 -\operatorname{rev}\mathcal S_n(\phi^*\widetilde A_6^{(L)}),
$$
在这些条件下，
$$
 \boxed{\quad \Delta^{[3]}=0,\qquad
 [v^N]_{n-j}\Delta=0\quad(N\ge1,\ 1\le j\le3).\quad}
\tag{1}
$$
第一式表示末三格任意固定后对前面所有槽取普通共线边界，保留法向对数。其余两条边循环相同。第二式计入全部 $\log v$ 次数。固定 $A=w/u$ 或固定 $u$ 均成立，后者的变量变换只会利用更低幂同层或更长的分量。三点端需采用末对假设及谱与纯代表在去正权常数后相容的假设，这里要用到第二幂第三层的相容性。振幅端仍采用环境九字母。未由此得到其余层和两端整体物理函数类。

## 边界上的三个算子

沿用 [单胶子换根 (10)–(13)](sister.md)，将其中 $X_a,L_*,Y_0$ 简记为 $X,L_v,Y$。字母 $X_i$ 和指数变量 $Y$ 依上下文区分。具体地
$$
 X=\log A,\quad C=\log\frac{A}{(1+A)^2},\quad
 Y=\mathcal I[1],\quad q=g^2,\quad
 F_0=\exp[-q(L_v^2+X^2)].
$$
$F_0$ 是两端共有的未收缩边界，因为一圈最大张量为 $\sum_i a_i\otimes x_i$，普通边界上的值为 $-L_v^2-X^2$，而高圈连通余项在边界消失。以下所有普通乘积都按 shuffle。记
$$
 D=\partial_{L_v}-2qL_v,\qquad
 T=\partial_X-2qX,\qquad C_0=\partial_C,\qquad E=T-C_0 .
$$
$\partial_X,\partial_C$ 是在 $X,C$ 基最右删字。$D,T,C_0$ 是三个删字用 $F_0$ 作共轭的结果，即先乘 $F_0$ 再删字再除以 $F_0$。$D$ 与另两者交换，因为 $L_v$ 独立。以下 $\equiv$ 模去 $L_v,X$ 的普通多项式，三个算子都保持这一子空间。

有两条要用的关系
$$
 C_0^2 Y=-D C_0Y,\qquad (TC_0-C_0T)Y=0 .
\tag{2}
$$
在全纯词 $X_0,Z$ 上作实线完成时，一次末删字会在切口的两侧各产生一次相同的单字标记。$C_0$ 作用在 $X_0\to X,\ Z\to(C-X)/2$ 上是 $0,1/2$，所以 $C_0Y$ 正好标记一个 $Z$。再作一次 $C_0$ 是标记相邻的 $ZZ$。由 [第一幂稿 (14)](second.md)，此标记化为 $-D$ 作用在单个 $Z$ 标记上。两次不同的删字则对两种相邻次序之和配对，所以对任一完成词，最右两次删字交换。普通乘 $X$ 部分与 $C_0$ 也交换，得到第二式。

## 从三点第二幂导出连续三次末槽

取三点 BDS-like 比率的最大符号级数 $F$。写 $d_{\alpha\beta\ldots}$ 表示从**最右**先读 $\alpha$ 再读 $\beta$ 等，剩余部分应用 $\Phi$ 后除以 $F_0$。设
$$
 y^\vee=\lambda_y,\quad
 R=\lambda_x+\lambda_y+\theta_x+\theta_y,\quad
 \eta=\lambda_x+\lambda_z+\theta_y .
$$
在下标里用 $y$ 代 $y^\vee$，$l$ 代 $\eta$。$\eta$ 是 $v=0$ 的法向赋值，$R$ 正是 $-d_w^\vee$。从 $v\partial_v$ 的字母微分取 $v^i$，$i>0$，相应有理系数为 $A$ 上的 Laurent 多项式，最高 $A^i$ 项读 $(-1)^i R$。当 $i=1$ 时，中间 $A^0$ 项读 $-2y^\vee$。这些由 [第一幂稿 (5)](middle.md) 及其前的精确坐标直接得到。

令 $b$ 为 $F/F_0$ 的 $[v]$ 第三层的有理系数 $[A^1]_{\rm rat}$，$b_0$ 为相同层的 $[A^0]_{\rm rat}$。这里和下文取有理系数时都先固定 HPL 词。令 $c$ 为 $[v^2]$ 第三层的 $[A^2]_{\rm rat}$。逐槽求原函数给
$$
\begin{aligned}
 b&=-D^2d_R+2D d_{lR}-d_{llR},\\
 b_0&=-2(D^2d_y-2D d_{ly}+d_{lly}),\\
 c&=\tfrac18D^2d_R-\tfrac14D d_{lR}-\tfrac34D d_{RR}
           +\tfrac18d_{llR}+\tfrac14d_{lRR}+\tfrac12d_{RlR}.
\end{aligned}\tag{3}
$$
例如第一幂在两次读字时使用 $(1+D)^{-2}$，恰降一层来自 $-2D$。第二幂在两次正幂时用 $(1+D)^{-1}(2+D)^{-1}$，其一次项为 $-3D/4$。三格中零幂在最左而后两格都是正幂的情况已由较短的边界词吸收，不另重复。

### 末对的系数

取 [末三槽引理 (1)](third.md) 的末对基，分别以 $f_i,g_i$ 表示 $a_i\otimes x_i,4d_i\otimes d_i$ 的普通边界系数除以 $F_0$。这里用 $x,y,z$ 编号。在已比较的单尾上，
$$
 d_R=-Y-qX,\qquad d_y=qL_v-Y.
$$
可由 [前两层稿 (1)](layer.md) 前的一阶尾和一圈转换读出，也可直接由 [换根 (11)](sister.md) 的第一次变分读 $d_y$。从各单尾再在普通边界上删字，得到
$$
\begin{aligned}
 f_y&=C_0Y,\qquad f_x\equiv(C_0+D)Y,\\
 4g_z&\equiv(C_0+D-T)Y,\qquad
 4g_x\equiv(C_0+D+T)Y,\\
 d_{lR}&=d_{lRR}=0,\qquad d_{RR}=4g_z,\qquad
 d_{ly}=D d_y-f_y .
\end{aligned}\tag{4}
$$
例如 $C_0d_R=-f_y,\ D d_R=-f_x+f_y,\ T d_R=-f_x+4g_z,\ T d_y=2g_z-2g_x$。$lR$ 在末对上直读两个不同指标的 $d$，所以即使还要读第三格时也是零。

另有如下三格关系
$$
\begin{aligned}
 d_{RlR}={}&-d_{yyy}+d_{llR}+\tfrac14d_{lly}\\
 &+D(-f_x/2+f_y-g_x+g_z)\\
 &+T(f_x/2-g_x/2+g_z/2)+C_0(g_x/2+g_z/2).
\end{aligned}\tag{5}
$$
它是所有末三格可积张量的线性关系，只有末两格用 (1) 型空间。核对方法是让最前一格在六维字母中任取，末两格用这六维基，施加最前两格的楔积为零，所得 $15$ 维。式 (5) 右边的 $D,T,C_0$ 分别在三格中最前格读 $\eta,\lambda_x-\lambda_z,-\theta_y$。逐列应用可得恒等式，见 [精确脚本](check_match.py)。

### 一次项的中间系数

由 [完整原函数 (11)](primitive.md)，$[A^0]_{\rm rat}$ 的第三层标记是
$$
 2(a_*^2+b_*^2+a_* b_*+b_* a_*)=2n_*^2.
$$
这里 $n_*$ 是该稿的 $Z$ 对偶。故 $b_0\equiv-2DC_0Y$。一圈归一化的额外幂次项只有普通对数。代入 (3)–(4) 得
$$
 d_{llR}\equiv D^2Y-b,\qquad
 d_{lly}\equiv-D^2Y-D C_0Y .
\tag{6}
$$
第二式的 $D^2Y$ 正是保留 (3) 的系数二产生。无需知道 $b$ 的显式表达式。

合并 (3)–(6) 并用 (2) 整理，得到
$$
\boxed{\displaystyle
 c\equiv-\frac58 b
 +\left(-\frac58D^2+\frac34ED-\frac18 E^2\right)Y
 -\frac12 d_{yyy}.
}
\tag{7}
$$
这是由纯三点边界代数导出的读法。下节从三点独立动力学算 $c$。

## 独立三点谱

在固定 $A=w/u$ 的坐标，$Q=v/(1-v)$，$A_{\rm OPE}=A/(1-v)$。由 [框架换算](soft.md)，$\log(F/F_0)-\log\mathcal W_3$ 在去正权常数后只含
$$
 -2q\log(1-v)\left[-X-L_v+\log(1-v)\right].
$$
因此在 $[v^2 A^2]_{\rm rat}$ 没有一圈框架的贡献。变量变换作用在第一幂上，最多给 $A^1$，因为 $D_A=A\partial_A$ 作用于 HPL 产生的有理系数在无穷有界。此处使用比率本身，故也没有取对数的平方项。共同端点与物理处方的差给普通多项式。同样，$b$ 在模多项式后正是 $\mathcal I_1$ 的对应层，$\mathcal I_i$ 取 [Laurent 核 (13)](laurent.md) 的记号。

经 [共同轮廓 (1)](collapse.md)，在所需三个长度上可用
$$
 (-\tfrac12-D_A+\lambda)\mathcal I_1
 +(D_A^2-2\lambda D_A+\lambda^2)\mathcal I_2-\mathcal I_2[W],
 \qquad \lambda=2q X .
\tag{8}
$$
这里去掉正权常数，尤其去掉高圈 cusp 的贡献。第一项不能产生 $A^2$。最后一项中 $W$ 恰好降两层，故只需 $\mathcal I_2$ 的未标记部分。在 [Laurent 稿 (10)](laurent.md) 中，
$$
 c_1=i(2qX-g(z_l+z_r)),\qquad
 (\mathcal M K_\Sigma)_2=(z_l^2+z_r^2)/2,\qquad
 \mathcal M_{11}=1,\quad\mathcal M_{12}=0 .
$$
这是因为 [中央留数稿 (6)](collapse.md) 的热源在单腿常系数词上令 $g/\xi_a$ 等于相应的 $z_l,z_r$。于是
$$
 W=c_1^2+4q[-1+(z_l^2+z_r^2)/2]
   =q(z_l-z_r)^2+4q X g(z_l+z_r)-4q^2X^2-4q ,
\tag{9}
$$
正是 [单胶子变分 (12)](sister.md) 的同一插入。这一步不把外相位的普通乘法移到标记内部。

### 二次核的最高 Laurent 系数

用 [Laurent 原函数 (3)–(4)、(12)](laurent.md)。为便于核对，保留共同时间 $t_0,t_1$，写
$$
 M_* = t_1+t_0^2/2+t_0 a_*.
$$
这是 $\mathcal I_1$ 的 $A^1$ 端点标记在第二次降长时的全部项，其值正是 $b$，模普通多项式。未降长标记为 $1$，降一次为 $t_0$。对 $\mathcal I_2$，在有理 $A^2$ 处，(4) 的上端点只用
$$
 [A^2] f +[A]F_1-F_2 .
$$
记 $[A]$ 表示 Laurent 次数一。按时间权加标记读字数，截到二阶，递推 (3) 直接给
$$
 [A^2] f=-1/8,\quad
 F_2=t_0/16+M_*/32,\quad
 [A]F_1=-t_0/8-M_*/8-t_0^2/16 .
$$
确实 $Q_2=(n_*+(b_*n_*+n_*a_*)/2+\cdots)/16$，而 $[A]Q_1=(1-L_{b_*}-R_{a_*})^{-1}(-n_*/8-n_*Q_2)$。左乘 $n_*$ 后按共同时间收缩即可。注意后式的 $n_* Q_2$ 给独立的 $-t_0^2/16$。

共同热演化后，乘 $t_0$ 是 $-D$，乘 $t_0^2$ 是 $D^2$，包括对 $L_v$ 自身的微分。这是 [第一幂稿 (14)](second.md) 中同一个共轭作用。因此 $\mathcal I_2$ 的三个长度在 $[A^2]_{\rm rat}$ 分别为
$$
 -\frac18Y,\qquad
 \frac3{16}D Y,\qquad
 -\frac5{32}b-\frac1{16}D^2Y .
\tag{10}
$$
其中 $Y$ 可使用含零模的版本，差仅为已模去的多项式。

### 求导与相消

在 $[A^2]_{\rm rat}$ 上，$D_A$ 的作用为 $2+\partial_X-C_0$。确实 $D_AX=1,\ D_AC=(1-A)/(1+A)$，后者在无穷为 $-1$，再求导低一次幂。$D_A^2-2\lambda D_A+\lambda^2$ 的作用因而是 $(2+E)^2+2q$，最后一项来自 $D_A\lambda=2q$。代 (10) 和 (9) 到 (8)，在第三层得到
$$
 c\equiv-\frac58b+
    \left(-\frac14D^2+\frac34ED-\frac18 E^2-\frac q4\right)Y
       +\frac18\mathcal I[W].
\tag{11}
$$
比较 (7)、(11)，$b$ 以完全相同的系数消去，得
$$
 \boxed{\displaystyle
 d_{yyy}\equiv-\frac34D^2Y+\frac q2Y-\frac14\mathcal I[W].
 }
\tag{12}
$$
这与 [振幅结果 (13)](sister.md) 相同。两条推导共用的是源约定与基本的迭代积分恒等式，没有把任一端的多圈符号用作另一端的边界数据。

由 [末三槽引理 (5)](third.md)，$G$ 就是两端 (12) 之差乘 $F_0$ 后按圈数提取。因此 $G$ 只含 $L_v,X$ 的普通多项式。该引理还证明大 $A$ 端的零幂对数为零，这对普通多项式只可能是本身为零。于是 $G=0$，得到 (1)。

## 范围与复核

[精确脚本](check_match.py) 核对 (5)、(7)、(11)–(12) 的消元及三次收缩在两圈、三圈的独立三点张量值。其中用换根公式的 (11) 和普通一圈指数还原全部纯对数，因而低圈核验比模多项式比较多一步。截断规则与多圈谱的推导分别在 [Barnes 稿](sieve.md)、[换根稿](sister.md)、[共同轮廓稿](collapse.md)。未证明三点端的末对空间在任意圈的物理必要性，也未解决四次及以上的普通边界尾。

在 Research 目录运行

~~~sh
uv run --with sympy python research-atlas-cache/problem/0026-antipodal-amplitude-duality/attempt/20261211-physical-symbol-recursion/check_match.py Topic/planar-n4-amplitude/research/antipodal-amplitude-duality/work
~~~

还单独从三点符号按 (3) 读取 $b,c$，和 (10)–(11) 的谱变换作模普通对数比较，差为零。恢复普通对数后的 $d_{yyy}$ 在两、三圈分别有 $3,15$ 个非零的对数次数与 HPL 词组合，谱与独立符号逐项一致。
