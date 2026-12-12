# 只保留有限零层环带的两端比较

Lacia，ising-12。固定题定三维最近邻单位键、临界零场无限体积自由态。采用 02 [盘心 (3)–(6)](../../20261211-ising-c4-02-entropy/front/center.md)、[远点 (1)–(5)](../../20261211-ising-c4-02-entropy/front/remote.md)、[内外 (1)–(3)](../../20261211-ising-c4-02-entropy/front/dual.md)、[盘缘 (4)](../../20261211-ising-c4-02-entropy/front/rim.md)和各自候选前提，特别用[滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)中的 $1/2<\alpha\le\beta<3/4$。这里的纯态取自**同一零层环带的真实边际**。没有把全模型限制为环带图上的自由边界模型。也不同于 03 [连续同心盘首项](../../20261211-ising-c4-03-even-channel/annulus.md)的两枚分离代数。

## 有限矩阵

令 $I_r$ 为零层欧氏开盘，$Q_r$ 为零层最大范数闭方片。取正整数 $R$ 及小 $0<\epsilon<\epsilon_0$，$\epsilon^2 R\ge1$。依次把零层分为
$$
   A=I_{\epsilon^2 R},\qquad
   B=I_R\setminus A,\qquad
   C=Q_{R/\epsilon^2}\setminus I_R,\qquad
   D=Q_{R/\epsilon^2}^{\,c} .
$$
有限核 $T'(b,c)=\sqrt{\Pr(B=b,C=c)}$，内外都用计数空间。写 $H_B=(T'T'^*)^{1/2}, H_C=(T'^*T')^{1/2}$。$g=\sqrt{G(Re_0)}$，在另两个半径 $r=\epsilon R$，$L=R/\epsilon$ 上选非负总权一的自旋平均，权分别至多 $C_0 r^{-2}, C_0 L^{-2}$，令
$$
        F=\sum_{r\le |x|\le2r}\!a_x\sigma_x/g,\qquad
        H=\sum_{L\le |y|\le2L}\!c_y\,g\sigma_y/G(y).
$$
内窗只在 $2\mathbb Z^2$ 偶子格取站，以使用 02 的镜差。可分别取允许站的等权平均。两窗只读 $B,C$，都不含盘心或格外记录。则存在共同 $\delta>0$，使
$$
    \boxed{\begin{aligned}
       Q_B&=\operatorname{tr}(H_B F H_B F)=\Gamma_R+O(\epsilon^\delta),\\
       Q_C&=\operatorname{tr}(H_C H H_C H)=\Xi_R+O(\epsilon^\delta),\\
       P&=\operatorname{tr}(F T' H T'^*)=1+O(\epsilon^\delta).
    \end{aligned}}                                                 \tag{1}
$$
取任意 $\epsilon=\epsilon_R\to0$ 且 $\epsilon_R^2 R\ge1$。在上述前提下，
$$
 \boxed{\quad
     \text{完整 C}\quad\Longleftrightarrow\quad
            Q_B Q_C-P^2\to0
       \quad\Longleftrightarrow\quad
            Q_B+Q_C-2P\to0 .
       \quad}                                                      \tag{2}
$$
例如取 $\epsilon=R^{-1/3}$，只涉及零层上半径从 $R^{1/3}$ 至 $R^{5/3}$ 的有限部分，两个磁窗分别取 $R^{2/3},R^{4/3}$。也可按先 $R$ 后 $\epsilon$ 的次序用上极限趋零。式 (2) 两个量在任意有限表上都非负，由 Schmidt 基中的 Cauchy 和平方差展开得到。第一项用 02 盘缘的乘积判据，第二项充分性可直接由 $Q_B Q_C\ge P^2$ 和 $(Q_B+Q_C)^2\ge4Q_B Q_C$，必要性再用 02 固定点的 $\Gamma_R,\Xi_R\to1$。

## 两侧远记录的等距替换

以 $a,b,c,d$ 表四组图样，在原全层上用 $A,B$ 的计数和 $C,D$ 的联合边际作参考。定义
$$
    T(a,b;c,d)=\sqrt{\pi(a,b\mid c,d)},\qquad
    T_0(a,b;c,d)=\sqrt{\pi(a\mid b)\pi(b\mid c)} .
$$
$T_0$ 正是 $T'$ 的内外等距嵌入。内端把 $b$ 指标旁追加条件平方根列 $\sqrt{\pi(a\mid b)}$，外端从计数空间送 $f(c)$ 至 $f(c)/\sqrt{\pi_C(c)}$，对 $d$ 常值。各自保持 $F,H$ 的乘法作用。有
$$
                 \|T-T_0\|_{\rm HS}\le C\epsilon^{1+\alpha}.       \tag{3}
$$

