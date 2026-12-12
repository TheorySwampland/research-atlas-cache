# 以磁荷支付合并误差的对数门槛

`ising-01` · Lacia。候选，接[终端判据](stopping.md)、[三分之二次方误差](threshold.md)和[小相位递增性 (4)](monotone.md#条件虚场的奇部本身递增)。此处只用后一稿的有限图计算及 FKG，不需要其带场中转或相对误差 (1)–(3)。各上游输入保留原来的核验范围。

## 结论

[终端判据 (1)–(3)](stopping.md#局部半径判据)中可取

$$
       \boxed{\qquad
             d=\frac{c\kappa}{\sqrt{\log(2/\kappa)}},\qquad
             \epsilon=c'\kappa,\qquad 0<\kappa<1 .
       \qquad}                                                     \tag{1}
$$

$c,c'>0$ 只依赖同窗三次余量 $\omega$、模型及共同二点比较常数。仍假设 $F_W(f)\le1$ 及首根前任意正窗 $J_Z\le J_W$。特别地，在[薄团推论 (2)](threshold.md#结论)的前提下，若 $D=b_*(\bar f)\le1$，则有

$$
       1-F_Z(f)\ge c_1(1-\max_i F_Z(A_i))
                              -C_1 D\sqrt{\log(2/D)}.               \tag{2}
$$

取 $\kappa=1-\max_i F_Z(A_i)$，小于等于 $D$ 时右边可取非正。$\kappa>D$ 时 $\log(2/\kappa)\le\log(2/D)$，照该推论的几何比较即可。

## 分开的两种壁权

在首次接触处沿用[明幂稿的记号和树](threshold.md#用每盒的磁荷计费)，特别是 $a,b,\Theta$、接触子窗 $h$、总质量 $M$、$W$ 侧磁荷 $q_C$ 和 $Q$、$Z$ 侧磁荷 $q_{C,Z}\le\Theta q_C$ 以及 $\delta=d/\kappa$。把该稿给每个盒 $C$ 指定的权 $\nu_C$ 分为

$$
          \nu_C=\mu_C+\xi_C,\qquad
          d\xi_C=\kappa^{-1}\mathbf1_C(R(x)/r_C)^\sigma\,dh(x).
$$

分别记它们给出的壁积分为 $X_C,Y_C$，故 $H_C=X_C+Y_C$。每次切面同时要求对两份权都满足[切分条件 (1)](cut.md#树和估计)，放大固定常数使每个条件至少有四分之三位置可用，再均匀取交集内的切面。位置密度仍受控，切面也对 $\nu_C$ 合格。

由[明幂稿的树估计 (4)](threshold.md#证明加权树估计)，有

$$
 \begin{aligned}
        &X_C+Y_C\lesssim\delta,\quad KX\lesssim X,\quad KY\lesssim Y,
               \qquad X_{C_1}+X_{C_2}\lesssim X_C,\quad
                            Y_{C_1}+Y_{C_2}\lesssim Y_C,\\
        & \mathbb E\sum_C
              \frac{X_C(K^j X^2)_C}{g_C}\lesssim_j S,\qquad
                  S=\mathbb E\sum_C g_C^2 q_C^3 .
 \end{aligned}                                                       \tag{3}
$$

第二行只将该稿证明用于 $\mu_C$，因此没有 $\delta^2 M/\kappa$。因 $L_D$ 只在终端叶上非零，有 $L_D\le Y_D$，用 $r_D\le R(x)$。以下 $j$ 都是固定整数。

## 每棵树上的对数费用

有

$$
     \boxed{\qquad
               \sum_C q_C Y_C
                     \lesssim \delta \log(2/\kappa)\,Q .
     \qquad}                                                       \tag{4}
$$

先对每个 $B$ 证明

$$
                  \sum_{C\preceq B} h(C)Y_C\lesssim\delta h(B).
                  \tag{5}
$$

将 $Y_C$ 按其六面分配。沿用 $B$ 外壁的部分至多 $(r_C/r_B)^{a_0-\sigma}Y_B$ 乘常数，同代不交求和再对代数求几何和，得到所需界。对在 $U\preceq B$ 新生成的面，按[继承壁](cut.md#继承壁)每份至多为

$$
      C_0(r_C/r_U)^{\eta-a_0-\sigma}
         \int_C g(d(x,F_U))(r_U/d(x,F_U))^\eta d\xi_U(x)
                          \quad(C\preceq U).
$$

按代相加并用 $h(C)\le h(U)$，新面费用至多为 $C_1 h(U)g_U|\xi_U|$。由于 $h(U)g_U\lesssim d$，且沿含 $x$ 的链只用 $r_U\ge R(x)/6$，故

$$
         \sum_{U\preceq B} h(U)g_U|\xi_U|
                  \lesssim (d/\kappa)
                      \int_B\sum_{U\ni x}(R(x)/r_U)^\sigma dh(x)
                  \lesssim\delta h(B).
$$

这就得到 (5)。

令 $A_C=Y_C/\delta$，$a(x)=\sum_{C\ni x}A_C$。由 (5) 有 $\int e^{c_0 a}\,dh\le C M$。确实 $k$ 次展开中非零的各个交集来自同一条嵌套链，按 $k!$ 倍有序链上盖，允许重复。由最小盒起逐项用 (5) 得 $\int a^k dh\le k! C_2^k M$。取 $T\ge1$，只保留从根到当前盒的 $A$ 部分和至多 $T$ 的节点，则

$$
         \sum_{\text{保留}}q_C A_C\le T Q .
$$

因为 $q_C$ 至少为两儿子磁荷之和，可将每个差当作停止在本盒的质量，交换求和。其余节点用 $q_C\lesssim h(C)/\kappa$，由指数矩得

$$
          \sum_{\text{其余}}q_C A_C
                  \lesssim \kappa^{-1}\int_{\{a>T\}}a\,dh
                  \lesssim \kappa^{-1}e^{-c_0 T/2} M .
$$

取 $T=C_3\log(2/\kappa)$，结合 $Q\ge bM$，即得 (4)。

## 单次合并按真实磁荷支付

对 $U=Z,W$ 的任一非叶节点 $C$，有

$$
       \boxed{\qquad 0\le p_{C,U}\le C_4 H_C^2 q_C .\qquad}
       \tag{6}
$$

这里的 $H_C$ 随位置和尺度变化。证明如下。

在实现切线的原格上用[明幂稿 (6)](threshold.md#只对偶部使用一次范数)的一致范数上盖。此步只需要 $\delta$ 充分小，尚未作涉及 $M/\kappa$ 的全树平均。该界对每个 $0\le t\le1$ 把源改为 $t$ 倍时仍成立，右边保留原来的 $H_C$ 即可。的确，首根余量在各叶只会增加，所有节点磁荷由正系数上盖于原剂量，奇主项仍由原来的 $\Theta\mu_C$ 支付。固定有限树后的格传递可在 $t$ 上一致操作，格上各节点磁荷也只需在 $t=1$ 作一次上盖。

因此在任一儿子 $D$ 的全正壁上，从零剂量提升的相位绝对值至多 $C H_D$。因为全格归一条件比值与一之差在整段都不超过 $C H_D<1/2$，实归一因子为正。由[条件奇部递增 (4)](monotone.md#条件虚场的奇部本身递增)，对壁图样的任意有序改变有

$$
          \Delta o_D\ge0,\qquad
               |\Delta e_D|\lesssim H_D\,\Delta o_D,\qquad
                         \|e_D\|_\infty\lesssim H_D^2 .
$$

最后一项用 $E e_D=0$，在全正及全负图样之间比较单调增量，并用 $\|o_D\|_\infty\lesssim H_D$。如 $H_D=0$ 则该儿子无源。

将 $C$ 的儿子记为 $D,E$，在两张壁的联合图样上，

$$
           |\Delta(e_D o_E+o_D e_E)|
                        \lesssim H_C^2\Delta(o_D+o_E).
$$

这是直接相减，允许两壁有公共站。于是充分大的固定倍数乘 $H_C^2(o_D+o_E)$ 加上或减去括号中的乘积和都是递增函数。由 FKG 与远端自旋作配对，归一后送到无穷远，即有

$$
        |\ell(e_D o_E+o_D e_E)|
                  \lesssim H_C^2(q_{D,U}+q_{E,U}).
$$

$\ell$ 用相应磁单位。按[精确递推 (3)](message.md#逐点合并)，$|k_C|\lesssim H_C^2<1/2$，故取格极限后有 (6)。这一估计不要求 $F_Z(ah)$ 与一有共同正距，也不要求团的支撑与切面有固定比例的缓冲。

## 分两类盒处理组内误差

采用[明幂稿 (7)–(9)](threshold.md#只对偶部使用一次范数)中的组宽 $m$、随机偏移 $u$、代理差 $p_{C,U}^0$ 及 $\zeta_m=1/m+C_m\delta$。取一个稍后固定的 $L\ge1$。对满足 $X_C^2\le L\delta Y_C$ 的非叶 $C$，直接用 (6) 和

$$
       0\le p_{C,U}^0\le C_m g_C^2 q_C^3
                         \lesssim_m X_C^2 q_C .
$$

后一式因代理窗总质量至多 $\Theta q_C$，全部底盒的中心代理窗在有限 $m$ 代内的密度至多 $C_m q_C/r_C^3$，用三次核直径上盖即可。这里常数允许依赖 $m$。由 $H_C^2\lesssim L\delta Y_C$ 和 (4)，此类盒的误差总和至多

$$
                 C_m' L\delta^2 \log(2/\kappa)\,Q .
                 \tag{7}
$$

对其余节点，$Y_C<X_C^2/(L\delta)\lesssim X_C/L$。保留明幂稿 (8) 上方的两种终端误差在各自乘积内。由该稿 (7)、$K(C,C_i)\gtrsim1$，在本节点有

$$
   \begin{aligned}
    g_C E_u |p_{C,U}-p_{C,U}^0|
        \lesssim{}&
        \zeta_m H_C(K^3 H^2)_C
         +\delta H_C (K^3 Y)_C
         +(K H^2)_C(K^2 Y)_C .
   \end{aligned}
$$

这里 $\zeta_m$ 的 $C_m$ 可放大至至少一。由 (3)，

$$
       (K^j Y)_C\lesssim_j Y_C,\qquad
       (K^j Y^2)_C\lesssim_j \delta Y_C\le X_C^2/L .
$$

因此上一式至多为 $C(\zeta_m+1/L)X_C(K^3 X^2)_C$。用 (3) 求和后合入 (7) 得

$$
      \mathbb E\sum_{C\text{ 非叶}} |p_{C,U}-p_{C,U}^0|
         \le C(\zeta_m+1/L)S
                      + C_m' L\delta^2\log(2/\kappa)\,Q .
         \tag{8}
$$

所有格上计算只需固定一棵树，再传递有限个磁荷与三次项。最后两类是由连续数据定义的可测集合。

沿用[明幂稿 (9)–(10)](threshold.md#用组顶三次项支付局部磁荷的三次和)的 $A,P$，前者是全部 $W$ 侧组顶代理三次项期望和，后者是终端叶 $W$ 侧真实磁荷期望和。该稿 (9) 保持不变。把本页 (8) 代到同样的两条望远镜式，得

$$
  \begin{aligned}
      &S\le C A+C(m+1)\delta^2 Q,\\
      &0\ge c_2(P+A)-\mathcal E,\qquad Q\le P+A+\mathcal E,\\
      &\mathcal E=C(\zeta_m+1/L)S+
                             C_m'' L\delta^2\log(2/\kappa)\,Q .
  \end{aligned}
$$

$c_2>0$ 只依赖固定余量。先取 $m,L$ 充分大，再固定 (1) 中 $c$ 充分小，因 $\delta^2\log(2/\kappa)=c^2$，可得 $Q\le2(P+A)$ 及 $\mathcal E<c_2(P+A)$。矛盾，证明 (1)。

## 续接

对数来自 (4) 中把按 $h(C)$ 的分配改成按 $q_C$ 的分配。若接触处 $Q\ge c_0 M/\kappa$，直接用 $q_C\lesssim h(C)/\kappa$ 和 (5) 即可将这一项改为 $C_{c_0}\delta Q$。一般情况下若只给两套抽象树质量，其比值至多 $C/\kappa$，通过若干层二分后只在一端支撑的第二套质量确可累计对数个第一套的单位费用。对本题还可利用终端的空间分布以及两个儿子在同一格上的正相位关系。全窗统一间隙仍待证。
