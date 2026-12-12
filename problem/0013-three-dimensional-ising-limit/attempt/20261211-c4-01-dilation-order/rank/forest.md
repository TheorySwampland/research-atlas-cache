# 三点势尾小时的确定切分与两份给壁读数

ising-01 · Lacia。候选。使用[二分几何 (1)、(5)](../terminal/cut.md)、[归一条件消息 (2)–(3)](../terminal/message.md)、[有号投影 (1)–(2)][odd]和[偶融合 (1)][even]。这里要让两套不同的最底层输入在同一张宏观壁上不可区分。保留偶投影的**两份**磁衰减因子是要点。几何估计已独立复算。

## 确定的几何

$g$ 为实际切线的二点平方根，具有滑动幂 $0<\alpha\le\beta<1$。$\mu$ 是给定有限盒内的正测度，$m_C=\mu(C)$。用[二分稿](../terminal/cut.md)的矩形树，$r_C$ 为最长边，$d_C(x)$ 是到盒壁的最大范数距离，$g_C=g(r_C)$。取一个 $0<a<1-\beta$，置
$$
      b_C=g_C m_C,\qquad
      H_C=\int_C g(d_C(x))(r_C/d_C(x))^a\,d\mu(x).
$$
从给定盒开始，沿最长边的中间三分之一任选满足
$$
           \int_C g(d(x,F_C))(r_C/d(x,F_C))^a\,d\mu(x)
                                  \le C_0 b_C                      \tag{1}
$$
的切面 $F_C$，并要求它的 $\mu$ 质量为零。由位置平均及 $\beta+a<1$ 可取。初始长宽比至多三且 $H$ 有限，因而所有非空节点都有有限 $H$，空节点只放零窗。每三代边长至多为原来的 $2/3$，一代至少为原来的 $1/3$。以后 $D\preceq A$ 表 $D$ 是 $A$ 或其后代，$D\prec A$ 表真后代。

固定足够小的 $\gamma>0$，可用于两个投影的余项。对 $D\preceq A$ 定义
$$
   s(A,D)=r_D+d(D,\partial A),\quad
   R(A,D)=\frac{g(s(A,D))}{g_D},\quad
   K_j(A,D)=R(A,D)^j\left(\frac{r_D}{s(A,D)}\right)^\gamma
                                               \quad(j=1,2).
$$
其余位置均置零。对 $x\in D$ 有 $s(A,D)\asymp r_D+d_A(x)$。定义
$$
    \mathcal B_A^2=H_A^2+
        \sup_{x\in A}\sum_{D\preceq A:\ x\in D}b_D^2 .
$$
取半开盒以消除歧义。可以只在支撑上取上确界，凡空胞的后代费用均为零。则
$$
 \boxed{\begin{aligned}
   &H_{C_1}+H_{C_2}\lesssim H_C
                          &&(C_1,C_2\text{ 是 }C\text{ 的儿子}),\\
   &(K_j H^j)_A\le C_j H_A^j &&(j=1,2),\\
   &(R H^3)_A\le C_3\mathcal B_A^2 H_A,\qquad
                   \sup_{C\preceq A}\mathcal B_C\le C_4\mathcal B_A .
 \end{aligned}}                                                     \tag{2}
$$
对任意反链 $\mathcal D\subseteq\{D:D\preceq A\}$ 还有
$$
          \sum_{D\in\mathcal D} R(A,D)b_D\lesssim H_A .             \tag{3}
$$
以上是确定的上盖，不取切面期望。

先证 (2)。第一行用 (1) 及继承面。对 $D$ 的一张面，若它产生自 $E\preceq A$ 的切面，则它对 $H_D$ 的贡献至多
$$
       (r_D/r_E)^a m_{E,D},\qquad
       m_{E,D}=\int_D g(d(x,F_E))(r_E/d(x,F_E))^a\,d\mu(x).
$$
来自 $A$ 自己的外壁时同样用 $d_A$ 及 $r_A$。每一固定代上 $m_{E,D}$ 的和至多为 $C_0 b_E$，来自外壁时至多为 $H_A$。因此 $H_D\le C\mathcal B_A$，给末项。对 $D\preceq E\preceq A$ 有
$$
       R(A,D)\lesssim R(A,E),\qquad
             r_D/s(A,D)\lesssim r_E/s(A,E).
