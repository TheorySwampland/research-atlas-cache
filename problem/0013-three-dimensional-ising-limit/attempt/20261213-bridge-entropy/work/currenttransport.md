# 补偿后的质量能量必须出现幂级增长

## 1　结果

采用[复线段压力 (4)–(6)](boostloss.md)、[截锥读数](boostcone.md)、[磁网的下半连续性 (5)](anglegap.md)、02 [逐条截锥判据][outer]、[内部质量型 (1)–(4)][internal]与[原长度的径向速度 (1)][radial]及各自候选前提。不使用磁权概率，不要求二点纯幂。

在复线段稿的 $d\omega(x)=\sqrt{\pi/x}\,e^{-x/4}dx$ 直积分中用
$$
       H(x)=2M^2/x,\qquad Q(x)=x\Lambda^2/2,\qquad B=\sqrt Q,
$$
把它们也记为整份直积分的算子。$H$ 是按光向动量换算的内部**质量平方**。记
$$
 \begin{split}
 F_X(y)(x)&=e^{iyQ(x)}J\exp\!\left(-\frac{m^2}{2x(1+iy)}\right),\\
 N_X(y)&=\|F_X(y)\|^2=\exp L_X(\log(1+y^2)),\\
 \mathscr M_X(y)&=\frac{\|\sqrt H F_X(y)\|^2}{N_X(y)} .
 \end{split}
$$
这里 $F_X(y)$ 是复线段稿的 $F(iy)$，$L_X(t)=\log[e^{-t/2}K_X(e^{-t/2})]$。以下质量能量都在乘了真实长度相位**以后**计算，且不将输出投回单磁。

**候选定理。若 C 失败，存在一条实际归一磁切线 $Z$，使每个充分大的实数 $Y$，取同一个 $Z$ 的换单位版本**
$$
                 X=\sigma_{\frac12\log(1+Y^2)} Z
$$
**都有**
$$
       \boxed{\qquad \int_Y^{Y^{4/3}}\mathscr M_X(y)\,\frac{dy}{y}
                              >Y^{1/4} .\qquad}                   \tag{1}
$$
这里 $\sigma_t$ 仍是将长度乘 $e^t$ 后恢复单位二点。反过来，C 成立时每条切线的 $\mathscr M_X(y)$ 恒为 $2(\Delta_X-1/2)$。因此即使能量上盖有小正幂损失，仍可能足以选定整场。零损失情形见第 7 节。

证明利用相位补偿后的对数时间方程。其主项把真长度沿特征线收缩。若起初有严格的截锥模期望，那么有一份非零的复相位变化也要跟着收缩。下面用两个相邻时刻的交叉配对搬运这份相位，避免对无界质量能量再求导。

## 2　型与边界方程

记 $\mathcal V=\operatorname{Dom}\sqrt H$，取含普通范数的图范数。内积右线性。设
$$
        C=i[H,Q].
$$
这处 $C$ 只表示对称型，涉及题面时写 Comparator C。由[内部质量型][internal]及相反的两份缩放因子，在 $\mathcal V\cap\operatorname{Dom} B$ 上有
$$
 \begin{aligned}
   e^{iyQ}H e^{-iyQ}&=H-y C+4y^2Q,\qquad
   |C[v]|\le4\|\sqrt H v\|\|Bv\|,\\
   [m(B),C]&=4i Bm'(B).
 \end{aligned}                                                     \tag{2}
$$
$m$ 取光滑有界长度窗，常值尾允许。第二行是[径向速度][radial]的极化。给 $g=m^2$，取 $G$ 满足 $G'(r)=2r g(r)$，有
$$
      \tfrac12(g C+Cg)=i[H,G(B)],\qquad
   |\langle v,i[H,G(B)]v\rangle|
                    \le 2\|\sqrt H v\|\,\|G'(B)v\| .               \tag{3}