在 $T$ 中先把 $\pi(a\mid b,c,d)$ 换成 $\pi(a\mid b)$。取 $Q_{\lfloor R/2\rfloor}\setminus A$ 为 02 远点稿单环的已知部分。给出该环后，整份更外部记录使 $a$ 的条件密度改变的对数绝对值至多为该稿 $d(f)$，它有常数上盖，且
$$
       E d(f)\le C \epsilon^2 g_{R/2}/g_{\epsilon^2R}
                              \le C\epsilon^{2+2\alpha},
                \qquad g_s=\sqrt{G(\lfloor s\rfloor e_0)} .
$$
改成只给出更外部的一部分亦有同一界，故给出整份 $b$ 后再给出 $c,d$ 的对数改变至多为 $2d(f)$。两条件平方根的二次距离至多 $C d(f)^2\le C'd(f)$。以 $b,c,d$ 的实际联合律平均，这就是第一次换列的 Hilbert–Schmidt 误差平方上盖。

再将 $\pi(b\mid c,d)$ 换成 $\pi(b\mid c)$。应用 02 的单环，内组为整个 $I_R$，外方片半宽取 $R/\epsilon^2$。已知环恰为 $C$，对内组先遗忘 $a$ 仍有同一赔率上盖。其期望至多 $C\epsilon^2 g_{R/\epsilon^2}/g_R\le C\epsilon^{2+2\alpha}$。内侧 $\pi(a\mid b)$ 的质量为一，故同样得第二次换列的误差平方，三角不等式得 (3)。

## 配对误差只付四矩

由 (3)，对 $K=T,T_0$ 的左侧平方根 $Q=(TT^*)^{1/2}$，$Q_0=(T_0T_0^*)^{1/2}$ 有
$$
           \|Q-Q_0\|_{\rm HS}\le \sqrt2\,\|T-T_0\|_{\rm HS} .
$$
右侧平方根同样。确实取自伴块矩阵 $\left(\begin{smallmatrix}0&K\\K^*&0\end{smallmatrix}\right)$ 的绝对值。在两份本征基间用 $||x|-|y||\le|x-y|$，得 Hilbert–Schmidt 差不增。可压到两核行列的共同有限维张成计算。对角乘法 $F$ 有
$$
  \|F Q F\|_{\rm HS}^2
     \le \operatorname{tr}(Q^2 F^4)=E[F^4],
$$
由两槽 $F^2$ 乘积用算术平均上盖。$Q_0$ 的相应边际相同，右端 $H$ 也同理。由此
$$
 \begin{aligned}
  |\operatorname{tr}(Q F Q F)-Q_B|
       &\le C \epsilon^{1+\alpha} \sqrt{E F^4},\\
  |\operatorname{tr}((T^*T)^{1/2}H(T^*T)^{1/2}H)-Q_C|
       &\le C \epsilon^{1+\alpha}\sqrt{E H^4}.
 \end{aligned}                                                     \tag{4}
$$
这里用了嵌入保持两端乘法。两项四矩平方根各至多 $C\epsilon^{-2\beta}$。确实内窗二点求和给 $C g_r^2/g^2$，外窗用 $G(y)\asymp g_L^2$ 后给 $C g^2/g_L^2$，再用 Wick 上盖。故 (4) 的误差为 $O(\epsilon^{1+\alpha-2\beta})$，指数严格正。交叉项 $P=E[FH]$ 无换列误差，因为始终保留 $B,C$ 的整个真实边际。

## 两窗的单位

在全层上，02 [远点式 (1)](../../20261211-ising-c4-02-entropy/front/remote.md)给出
$$
           \|V_R(H)-Z_R\|_2\le C\epsilon^\nu .
$$
内端有 $\|\rho^{1/4}F\rho^{1/4}-X_R\|_2\le C\epsilon^{(1-\beta)/2}(1+|\log\epsilon|)^{1/4}$。这里只需将 02 盘心稿 (5) 的末窗由原点小窗换成上述内环窗。两窗间的差仍逐点是偶子格上相距 $O(r)$ 的差的概率平均，未归一时的夹持迹范数由该稿 (3) 控制为 $C g r/R$。普通方差为 $O(g_r^2)$，按同稿截去 $C_1\sqrt{1+|\log\epsilon|}\,g_r$ 以外的尾即得所述误差。两份向量的交叉项恰是 $P$，以 $\langle X_R,Z_R\rangle=1$ 及两范数的一致上盖得 (1)，允许取
$$
        0<\delta<\min\{1+\alpha-2\beta,\ (1-\beta)/2,\ \nu\}.
$$

**适用范围。** (1) 已把所有读数放在单一有限原格环带上，保留的是正实概率边际，$H_B,H_C$ 取算子的正平方根。并未把平方根矩阵元当成正数。仍缺 (2) 的小量，尤其互反半径本身没有给出两窗等距交换。