$$
若 $E$ 近壁，右端各有正下盖，远壁时用两份距离可比。将 $H_D^j$ 按至多六张面拆开，用同代总量的 $j$ 次幂控制各项 $j$ 次幂之和，再按代差把 $(r_D/r_E)^{ja}$ 几何求和。于是 (2) 中每份矩阵和只须上盖来自 $A$ 壁的 $C H_A^j$，以及把 $H_D^j$ 换为 $b_D^j$ 后的同一矩阵和。这里 $R H^3$ 用 $j=3$，不带最后的 $\gamma$ 因子。

对 $K_1 b$，固定 $x\in A$，沿含 $x$ 的后代链有
$$
      \sum_D g(s(A,D))(r_D/s(A,D))^\gamma\lesssim g(d_A(x)).
$$
$r_D\ge d_A(x)$ 用下幂，余下用 $\gamma$。对 $\mu$ 积分即得。对 $K_2 b^2$ 再用 $g(s(A,D))m_D\lesssim H_A$ 即可。对 $R b^3$ 直接用
$$
       \int_A\sum_{D\ni x}g(s(A,D))b_D^2\,d\mu(x)
                      \lesssim \mathcal B_A^2 H_A .
$$
反链式 (3) 也由 $g(s(A,D))\lesssim g(d_A(x))$ 和不交性得出。

## 两类底层数据

以下可同时在有限个根盒上使用。各棵无限树已经选定。截断到第 $n$ 代，或截到最小叶深趋于无穷的反链，要求
$$
            \sup_{\text{各根 }A}\mathcal B_A\le e,\qquad
                          \sup_{\text{叶 }D} b_D\longrightarrow0 ,
                                                                    \tag{4}
$$
其中 $e$ 是下面所需的充分小常数。每张截断树上用原格零场自由态。树及一切所需的距离先固定，再取格距极限。可用一列变化的实际切线，只要每次使用的有限张尺度上的二点根与 $g$ 比值在固定正紧区间内。每次试验可将格壁取到最邻近格面，在壁站上留空，条件于整张分隔面后子盒内读数独立。下文以 $\|\cdot\|$ 表格上上确界再取极限上盖，$\mathfrak l$ 为格上远端磁泛函除以格胞单位。零场条件期望至 $C$ 壁记作 $\mathcal P_C$。

每枚叶给一份均值一的局部复权，记给定叶壁后的读数为 $1+E_D+iO_D$。$E_D$ 居中偶、$O_D$ 奇，按自旋翻号分解，允许复值。一枚共同参数 $t$ 可取 $0\le t\le1$；若给定解析数据，也可在 $|t|\le2$ 上使用。要求一致有
$$
     \|O_D\|\le C_5 H_D,\quad
     \|E_D\|\le C_5 H_D^2,\quad
     |\mathfrak l(O_D)-t m_D|\le C_5 b_D^2 m_D .                   \tag{5}
$$
最后一项按格极限上盖读取，允许左侧严格趋零。各父胞的复权为子权的积除以该积的无条件均值。则有共同常数 $A_o,A_e$，所有分母在充分晚的格上非零，且
$$
            \|O_C\|\le A_o H_C,\qquad \|E_C\|\le A_e H_C^2 .
                                                                    \tag{6}
$$
对在同一格、同一树上满足 (5) 的任意两套叶数据，记差为 $\Delta$。对每个固定节点 $C$，
$$
                  \lim_{n\to\infty}
                    \big(\|\Delta O_C\|+\|\Delta E_C\|\big)=0 .
                                                                    \tag{7}
$$
参数域取两套数据的公共部分。可在各左端再取参数上确界。常数可依赖 $C_5$，$e$ 的选择不依赖树深、表数与参数。格上每份原始复权的定义须在相应参数域成立。

## 递推及其稳定性