$$
$g$ 支撑有界。第一式可先对 $G(B)$ 为 $Q$ 的多项式作双交换，再以光滑紧截断的 Fourier 演算传递。具体在 $g$ 的支撑外稍远处将 $Q$ 改成平尾光滑函数，$G(B)$ 写成该有界函数的光滑函数。对指数用 Duhamel 式，二重对易子是乘法，故积分给导数与一重对易子的对称积。截断改变的部分与 $g$ 的支撑有正距，一重对易子与 $g$ 的乘积为零，因径向速度给出的局域性。也可直接应用径向速度的有限传播，两个正距长度段之间的 $H$ 型配对为零。本文只用 $g$ 在零附近为常数或为 $r^2$ 的光滑函数。第二式由相位共轭后的二次式对所有实参数非负得到。若 $\|m\|_\infty\le1$，还有
$$
          \|\sqrt H\,m(B)v\|\le
            C_0\big(\|\sqrt H v\|+\|m'\|_\infty\|v\|\big)
$$
由 $m/2,\sqrt{1-m^2/4}$ 两窗分割后的质量型等式得到。各式按直积分使用，均无 $x$ 的额外常数。

固定 $Y\gg1$，暂允许任意实际切线 $X$。以 $s=\log(y/Y)$ 为时间，置
$$
      U(s)=F_X(Ye^s)/\sqrt{N_X(Y)},\qquad y=Ye^s,\qquad w=1+iy .
$$
由磁滑动界，存在统一 $0<\delta_+<1/4$，在 $s\ge0$ 有
$$
        \|U(s)\|\lesssim e^{\delta_+s},\qquad
              c\le\|U(s)\|\quad(0\le s\le1).                      \tag{4}
$$
另有下列两条控制：
$$
 \begin{split}
 \|e^{Q/2}U(s)\|+\|U'(s)\|&\le C_0(1+y)^3,\\
 \|B U(s)\|&\le C_0\sqrt{\log Y}\,\|U(s)\|
                         \quad(0\le s\le\tfrac13\log Y).
 \end{split}                                                       \tag{5}
$$
第一行的正指数项用[复线段稿 (4) 后](boostloss.md)逐 $x$ 的多项式上盖，改用 $x/2$ 与复参数 $1+2iy$，热参量不变且恰多出 $e^{Q/2}$。导数用同稿过轴解析性及 Cauchy。$N_X(Y)\gtrsim1$。第二行在 $Q\le C_1\log Y$ 和其补上分别用普通范数和第一行，$C_1$ 充分大。各固定 $Y,s$ 时 $\mathscr M_X(y)$ 有限，因未加相位的磁波由质量高斯上盖有有限能量，(2) 可施加该相位。具体地，在给定 $x$ 时 $H$ 的能量密度是 $2(1+y^2)q(x(1+y^2))$ 乘其普通密度，$q$ 是[复热波稿](anglepoisson.md)的有界质量指数。

用 (2) 对 $U$ 微分，得
$$
 \begin{aligned}
 U' &=iy Q U +\frac{iy}{4w^2}(H-y C+4y^2Q) U\\
    &= (i C/4+2Q)U+\mathcal R_y U,\qquad
 \mathcal R_y=a_y H+b_y C+c_y Q,\quad
                |a_y|+|b_y|+|c_y|\lesssim y^{-1}.                 \tag{6}
 \end{aligned}
$$
最后一行的 $b_y$ 仅为余项系数。等式用于 $\mathcal V\cap\operatorname{Dom}B$ 的型测试。可先对质量高斯作图微分，再按相位共轭的型等式移动 $\sqrt H$，不要求 $H U$ 为普通向量。普通导数来自 (5)。

## 3　用两个时刻搬运相位

反设有无穷大的 $Y$ 满足
$$
                \int_Y^{Y^{4/3}}\mathscr M_X(y)\,dy/y\le Y^{1/4}.   \tag{7}
$$
目前 $X$ 允许随 $Y$ 任意变化。置 $L=\frac13\log Y-2$，取任意固定实 $\chi\in C_c^\infty(0,1)$。以下常数可依赖该窗。由 (4)–(5) 和 (7)，$0\le t\le L$ 时
$$
 \begin{aligned}
   \sup_{0\le s\le2}\|U(t+s)\|&\lesssim e^{t/4},\\
   \left(\int_0^2 [\|U(t+s)\|_{\mathcal V}^2+\|BU(t+s)\|^2]ds
                  \right)^{1/2}&\lesssim e^{t/4}Y^{1/8}.
 \end{aligned}                                                     \tag{8}
$$
取 $R=\sqrt{C_2\log Y}$，$C_2$ 是充分大的固定数，令 $m_0$ 是在 $[0,R]$ 上为一、在 $2R$ 外为零的固定形状光滑缩放窗，$0\le m_0\le1$。定义
$$
 m_t(r)=e^{-(e^{2t}-1)r^2} m_0(e^tr),\qquad g_t=m_t^2,\qquad
         \partial_t g_t-r\partial_r g_t+4r^2g_t=0 .
$$
有 $\|m_t'\|_\infty+\|g_t'\|_\infty\lesssim e^t$，支撑半径为 $2R e^{-t}$。对 $0<h<1/2$ 写
$$
 I_t(h)=\int \chi(s)\chi(s+h)
     \Im\langle U(t+s),g_t(B)U(t+s+h)\rangle\,ds .
$$
先证明
$$
                  |I_L(h)-I_0(h)|\lesssim
              (\log Y)^C Y^{-17/24}.                              \tag{9}
$$
以 $t$ 微分，两槽的主项及窗导数按 (2)、(6) 正好合成 $\partial_tg_t-Bg_t'+4B^2g_t$，故全消。两个时刻无需相等。余项用 (2) 的型上盖与极化。对 $U$ 的无窗端，(8) 给费用 $A_t=e^{t/4}Y^{1/8}$。有窗端还要付一次窗导数，费用至多 $C(A_t+e^t e^{t/4})$。两端配对在 $s$ 上用 Cauchy，再乘 $1/(Ye^t)$，故
$$
 |I_t'(h)|\lesssim
          Y^{-3/4}e^{-t/2}+Y^{-7/8}e^{t/2}.
$$
积分至 $L$ 即得 (9)。

## 4　交换先作差商与长时间搬运的次序

令
$$
  J_t=\int\chi(s)^2 \Im\langle U(t+s),g_t(B) U'(t+s)\rangle\,ds .
$$
固定 $t,Y$ 时 $I_t(h)/h\to J_t$。要配合 (9) 需要随 $Y$ 选同一个 $h$，不能直接先取这个极限。以下证明在 $t=0,L$ 取 $h=Y^{-5/8}$ 就有
$$
                          I_t(h)/h-J_t=o(1).                       \tag{10}
$$
核心是径向速度只耗一阶能量。

把 $W(s)=\chi(s)m_t(B)U(t+s)$ 向外延零。$t$ 在本节固定。作关于 $s$ 的酉 Fourier 变换，相位取 $e^{-is\omega}$。则
$$
        I_t(h)=\int\sin(h\omega)\|\widehat W(\omega)\|^2d\omega,
       \qquad J_t=\int\omega\|\widehat W(\omega)\|^2d\omega .
$$
定性积分没有问题，由 (5) 即得。给出绝对一阶矩的定量高端界。

由 (6)，
$$
 W'= i C W/4+V+E,\qquad
 \begin{cases}
 V=(\chi' m_t+2\chi Qm_t+\tfrac i4\chi[m_t,C])U,\\
 E=\chi\,m_t\mathcal R_{Ye^{t+s}}U ,
 \end{cases}
$$
右侧的 $U$ 在 $t+s$ 取值。用 $(2)$ 的最后一式，$[m_t,C]$ 至多付 $C R$ 的普通范数常数。由 (8) 及乘窗界，
$$
 \begin{aligned}
   \|W\|_{L^2_s\mathcal V}
         &\lesssim e^{t/4}(Y^{1/8}+e^t),\\
   \|V\|_{L^2_s\mathcal H}
         &\lesssim (1+R)^2 e^{t/4},\\
   \|E\|_{L^2_s\mathcal V^*}
         &\lesssim (1+R)^2 Y^{-7/8}e^{t/4}.
 \end{aligned}                                                     \tag{11}
$$
这里 $\mathcal H$ 是普通直积分空间。最后一行是以 $\mathcal V$ 单位球测试，先乘 $m_t$，使其 $\sqrt H$ 图至多多付 $C e^t$，$B$ 代价至多 $2R$，然后用余项前的 $1/(Ye^t)$。$C W$ 在此式中可按局部型读，因 $W$ 支于 $B\le 2R e^{-t}$，将 $Q$ 在更大的带外平滑封顶不改配对。由此也可在 $\mathcal V^*$ 中作 Fourier 变换。

对 $N\ge1$ 设
$$
     A_N=\int_{|\omega|>N}|\omega|\|\widehat W\|^2d\omega .
$$
将方程按每个频率与 $\widehat W$ 配对取绝对值。$C$ 项在该支撑上的对角代价为
$C_0 R e^{-t}\|\widehat W\|\|\sqrt H \widehat W\|$。
高频普通范数至多 $\sqrt{A_N/N}$，因此
$$
 \begin{aligned}
 A_N
 &\lesssim (R e^{-t}\|W\|_{L^2_s\mathcal V}+
                \|V\|_{L^2_s\mathcal H})\sqrt{A_N/N}
             +\|E\|_{L^2_s\mathcal V^*}\|W\|_{L^2_s\mathcal V}\\
 &\lesssim (1+R)^2 Y^{1/8}\sqrt{A_N/N}
                               +(1+R)^2 Y^{-3/8}.
 \end{aligned}
$$
这里用 $e^t\le Y^{1/3}$，特别 $e^{t/4}\le Y^{1/12}$。故 $A_N\lesssim(1+R)^4(Y^{1/4}/N+Y^{-3/8})$。低于一的部分直接用 (8) 给一阶矩 $O(Y^{1/6})$。取 $N=Y^{1/3}$。在低段
$|\sin(h\omega)/h-\omega|\le C(hN)^2|\omega|$，乘总一阶矩后趋零。高段用 $2A_N=o(1)$。这证明 (10)，且不需对 $H U$ 取普通范数。

## 5　长度收缩使末端相位趋零

由 (6) 及 (3)，$J_L$ 主项只含 $\tfrac14 i[H,G_L(B)]$ 的期望，$G_L'(r)=2r g_L(r)$。因此
$$
        |J_L|\lesssim R e^{-L}\, e^{L/2}Y^{1/8}
                     +Y^{-3/4}e^{-L/2}+Y^{-7/8}e^{L/2}
                          \ \longrightarrow\ 0 .
$$
末两项是 (9) 中同一余项估计在单个时间的值。第一项至多为 $C R Y^{-1/24}$，这一步用到了真实磁幂的严格上界。由 (9)–(10)，$J_0=o(1)$，因为 $Y^{5/8-17/24}=Y^{-1/12}$。在 $J_0$ 中撤去 $g_0$，(5) 的第一行给误差至多 $C Y^6e^{-R^2/2}=o(1)$，取 $C_2$ 足够大。综上，若 (7) 成立，则必须
$$
  \boxed{\qquad
      \int\chi(s)^2\,\Im\langle U(s),U'(s)\rangle ds=o(1)
             \quad\text{对每个固定 }\chi\in C_c^\infty(0,1).
  \qquad}                                                          \tag{12}
$$
此结论对随 $Y$ 任意变动的实际输入成立。

## 6　有限截锥给出相反下界

按[复线段稿 (5)–(6)](boostloss.md)，沿虚轴的导数等于法向导数的 $i$ 倍，故
$$
 \Im\langle U(s),U'(s)\rangle
    =\|U(s)\|^2\,\frac{y}{2(1+y^2)}
       \left[2 L_X'(\log(1+y^2))-4P_y(X_{\log(1+y^2)})\right].
                                                                    \tag{13}
$$
若 Comparator C 失败，按 [02 逐条截锥判据][outer]，有某条切线在某一有限截锥上有正的磁网模期望。按单位变换把测试点放到正半单位虚时，得到切线 $Z$ 及固定截面 $s_*>0$。按[磁网的下半连续性 (5)](anglegap.md)，有 $Z$ 的邻域与 $c_*>0$，使邻域内的磁网同一模期望至少为 $c_*$。因此由增广网包含及截面单调性，当 $y$ 充分大、$Z'$ 在该邻域内时，[截锥读数 (1)–(2)](boostcone.md)给
$$
                    4P_y(Z')/y\ge 2c_* .
$$
在 (1) 的输入 $X$ 上，
$$
   X_{\log(1+y^2)}
             =\sigma_{\frac12\log[(1+Y^2)/(1+Y^2 e^{2s})]} Z .
$$
故有一个不随 $Y$ 变化的 $\ell\in(0,1)$ 使 $s\in[0,\ell]$ 全落在邻域内。由 $L'_X$ 一致有界及 (4)，(13) 在这段上一致严格负。取支于 $(0,\ell)$ 的固定非零实窗 $\chi$ 即与 (12) 矛盾，证得 (1)。

## 7　固定情形与剩下的差距

固定切线的 $D_a(T)$ 在所有热参数上为零，取比较参数 $\delta=\Delta_X-1/2$，见[单向稿 (2)](anglestop.md)。因而[复热波稿 (2)](anglepoisson.md)的补偿波为常向量。于是 $F_X(y)=(1+iy)^\delta F_X(0)$，$\mathscr M_X(y)=\mathscr M_X(0)=2\delta$。

(1) 要求每个充分大的移动段至少一次出现质量能量不小于 $3Y^{1/4}/\log Y$。仅由 (2) 与未补偿波的质量能量，目前可直接给的上盖还有 $y^2$ 量级。该定理说明若补偿波能保留任意统一的 $O(y^\epsilon)$ 上盖，$\epsilon<3/16$，已经足够解决 Comparator C。还未在真实切线上证明这个上盖。这里不要求除去补偿相位前的源波有小质量。

[outer]: ../../20261211-ising-c4-02-entropy/glide/outer.md
[internal]: ../../20261211-ising-c4-02-entropy/review/internal.md
[radial]: ../../20261211-ising-c4-02-entropy/critical/radial.md

