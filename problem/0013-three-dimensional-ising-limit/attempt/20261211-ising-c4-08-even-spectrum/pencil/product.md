# 位置乘积与自旋投影的径向局部性

取[正弦变换 (1)](local.md)的条件，仍用伸缩不变概率、有限的剪切谱系数，$Cd=0$、位置三阶矩及被选通道的自旋半阶。下文不再增加联络正则性。仍用 $e_R=\mathbf1_{\{|S|\le R\}}e$ 及 $W_R^*=\mathcal S (S e_R)^*$。

令 $F$ 是若干实光滑紧支剖面 $g_i$ 满足 $g_i(0)=0$ 的位置读数 $G(g_i)$ 的多项式，常数项为零。容许复系数。固定 $p\ne0$。则 $W_R^*(F Z_p)$ 在开长度半轴有分布极限 $W^*(F Z_p)$。对任意光滑 $h$ 在近零恒零且在无穷端为常数，有
$$
   \boxed{\qquad
   W_R^*\!\big(h(\lambda) F Z_p\big)\longrightarrow
                         h(\lambda)\,W^*(F Z_p)
                \quad\text{于 }\mathcal D'(0,\infty).
   \qquad}                                                          \tag{1}
$$
用[正弦变换 (1)](local.md)还可加回任意常数项，此时未乘 $h$ 的常数项在右边按 $2ip\sigma e^{-|p|\lambda}$ 解释。$p=0$ 且多项式无常数项时的情况可直接用[一槽配对](../rotation/radius.md)的乘积版本在径向测试上读取，本文不在 $p=0$ 处使用自旋截断的强收敛。

## 两种链式配对

先按伸缩和反射取 $p=1$，令 $F$ 为实。用[自旋消项稿 (3)–(6)](shift.md)的 $X_R,B_R$。记 $B(X_R,F)$ 为 [07 乘子链式 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md)中两重对易子的混合乘子。对 $F=G(g)$ 有
$$
 \begin{split}
 B(X_R,F)&=G(xg_R'g'-g_R'g-g_R g')+G(g_R')F+G(g')X_R,\\
 B(\kappa,F)&=G((x^2+\kappa)g'-2xg).
 \end{split}
$$
第二式将 $\kappa$ 作为位置概率所在谱点的乘子。对一般 $F$ 用乘积法则。凡 $X_R$ 只取值于同一固定紧集，混合乘子一致有界，因为 $g,g'$ 紧支且 $|G(g_R')|\le2\sqrt{X_R}$。$R\to\infty$ 时第一式逐点趋于第二式。所有带 $X_R$ 的链式都可以如自旋消项稿 (4) 后的证明，先将平台剖面加一个更大的紧支截断。

给定光滑 $H$ 在小正轴恒零、导数紧支，$h(\lambda)=H(\lambda^2)$，链式为
$$
 \begin{aligned}
 J H(X_R) F Z_1
   ={}&H(X_R) JF Z_1+F H'(X_R)(J X_R Z_1-2i X_R Z_1)\\
      &-\tfrac12 F H''(X_R)B_R Z_1-H'(X_R) B(X_R,F) Z_1 .
 \end{aligned}                                                      \tag{2}
$$
由 07 乘子链式，$F Z_1\in\mathcal V,\ JF Z_1\in\mathcal V^*$。故 $H(X_R) JF Z_1$ 在反对偶一致有界，乘子界同[正弦稿 (4)](local.md)。该稿 (4) 的两式将 $H(X_R)Z_1$ 分别换为 $H(X_R)F Z_1$ 仍成立，首式使用 (2) 及混合乘子上盖，次式用 $F$ 在 $\mathcal V$ 有界。

对任意与 $H$ 同类的函数 $K$，写
$$
    T(K)=\langle K(\kappa)Z, JF Z_1\rangle .
$$
将 (2) 中 $H$ 换成 $K$，以[短长度测试](shift.md#短长度的测试)配对。左侧恰为零，因右边每项在小长度上消失。得
$$
 \begin{split}
   \lim_{R\to\infty}\langle F K'(\kappa)Z,J X_R Z_1\rangle
     ={}&-T(K)+2i\langle Z,\kappa K'(\kappa) F Z_1\rangle\\
         &+\langle Z,K'(\kappa) B(\kappa,F) Z_1\rangle .
 \end{split}                                                       \tag{3}
$$
确实 $K(X_R)Z\to K(\kappa)Z$ 在 $\mathcal V$ 中，普通范数用 $K$ 在小端消失且有界，质量型用自旋消项稿 (6) 的方差方法。仅需趋零时，导数方差受 $C_K\mathbf1_{\lambda\ge\delta}$ 控制即够。$K'(X_R)$ 在与 $J X_R Z_1$ 配对时换成 $K'(\kappa)$，这里仍需要 $o(R^{-1/2})$ 的误差，由该稿 (6) 加 $F$ 的质量图乘子界取得。$B_R$ 项同一估计允许多乘有界 $F$，混合项则取普通支配收敛。

## 消去混合项

取任意实 $b\in C_c^\infty(0,\infty)$，如正弦稿设
$$
      a(\lambda)=\lambda^{-1}\int_0^\lambda t b(t)dt,\qquad
      A(\lambda^2)=\lambda a(\lambda)/\sigma .
$$
于是 $a d=A(\kappa)Z$，$A'(\lambda^2)=b(\lambda)/(2\sigma)$。配对 (2) 与 $a d$，令 $K(0)=0,\ K'=A H'$。右边含 $J X_R Z_1$ 的一项用 (3)，因为同一质量图逼近允许换为 $F A(\kappa) H'(\kappa)Z$ 作测试。具体 $A(\kappa)$ 是光滑有界长度乘子，导数仅在紧带，故在质量图有界。含 $B_R$ 项仍由自旋消项稿 (6) 处理。其余两项分别与 (3) 的 $2i$ 项和 $B(\kappa,F)$ 项恰好抵消，故
$$
             \lim_{R\to\infty}\langle a d,J H(X_R) F Z_1\rangle
                       =T(AH-K).
$$
左边按自旋消项稿 (11) 可以换成 $\langle b,W_R^*(h F Z_1)\rangle$。右边因 $(AH-K)'=A'H$，恰等于
$$
       \langle a_h d,J F Z_1\rangle,\qquad
                   a_h(\lambda)=\lambda^{-1}\int_0^\lambda t b(t)h(t)dt .
$$
对任意 $c\in C_c^\infty(0,\infty)$，用 $\mathcal S c=m\mathcal H a_c$，此处 $a_c(\lambda)=\lambda^{-1}\int_0^\lambda t c(t)dt$。有
$$
 \lim_{R\to\infty}\langle c,W_R^*(F Z_1)\rangle
       =\langle a_c d,J F Z_1\rangle .
$$
因为 $e_R\mathcal H a_c\to a_c d$ 在质量型域，右槽在反对偶。该式对 $c$ 连续，确立所称分布极限。取 $c=b h$ 即得 (1)。复系数与复测试由线性和反线性恢复。

此处若另有 $e\in\operatorname{Dom}S$，则 $W_R^*\to W^*$ 为有界算子的范数收敛，(1) 的等式直接是普通向量等式。无此前提时，每个 $F$ 均先固定，未把弱极限当作全空间的有界角算子。
