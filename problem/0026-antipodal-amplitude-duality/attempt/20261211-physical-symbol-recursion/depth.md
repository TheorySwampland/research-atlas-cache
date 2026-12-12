# 第四层与双粒子的零模交叉项

在 [第三层比较](match.md) 的假设上，另加下列局部输入。

* 两个 BDS-like 张量在形状因子词序的最后四格内部，任意一对相邻槽都没有不同指标 $d_i d_j$ 项。这里包括普通首对或末对之外的槽，是额外的 Steinmann 型假设。
* 三点端采用 [第四层自由度](fourth_suffix.md) 的三末槽条件，即末三个 $\lambda$ 只涉及两个指标时可以置换。振幅端的对应事实由欧氏软圈给出。
* 扭度四的支撑与归权相容到这一层，允许在去正权常数后从谱读取 $[v^2]_{2L-4}$。四腿和小片使用 [两个整数极点](cut.md) 所列处方。六点仍用 [双标度欧氏谱](scaling.md) 及九字母假设。

取题面两种比率的最大张量之差 $\Delta$，在上述输入下，
$$
 \boxed{\displaystyle
 \Delta^{[4]}=0,\qquad
 [v^N]_{2L-4}\Delta=0\qquad(L\ge2,\ N\ge1).
 }
\tag{1}
$$
与前三层合起来，这说明每个正共线幂的四个最高长度相同。$2L-4=0$ 时按常数张量理解。证明会比较同一末槽连续四次的值。两颗束缚态和四个大粒子在这一步首次出现。**两个谱的双粒子部分本身有差**，只有合入单粒子中的同阶项后才相等。

## 记号

完全采用 [第三层比较](match.md) 中
$$
 X=\log A,\quad A=w/u,\quad
 D=\partial_{L_v}-2qL_v,\quad
 T=\partial_X-2qX,\quad C=\partial_{\log(A/(1+A)^2)},\qquad E=T-C.
$$
本节把该稿 $C_0$ 算子写成 $C$。$Y=\mathcal I[1]$ 仍为含零模的单对级数。$d_{\alpha\ldots}$ 从最右开始取指定的末格，应用 $\Phi$ 并除以公共
$F_0=\exp[-q(L_v^2+X^2)]$。$l,y,R$ 依次表示 $\eta,\lambda_y,R_+$，定义见 [第四层自由度 (2)](fourth_suffix.md)。写 $b_j$ 为三点 $F/F_0$ 在 $[v]_{2L-j}$ 的 $[A]_{\rm rat}$ 系数，$b_{0j}$ 为相同长度的 $[1]_{\rm rat}$ 系数。令 $c_4$ 为 $[v^2]_{2L-4}$ 的 $[A^2]_{\rm rat}$ 系数。数字下标在这里记录长度损失，各式按相应圈数取值。仍用 $\equiv$ 模 $L_v,X$ 的普通多项式，所有微分算子都保持该子空间。

再置
$$
 L_1=g z_l,\qquad R_1=g z_r,\qquad \lambda=2qX,\qquad
 p=L_1+R_1-\lambda,\quad p_j=L_1^j+R_1^j\quad(j=2,3).
$$
$L_1,R_1$ 是 [单胶子稿 (10)](sister.md) 中的连接算子，$\lambda$ 则必须最后乘。定义
$$
 W=2p_2-p^2-4q,\qquad
 H=\frac{p^3-3p p_2+2p_3}{6}
   =-\lambda L_1R_1+\frac{\lambda^2}2(L_1+R_1)-\frac{\lambda^3}6 .
\tag{2}
$$
$W$ 是前稿的同名量。用 $\mathcal B$ 表示 [两个极点稿 (1)](cut.md) 的两对算子，$P=(Q-X_0)/2,\ J=P+X_0$。

## 振幅一端

从 [同号变分生成式](gas.md) 及 [一圈转换](scaling.md) 开始，用 $h$ 记 $\lambda_y$ 的指数生成参数，因此 $J_h$ 要用 $-h$。在模普通对数的等式中可以把单对 $\mathcal I^\circ$ 换成 $\mathcal I$。单颗束缚态对归一化结果的贡献为
$$
 -h\,e^{-hD/2-qh^2/4}
 \mathcal I\left[e^{hp/2}
      \sum_{k\ge0}\frac{(-h)^k}{(k+1)!}
       [z^k]\frac{e^{-\lambda z}}{(1-L_1 z)(1-R_1 z)}
 \right].
