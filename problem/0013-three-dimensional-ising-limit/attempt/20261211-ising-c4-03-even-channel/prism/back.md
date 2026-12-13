# 固定应力动量的反序读数

ising-max-03，Lacia。逐条题定切线，沿用[光轴张量](jet.md)、[平移荷 (1)–(5)](ward.md)（`cae23b0e`）。用 02 [光线首项 (1)–(5)][line]、[单侧模界 (1)][apex]，t16w [异带 (7)][high] 和应力、磁场能量界，所读前三稿的 blob 为 `efdce3c336ae`、`6472c09b281e`、`d1bd4aa55cda`。保留这些输入的候选范围。写 $\delta_+=\beta-1/2<1/4$，$h_X(r)=\sqrt{K_X(1/r)/r}$。

## 反序界

在应力动量片 $q_u>0$ 上取 $y=q^2,\ z=2q\cdot p=2q_u b$。任给 $\chi\in C_c^\infty(\mathbb R\times(0,\infty))$，$L\to\infty$ 时
$$
 \boxed{\begin{split}
       |\langle A(y-Ld,-Ld),\chi(y,d)\rangle|
       +|\langle C(y-Ld,-Ld),\chi(y,d)\rangle|
                              &\le C_\chi h_X(\sqrt L),\\
       |\langle G(y-Ld,-Ld),\chi(y,d)\rangle|
                              &\le C_\chi L^{-2}h_X(\sqrt L).
 \end{split}}                                                      \tag{1}
$$
$A,C$ 见[软磁输出 (2)](tensor.md)，$G$ 为平移归一后的单核。第二行至多为 $O_\chi(L^{-2+\delta_+/2})$。常数只用固定紧盒和有限阶半范数。$y$ 可跨过零。$d$ 在此是无量纲变量，第一槽允许为负，因用的是**负输出频率**的支撑。

## 先估高纵频处的磁系数

$D$ 局域在半径 $R\ge1$ 的普通菱形，令 $B_D=\|D\Omega\|+\|D^*\Omega\|$。对任意 $0<c_0<C_0$，
$$
 \boxed{\qquad
       \| f_D(b)\|_{L^2(c_0 L\le b\le C_0 L,\,db/b)}
                        \le C(1+R)^\beta B_D,\qquad L\ge1 .
        \qquad}                                                    \tag{2}
$$
可取包含支撑的原点菱形。证明先在有界元上作，取 $w=e^{-H/L}D\Omega$，$H=(a+b)/\sqrt2$，$B=b(Y^2+\Lambda^2)$。由单侧模界，
$$
       \|w\|\le B_D,\qquad \|\sqrt B\, w\|\le C R\sqrt L\,B_D .
$$
将上述 $b$ 段的 $w$ 按 $(Y^2+\Lambda^2)^{1/2}\le R$ 及上端 $r=2^j R$ 的二幂环分为 $w_j$，有 $\|w_j\|\le C2^{-j} B_D$。每片的首项系数是 $\int c_X(w_j(b,Y))\,dY$，在 $db/b$ 上范数至多
$$
                C\sqrt r\,h_X(1/r)^{-1}\|w_j\|
                          \le C r^\beta 2^{-j} B_D .
$$
见光线稿 (3)。确切地说，这里也可先按[横频稿 (2)](light.md)在 $k,M\le\epsilon$（横频取绝对值）作归一平均。当 $r\epsilon\le1$ 用该片短带上盖，当 $r\epsilon>1$ 用普通空间上盖再除以 $\sqrt\epsilon\,h_X(\epsilon)$，仍由上式控制。故可合并后取极限。所得系数为 $e^{-b/(\sqrt2 L)} f_D(b)$，因固定 $L$ 后热乘子在所读低带一致趋于该值，直接用光线稿 (2)。在高纵段除回的代价有界。$\beta<1$ 即得 (2)。两腿同时极逼近把同一式给到从属乘积。

## 一枚高频磁窗在固定应力之后

令
$$
          D_L=\phi(F_L)T(g),\qquad
          F_L(u,v,x)=l(u)L h(Lv)j(x),