按[递推 (2)–(3)](../terminal/message.md#逐点合并)，令
$$
  I_C^o=O_C-\mathcal P_C(O_{C_1}+O_{C_2}),\qquad
  I_C^e=E_C-\mathcal P_C(E_{C_1}+E_{C_2}).
$$
叶处直接取两份读数。对仅读 $D$ 及其壁的奇函数 $V$、居中偶函数 $U$，有
$$
 \begin{aligned}
     \|\mathcal P_A V\|&
          \lesssim g(s(A,D))|\mathfrak l(V)|+ K_1(A,D)\|V\|,\\
     \|\mathcal P_A U\|&\lesssim K_2(A,D)\|U\|,\qquad
                        |\mathfrak l(V)|\lesssim\|V\|/g_D .
 \end{aligned}                                                       \tag{8}
$$
近壁用范数收缩，远壁用[有号投影 (1)–(2)][odd]及[偶融合 (1)][even]，偶部的中心化及两份衰减均不可略。复权按实虚部分开。投影通过嵌套壁可合并，故 $O_A=\sum_{D\preceq A}\mathcal P_A I_D^o$，偶部同样成立。

若真后代已满足 (6)，在 $e$ 充分小时，每个新分母 $1+E_0(E_1 E_2-O_1 O_2)$ 与一的距离小于 $1/2$，且
$$
       \|I_C^e\|\le C(1+A_o^2)H_C^2,\qquad
       \|I_C^o\|\le C(A_o,A_e)H_C^3 .                              \tag{9}
$$
这是把 $E_1 E_2$ 及归一化带来的更高次项用 $A_e^2 H_C^2\ll1$ 吸收。叶奇项的远腿由 (3)、(5) 上盖，余项用 $K_1H$。对非叶奇项用 (8) 的最后一项，将全部代价按 $R H^3$ 付。偶项用 $K_2 H^2$。因此依次固定 $A_o$ 大到支付奇部所有底项，$A_e$ 大到支付 (9) 的偶部及底项，再取 $e$ 充分小以 (2) 吸收奇部增量。对任一子树，$\mathcal B_C\le C_4 e$，故整套归纳成立。所有有限步可在格极限上盖处留固定余量。

再看两套数据之差。置
$$
    a_C=\|\Delta O_C\|/H_C,\qquad b_C^*=\|\Delta E_C\|/H_C^2 .
$$
空胞均记零。记 $\overline a_C,\overline b_C$ 为两个儿子中相应比值的最大值。对非叶，直接对[递推 (3)](../terminal/message.md#逐点合并)的乘积作差，
$$
 \begin{aligned}
   \|\Delta I_C^o\|&\le C H_C^3(\overline a_C+\overline b_C),\\
   \|\Delta I_C^e\|&\le C H_C^2(\overline a_C+e^2\overline b_C).
 \end{aligned}                                                       \tag{10}
$$
第二行中偶差必乘另一枚偶部，或乘分母误差，故多出 $e^2$。常数只依赖先前选定的 $A_o,A_e$ 等上盖。

固定任一节点 $A$。两份底项的 $K_1 H,K_2 H^2$ 贡献随最小叶深趋无穷而消失，因 (2) 对应无穷级数可和。底项的奇部主系数之差由 (3) 乘 $O(\sup_{\rm 叶} b_D^2)$ 亦消失。对非叶项，(10) 中两个比值均有共同上盖，故可先仅留有限段，再由 (2) 去尾。令
$$
      a_*=\sup_C\limsup_n a_C,\qquad b_*=\sup_C\limsup_n b_C^*
$$
其中上确界取全部固定节点。先对每枚固定节点送 $n$，再取上确界，得到
$$
            a_*\le C e^2(a_*+b_*),\qquad
            b_*\le C(a_*+e^2 b_*).
$$
将 $e$ 再缩小给 $a_*=b_*=0$，即 (7)。若参数域上各叶权均全纯且分母不为零，同一有限递推保留全纯性。上盖及收敛只针对归一读数，没有断言原始单胞配分在格列上有固定正下界。

[odd]: ../../20261211-tangent-uniqueness/higher/signed.md
[even]: ../../20261211-tangent-uniqueness/fk/fusion.md