\tag{3}
$$
这是 [同号稿 (2)](gas.md) 中 $n=1$ 的直接展开。外部指数用了
$$
 e^{qL_v h-qh^2/2} e^{-h\partial_{L_v}/2}
   =e^{-hD/2-qh^2/4}.
$$
例如对任意多项式，两边都平移 $L_v$ 至 $L_v-h/2$ 再乘左边第一个指数。中括号展开为
$$
 1+\frac{2p_2-p^2}{24}h^2-\frac{H}{24}h^3+O(h^4).
$$
两颗束缚态取 $[h^4]\mathcal K_2=-1/12$，乘 $4!/2!$ 得 $-1$。更多颗由 [截断定理](sieve.md) 不贡献。故
$$
\boxed{\displaystyle
 d_{yyyy}^{\rm A}
 \equiv \tfrac12D^3Y-qDY+\tfrac12 D\mathcal I[W]
                 +\mathcal I[H]-\mathcal B(P,P).
}
\tag{4}
$$
这个式子保留了两粒子作用于不同词的共同时间热演化。

## 三点谱一端

在 [第三层比较 (8)](match.md) 的非负幂公式外，必须加 [两个极点稿 (2)](cut.md)。前者的第一项仍无 $A^2$，变量变换与一圈框架亦同前稿。记 $a_*,b_*,n_*$ 为 [原函数稿](primitive.md) 中的对偶标记。令 $M_i$ 为 $e^{\Theta((1-a_*)^{-1})}-1$ 在时间权加标记长度等于 $i$ 的项。因此 $M_1=t_0,\ M_2=t_0 a_*+t_1+t_0^2/2$，一般 $M_i$ 的单对输出就是 $b_{i+1}$，这里模掉端点的普通对数。由 [Laurent 核 (3)](laurent.md) 得
$$
 F_2=\frac1{16}\sum_{i\ge1}2^{1-i}M_i,\qquad
 [A]F_1-F_2=-\frac18\sum_{i\ge1}M_i
          -\left(1+\sum_{i\ge1}M_i\right)F_2 .
$$
这里 $F_1,F_2$ 是积分核标记。第一式用 $Q_2=(2-L_{b_*}-R_{a_*})^{-1}n_*/8$，第二式用 $[A]Q_1=-(1-L_{b_*}-R_{a_*})^{-1}(n_*/8+n_*F_2)$。在 $[A]F_1-F_2$ 取三阶，得到 $-9M_3/64-3t_0 M_2/32$。故 $\mathcal I_2$ 的第四层 $A^2$ 系数是 $-9b_4/64+3D b_3/32$。

连同前三层 [式 (10)](match.md)，用 $(2+E)^2+2q$，再减去 $W$ 插入的第二层，得到
$$
\begin{aligned}
 c_4^{\rm spec}\equiv{}&
 -\tfrac9{16} b_4+\tfrac38 D b_3-\tfrac58 E b_3
 -\tfrac14 E D^2Y+\tfrac3{16}(E^2+2q)D Y\\
 &-\tfrac3{16}D\mathcal I[W]-\tfrac12\mathcal B(J,P).
\end{aligned}
\tag{5}
$$
$W$ 在去正权常数后只含热源和 $X$，故与 $D$ 交换。此时两端还差 $J-P=X_0$。

## 消去零模

实际上
$$
 \boxed{\mathcal B(X_0,P)\equiv-\mathcal I[H].}
\tag{6}
$$
在 $X_0$ 所在的词上，两种连接均只加一个 $X_0$，故可令其算子同为 $s$。实线完成将 $s^j X_0$ 给成 $(2X)^{j+1}/(j+1)!$，即对系数函数作 $\operatorname{Res}_{s=0}e^{2X/s}ds$。时间导子不作用在这个词上。置 $\kappa=g z(s)$，于是
$$
 s=\kappa/(q-\kappa^2),\qquad
 ds=\frac{q+\kappa^2}{(q-\kappa^2)^2}\,d\kappa,\qquad
 2X/s+2X\kappa=\lambda/\kappa .