$$
$x$ 暂表横坐标，$\widehat h_+$ 支于正紧带，$l,j,g,h$ 是时空相应维数的 Schwartz 测试。则
$$
        \|f_{D_L}(b)\|_{L^2(c_0 L\le b\le C_0 L,db/b)}
                          \le C h_X(\sqrt L) .                      \tag{3}
$$
先看真空波。$T(g)\Omega$ 在所有普通能量图，另一序伴随真空波为零，因 $\phi(F_L)^*\Omega=0$。按 $1+a+b\asymp E$ 分输入，在 $E\le c L$ 取 $c$ 充分小，输出 $b\asymp L$。交换两轴后使用异带 (7)，原文的 $Q$ 取 $L$ 的固定倍，$R$ 控制本页的 $a$。先按 $\operatorname{ad}_a$ 的二幂片 $D$ 分解 $l$，可取 $R=C(E+D)$，每片测试的半范数任意次快降于 $D$。$L h(Lv)$ 的 $dv$ 一次代价固定，逐 $v$ 用纵平移即可。在该稿证明的式 (2) 保留真实磁倍率，半宽 $l_0=L^{-1/2}$，故输出上界包含
$$
                 l_0\,\sqrt{K_X(l_0)}\,l_0^{-1/2}
                     =h_X(\sqrt L).
$$
这只使用输出 $b$ 的固定倍率区间，不须带中心的导数。$E\ge c L$ 用普通磁能量及 $T(g)\Omega$ 的任意次图快降，得到 $\|D_L\Omega\|\le C h_X(\sqrt L)$。

为用 (2)，在 $u,x$ 及 $T$ 的全部坐标作单位盒分解，半范数上盖有任意次位置快降。对 $h$ 在**原**坐标 $v$ 乘紧支平台，覆盖 $|v|\le1$，所删尾在任意固定 Schwartz 半范数均为任意次 $L$ 小，按单位盒分解再用两场能量图及 (2) 即可。中央份在 $b$ 转移上与原窗差同样小。伴随端先用未切 $v$ 时的精确零，尾再按高图控制。这样每份 $B_D$ 的上界仍有上述倍率和位置快降。付定位盒的 $(1+R)^\beta$ 后可和，证 (3)。光线首项的温和性保证这一局域和确为对应的 $f_{D_L}$。

## 固定 $q$ 后使用反序

在 $b=-Le<0$，$e$ 正紧，按 $V(q,p)$ 的约定，应用首项的是 $T(x)\phi(0)$。共轭后正是上节的次序。磁窗所得 Fourier 因子在 $q$ 的一个固定紧盒上，去共轭前是
$$
              \widehat l_+(q_u)
              \,\widehat h_{\rm neg}\big((-Le+q_v)/L\big)
              \,\widehat j(k_q)
$$
其中 $\widehat h_{\rm neg}$ 支于负半轴，取它在整个所需区间恒为一。具体即先在 (3) 取相反变换的共轭。其余两窗亦取 Fourier 平台，覆盖该紧盒。应力窗的 Fourier 变换取紧支于盒中，实空间允许 Schwartz 尾。公共平移相位说明没有其它 $L$ 因子。故由 (3) 得
$$
       |\langle V(q,-Le n),U(q,e)\rangle|\le C_U h_X(\sqrt L)       \tag{4}
$$
对任何固定紧支光滑 $U$ 成立，支在 $e>0$，并逐张量分量成立。先取张量积测试，再在固定稍大盒中作 Fourier 级数，因 (3) 的常数只用有限阶半范数，系数费用可和。

取 $q_u$ 在一枚正紧段，用光滑坐标 $(q_u,k_q,y,d=2q_u e)$，把 Jacobian 吸收到测试中。在 $q_u,k_q$ 上另乘积分一的固定窗，用 $q_u^{-2}V_{uu}$ 和迹两项，即为 (1) 第一行。平移荷稿 (1) 中 $r-z=y$ 留在固定紧段，$\delta_0(r)$ 在 $r=y-Ld$ 上对大 $L$ 不贡献。再除以 $L^2d^2$ 给第二行。

[line]: ../../20261211-ising-c4-02-entropy/beam/line.md
[apex]: ../../20261211-ising-c4-02-entropy/beam/apex.md
[high]: ../../20261211-conformal-locality/marginal/negative.md

