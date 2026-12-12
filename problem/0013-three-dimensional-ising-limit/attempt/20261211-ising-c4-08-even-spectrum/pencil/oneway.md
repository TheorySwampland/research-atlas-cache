# 用负光向平移选择实际的两位置权重

本端 Lacia。采用[加强平台动量的磨光全变差极限 (1)](sharp.md)、[压力的加权反对偶图 (8)–(9)](variation.md#压力的加权反对偶逼近)、[压力乘积 (1)–(5)](../charge/product.md)、[单簇图和正密度 (4)](point.md)及其候选上游。在任一实际切线上作证，单簇可在翻号奇部分。$P_1=b-P_2,\ P_2=H_{\phi(\cdot/R)}$ 沿用平台稿，$0\le\phi\le1$ 在零附近为零、一附近为一。$P_1,P_2,b$ 强对易，$\mathcal P$ 表光面应力迹，$H=\mathsf M^2$。

## 选择波与结论

固定光向动量紧带的实光滑窗 $h\in C_c^\infty(0,\infty)$ 和 $\|f\|_{L^2(\mathbb R)}=1$ 的 Schwartz 函数，
$$
      f(s)=(2\pi)^{-1/2}\int \widehat f(t)e^{its}dt,\qquad
                       \widehat f\in C_c^\infty(-2,-1).
$$
第一簇取右楔有界紧局域群光滑算子 $X_1$，第二簇直接取反楔有界紧局域群光滑算子 $X_2$，均翻号奇。允许再作紧支推进磨光。也可取第二枚在右楔而已有平移光滑的有界对楔代表，例如作了推进 Gaussian 的右楔元。置 $x_j=X_j\Omega$，$V_R=e^{-iRk}$。令 $T=T(R)\to\infty$ 且 $T/R^2\to0$，定义
$$
 \boxed{\begin{aligned}
     y_R(t)&=X_1 V_R e^{itb}x_2\qquad(t\le0),\qquad x_R=y_R(0),\\
     Z_R(w)&=h(b)\sqrt b\int_{\mathbb R}
             \frac{\widehat f(t/T)}{\sqrt{2\pi T}}\,
                         e^{-itwb}y_R(t)\,dt .
 \end{aligned}}                                                       \tag{1}
$$
这里和下面凡含 $t$ 的积分都只取窗的负时间支撑。在对应的独立张量空间记 $b_\oplus=b_1+b_2$，$H_{\rm tot}=2(a_1+a_2)b_\oplus-(k_1+k_2)^2$。对 $m\ge2$，记 $N(z)^2=\sum_{j=0}^m\|H^j z\|^2$。

以 $s_1,s_2>0$ 为两单簇的 $b$ 谱变量，$\beta=s_1+s_2$，$w'=s_2/\beta$。记 $n_j,p_j$ 为[外部滤波稿](../charge/filter.md#结论)中单簇 $x_j$ 两槽相同的普通和压力谱。将下面两份测度按 $w'$ 推前，记所得正开区间内的密度为 $n_*(w),p_*(w)$，
$$
 \begin{aligned}
    &h(\beta)^2
      \sum_{j=0}^{m}d\| E_{b_1,b_2} H_{\rm tot}^j(x_1\otimes x_2)\|^2,\\
    &8\beta h(\beta)^2\left(dp_1\,dn_2+dn_1\,dp_2\right).
 \end{aligned}                                                        \tag{2}
$$
第一式为联合谱测度，所有项均在两单簇平移图中。则在任意闭区间 $I\Subset(0,1)$，
$$
 \boxed{\qquad
       N(Z_R(w))^2\longrightarrow n_*(w),\qquad
       \mathcal J(Z_R(w),Z_R(w))\longrightarrow p_*(w)
                                      \quad\text{于 }L^1(I,dw).
       \qquad}                                                       \tag{3}
$$
$\mathcal J=8b\,\mathcal P$ 是保留外部重数的内部压力。若有[正压力的单磁波](point.md#结论)，可令 $h$ 非零且使 $n_*,p_*$ 在 $I$ 有共同的严格正下界和有限上界。实际选择波仍有所有固定阶质量图。其真位置支撑的精化见[固定权重稿](fixed.md)。

(1) 是先给第二簇作普通光向平移，再作总光向平移。没有对不必保持质量平方图的 $P_2$ 取锐谱窗来定义压力两槽。

## 负时间保留了对楔代表

在直接取反楔算子的情形令 $X_2'=X_2$。若第二枚选在右楔，则令 $X_2'$ 是[压力乘积 (4)](../charge/product.md#对楔代表的平移导数)的有界对楔代表。两者都满足 $X_2'\Omega=x_2$，各平移微分也满足同一条件。对 $t\le0$，有
$$
      B_R'(t)=\operatorname{Ad}(V_R e^{itb})X_2'
            \in\mathcal M(W)',\qquad
             B_R'(t)\Omega=V_R e^{itb}x_2 .
$$
原因是反楔在负 $v$ 平移下向内，横移保持楔。$B_R'(t)$ 和它的各阶平移微分都有一致的算子范数界。于是
$$
 \boxed{\quad
    \mathcal P y_R(t)= X_1 V_R e^{itb}\mathcal P x_2
                            + B_R'(t)\mathcal P x_1
                   \qquad\text{于 }\mathcal H_{-2}(a).
        \quad}                                                      \tag{4}
$$
说明 (4) 不要求负平移后的原算子仍在右楔。对 $u\ge0$，$U=e^{iuQ}$ 将右楔送入自身。因此
$$
  (U-I)y_R(t)
     =(U X_1 U^*)(U-I)V_R e^{itb}x_2
                       + B_R'(t)(U-I)x_1 .
$$
这是把 $B_R'(t)$ 移过 $U X_1U^*$ 和 $X_1$。取 $u\downarrow0$ 的单侧强导数，$Q$ 作用于第二簇向量仍有定义，因为 $Q$ 与 $b$ 强对易，横移只将 $Q$ 改为 $Q+2RG+R^2 b$。同式对各阶平移导数成立，因 $B_R'(t)$ 的相应导数仍是该枚导数的有界对楔代表。按[同楔乘积 (5)](../charge/product.md#两次换位)对 $a$ 两次换位，$[a,[a,G]]=0$，便得 (4)。各个 $a^j y_R(t)$ 的 $Q$ 图在固定 $R$ 时对 $t\le0$ 有界，所有普通平移多项式作用在 $y_R(t)$ 上的底空间范数对 $R,t$ 一致有界。故 (1) 中固定 $R,T,w$ 的积分在压力图及所需各质量图存在。对 (4) 乘总 $b$ 的窗和平移，可直接用 $b$ 的强对易。

## 普通波的比较

对 $w\in\mathbb R$ 记
$$
                  q_w(\beta,s_2)=h(\beta)\sqrt{T\beta}\,
                                         f(T(s_2-w\beta)).
$$
有
$$
      \int_{\mathbb R}\|Z_R(w)-q_w(b,P_2)x_R\|^2dw
                                    \le C\,T^2/R^4 .               \tag{5}
$$
确实对 $t\le0$，
$$
 \begin{aligned}
     e^{-itP_2}y_R(t)&=A(t)B'(t)\Omega,\\
       A(t)&=\operatorname{Ad}(e^{-itP_2}) X_1\in\mathcal M(W),\\
       B'(t)&=\operatorname{Ad}(e^{itP_1})\tau_R(X_2')
                                                    \in\mathcal M(W)' .
 \end{aligned}                                                       \tag{6}
$$
两个因子即使用不同的负参数也对易。由[平台上盖 (5)](plateau.md#两份小谱和正时间移槽)的同一谱序，$\|P_2 x_1\|+\|P_1 V_R x_2\|\le C/R^2$。在 (6) 的乘积差中将有差分的一项移到真空旁，即得
$$
           \|e^{-itP_2}y_R(t)-x_R\|\le C|t|/R^2 .
$$
最后在 $b=\beta$ 上对变量 $w\beta$ 用 Plancherel，$\sqrt b$ 的归一恰好抵消 Jacobian。得到 (5)。同样证明给
$$
                      \int_{\mathbb R} N(Z_R(w))^2\,dw\le C_m .
$$
对固定 $H^j y_R(t)$，把平移微分按 Leibniz 展开，每项均是同样的 (1)，各单簇换成固定平移导数。因此
$$
        H^j Z_R(w)=q_w(b,P_2)H^j x_R+o_{L^2(dw;\mathcal H)}(1).
                                                                    \tag{7}
$$
此处右侧先作用 $H^j$ 再乘 $q_w$。证明没有将两者交换。

## 从二维平台谱到权重密度

考虑两份 (1) 类型的波，允许换成同类单簇测试或有限和。由 (5) 及 Cauchy，逐 $w$ 的普通交叉内积在 $L^1(dw)$ 中可换成两端同时乘 $q_w(b,P_2)$ 的读数。也可在一端加光滑总 $b$ 权，在 $h$ 的支撑附近有界即可。以下以相同实窗 $h$ 为例。对模至多一、支于 $I$ 的 Borel 测试 $l$，所用的联合谱窗是
$$
     F_R(s_1,s_2)=h(\beta)^2\int l(w)
                T\beta\, |f(T(s_2-w\beta))|^2\,dw .
$$
它有一致普通上盖、$O(T)$ 的一阶导数上盖。在正象限外或离开一个固定正紧盒时，对 $s_i\ge0$ 的谱只需 $O_N(T^{-N})$ 的尾。具体地 $\beta$ 在正紧段，$\operatorname{supp}l\Subset(0,1)$，所以当 $s_2/\beta$ 与该支撑距离有正下界时可用 $f$ 的迅降。因而可乘上固定的正紧盒光滑窗，保留同阶导数上盖。

选 $T'/T\to\infty$ 且 $T'/R^2\to0$。以[加强平台稿 (1)](sharp.md#结论)的二维核在频率 $T'$ 磨光该窗，普通范数误差至多 $C T/T'$。所以普通两簇测度的配对可以统一换成两份单簇谱的积。对此极限测度，$F_R$ 给出沿权重变量的近似单位。严谨地说，在 $(\beta,w')$ 坐标，已知固定正紧带上的密度可积。对几乎每个 $\beta$，用 $T\beta\,|f(T\beta\,\cdot\,)|^2$ 卷积给 $L^1(dw')$ 收敛，再按 $\beta$ 支配积分。可能的边界真空项已由尾界消去。于是对全部 $l$ 一致收敛到按 $w'$ 推前的读数。结合 (7) 逐项计算 $N^2$，正是 (3) 第一式，独立张量上的平移多项式为 $H_{\rm tot}$。

## 对压力先用普通波逼近

对每个固定 $\epsilon>0$，按[全变差稿 (8)–(9)](variation.md#压力的加权反对偶逼近)，在
$$
                 \|W\|_{\mathscr Z}=\|(1+a)^{-2}(1+k^2)^2 W\|
$$
中取右楔的 $Y_1$ 与反楔的 $Y_2$，均为翻号奇的紧局域光滑算子，使 $\|\mathcal P x_j-Y_j\Omega\|_{\mathscr Z}<\epsilon$。该逼近只需各自的楔稠密性和横向平移磨光，两楔均成立。由 (4) 得
$$
    \|\mathcal P y_R(t)-d_R(t)\|_{\mathscr Z}\le C\epsilon,\qquad
       d_R(t)=X_1 V_R e^{itb}Y_2\Omega+Y_1 V_R e^{itb}x_2 .          \tag{8}
$$
第二项使用 $B_R'(t)$ 与 $Y_1$ 对易。这里 $C$ 与 $R,t,\epsilon$ 无关。令 $D_R(w)$ 表用 $d_R(t)$ 替换 (1) 中 $y_R(t)$ 的波，$D_R(w)$ 是两份同类选择波之和。对 (8) 在 $b$ 谱上使用 (1) 的 Fourier 归一和 (8) 所引的正紧带图比较，得
$$
     \int\|(1+H)^{-2}(\mathcal P Z_R(w)-D_R(w))\|^2dw
                                                       \le C_h\epsilon^2 .
$$
其中 $\mathcal P Z_R$ 按反对偶读。再用 $\int\|(1+H)^2 Z_R(w)\|^2dw\le C$，便有
$$
       \int\big|\mathcal J(Z_R(w),Z_R(w))
                    -8\langle b Z_R(w),D_R(w)\rangle\big|\,dw
                                                  \le C_h'\epsilon .
$$
由上节，固定 $\epsilon$ 的普通配对在 $I$ 上按一次范数收敛。极限由单簇给出，其中一份单簇的压力谱换成对应的 $Y_j\Omega$ 与 $x_j$ 的交叉谱。换回时在相关正紧带上的全变差误差至多 $C_h\epsilon$，由单簇的 (8) 型图比较及 $\|(1+H)^2 x_j\|<\infty$ 即可。让 $\epsilon$ 趋零得 (3) 第二式。

## 一份固定的正下界

给定 $I$，预先取实光滑非零 $h$ 支于任意一个正紧段。选正紧矩形使所有 $\beta\in\operatorname{supp}h,\ w\in I$ 对应的 $(\beta(1-w),\beta w)$ 严格在矩形内。用[逐点稿 (4) 的证明](point.md#在一个固定开盒上给正的极限密度)，在这个矩形上同时给 $n_j,p_j$ 的密度一致正下界和上界。第二簇在反楔作相同逼近，该楔的压力图稠密性由楔反射给出。两簇均可用任意固定阶数 $s>1$ 的紧支 Gevrey 推进窗保证一次推进图逼近。反楔本身给出负时间所需的有界代表，因而不必加解析推进窗。外部的 $h$ 已固定，故 (2) 两份密度的上下界由 $\int \beta h(\beta)^2\,d\beta>0$ 和该矩形上的上盖下盖得到。$N$ 的下界只用 $H^0$ 项。

**范围。** 选择时 $s_2$ 的第二簇平移参数必须在负侧，保持的是对楔代表。实际波是平移积分 (1)，$q_w(b,P_2)$ 只在普通范数中比较。没有将其直接代入压力的图式。