$$
将两对的 $\mathcal F_2$ 除去另一对的 $\mathcal F$ 后，余因子为
$$
 \frac{(1-z_l^2)(1-z_r^2)(1-\kappa^2/q)^4}
 {(1+\kappa^2/q)(1+\kappa L_1/q)(1+\kappa R_1/q)} .
$$
而
$$
 (\mathsf L-s)(1-z_l^2)=
 \frac{(L_1-\kappa)(1+\kappa L_1/q)}{q-\kappa^2},
$$
右侧连接同理。于是两 Vandermonde、余因子与 $ds$ 的乘积恰为 $q^{-3}(\kappa-L_1)(\kappa-R_1)d\kappa$。形式换元可先在 $\kappa/q=s+O(q)$ 上换元再缩放。每一固定阶只用有限个留数。在两对的 $q^4$ 前乘中去掉 $q^3$，还有单对的 $q$。额外插入为
$$
 \operatorname{Res}_{\kappa=0}e^{\lambda/\kappa}
  (\kappa-L_1)(\kappa-R_1)d\kappa
 =\frac{\lambda^3}6-\frac{\lambda^2}2(L_1+R_1)+\lambda L_1R_1=-H.
$$
剩下的是单对 $P$，改为 $Q/2$ 只差普通对数，得证。此式解释了两端单独比较双粒子部分时会出现的缺项。


## 四槽读法

将 $[v^2 A^2]_{\rm rat}$ 直接从纯张量逐格求出。只可能从一次 $v^2$ 的字母读 $R$ 或者两次 $v$ 的字母读 $-R$。沿用 [第三层稿 (3)–(6)](match.md) 的末槽和 $f_i,g_i$，有
$$
\begin{aligned}
 c_4^{\rm kin}={}&
 \frac{-D^3 d_R-3D d_{llR}+d_{lllR}}{16}
 +\frac78 D^2 d_{RR}-\frac54D d_{RlR}
 +\frac12 d_{RllR}+\frac18d_{llRR},\\
 d_{lllR}&= -b_4+3D d_{llR}+D^3 d_R,\\
 d_{llly}&=-b_{04}/2+3D d_{lly}-3D^2 d_{ly}+D^3d_y
           \equiv-b_{04}/2-D^3Y .
\end{aligned}
\tag{7}
$$
例如初始 $lR$ 恒为零，但 $llR$ 不能删去。第一行的最后一项来自 $(2+D)^{-3}(1+D)^{-1}$，已先读两次法向赋值后才读两个正幂。$7/8$ 是 $(2+D)^{-1}(1+D)^{-1}$ 的二次项，$-5/4$ 是 $(2+D)^{-1}(1+D)^{-2}$ 的一次项。

在本稿的末四槽空间中，直接有
$$
\begin{aligned}
 d_{llRR}&=(T-C-D)d_{llR},\\
 d_{RllR}&= d_{yyyy}+d_{lllR}+\tfrac18d_{llly}\\
 &\quad{}+D^2(-f_x/2+g_x/4+g_y/2+9g_z/4)
       +DT(f_x/2-g_x/4+g_z/4)\\
 &\quad{}+D(-d_{llR}+d_{yyy})-T^2(g_x+g_z)/4
       +T d_{llR}+CT(f_x+g_x/4-g_z/4).
\end{aligned}
\tag{8}
$$
验证时可从 [末三槽证书](check_third.py) 的 $15$ 维空间出发，加入三末槽及内部禁对后为 $12$ 维。在它左侧接六种字母，再取楔积核及排除内部不同指标的 $d_i d_j$，得到 $26$ 维。$D,T,C$ 分别相当于读普通边界上的 $\eta,\lambda_x-\lambda_z,-\theta_y$。用这三行直接逐格收缩即得 (8)。[精确脚本](check_depth.py) 验证每个基列，不使用任何物理符号表。这里 $g_y\equiv(C+D)Y/2$，由前稿 $d_{ly}=D d_y-f_y=-2g_y$ 得到。

### 消元只用长度三的标记

把 (4) 代入 (8) 的 $d_{yyyy}$，称所得 (7) 为 $c_4^*$。由前稿，
$$
 d_{yyy}\equiv-\tfrac34D^2Y+\tfrac q2Y-\tfrac14\mathcal I[W],
 \quad d_{llR}\equiv D^2Y-b_3,\quad d_{lly}\equiv-D^2Y-DCY.
$$
用 [前稿 (4)–(5)](match.md) 代入其它短尾。在 (5) 用 (6)。纯代数展开得到
$$
\begin{aligned}
 32(c_4^*-c_4^{\rm spec})
 \equiv{}&\big(2D^2 C+22DCT-16DC^2-6DTC\\
 &\qquad{}+16CTC+2CT^2-2T^2C\big)Y-16C b_3-b_{04}.
\end{aligned}
\tag{9}
$$
没有把一般的 $C,T$ 交换。下面直接验证右边为零。

用 $a=a_*,\ r=b_*,\ n_*=a+r$，对 [单对标记](primitive.md) 作用，$Y$ 对应标记 $1$。由该稿 (11) 得
$$
 b_3\ \leftrightarrow\ t_0 a+t_1+t_0^2/2,\qquad
 b_{04}\ \leftrightarrow\
  2(a^3+r^3)+3(a^2r+a r^2+r^2a+r a^2).
$$
在这些标记上执行 $D,C,T$ 的规则为
$$
 D M=-t_0 M,\qquad
 C M=\{n_*/2,M\},\qquad
 T M=\{r-n_*/2,M\}+pM-2q\,\partial_p M .
\tag{10}
$$
花括号为反交换子。第一式是共同热演化的共轭恒等式。另两式在切口左、右各添一个对偶字母。外相位的微分给 $L_1+R_1$，归一化再减去 $2q X$ 形成 $p$。若先前已出现 $p$，对其显式 $X$ 求导还要 $-2q\partial_p$。这些规则只在给定标记与单对词配对之后断言。

把 (10) 用到 (9)，代 $a=n_*-r$，依次以
$$
 n_*^2=t_0 n_*,\qquad n_* r n_*=(t_1+t_0^2/2)n_*
$$
消去相邻或相隔一格的 $n_*$。这是 [原函数稿 (6)](primitive.md) 中的同一连接代数关系。剩下所有系数为零。附 [消元程序](check_depth.py) 同时计算 (7)–(10)，保留不交换次序，最后只用上述两条替换。我们的结论是 $c_4^*\equiv c_4^{\rm spec}$。因 $d_{yyyy}$ 在 (7)–(8) 的系数是 $1/2$，两端连续四次同槽的边界张量至多差一个 $X,L_v$ 普通多项式。

## 恢复全部末四格

[第四层自由度 (7)](fourth_suffix.md) 在本稿的输入下说明，末四格的边界差是一个系数乘
$$
 y\otimes(y-Y_y^{\rm even})\otimes(y-Y_y^{\rm even})\otimes y ,
 \qquad Y_y^{\rm even}=[1-\widehat v].
$$
系数就是上文两端 $d_{yyyy}$ 之差乘 $F_0$ 后按圈数提取。故仍只含 $X,L_v$ 的普通多项式。沿任一 [有序软角](third.md) 将前 $2L-4$ 格换成两种角点赋值，剩余四字在例外曲线上的像非零，两端整边界相同。因此纯多项式各系数均为零，得到 (1)。同一旗点的单位切向提升在总对数次数至少 $2L-4$ 的各层逐幂一致。这里也可由连续同槽的独立纯对数端点比较来固定常数。

## 复算与限制

在本目录运行

~~~sh
uv run python check_cut.py
uv run python check_gas.py
uv run --with sympy python check_fourth_suffix.py
uv run --with sympy python check_depth.py
~~~

第一个程序验证两处整数锚的四腿消元，第二个在低相对阶复核双粒子留数与全纯词，后两个用有理数证明几何及标记恒等式。主要的条件仍是两端的函数空间和 OPE 识别，尤其末四格的内部禁对及三点的额外末槽。不能用这一步反过来主张所有物理前提都已证实。第五层及以下仍有新信息。
