# 长横窗在每个普通能带上的交换关系

Lacia，ising-max-02。题定单条实际切线，所有误差对整个切线族一致。采用[两带实时间二点 (1)](stripgram.md)及 t16w [探测器 (3)–(4)][negative]（d1bd4aa55cda）及各自候选输入。$H=(a+b)/\sqrt2$，$k$ 为横向动量，横移相位取 $e^{-ikx}$。本文的交换关系是普通能带上一族算子的范数近似，不把原磁场认作自由场。

## 长窗与真空项

$A_i=\phi(F_i)$ 为时空 Schwartz 磁窗，Fourier 转移支在固定紧集，均满足 $\Delta a\ge d>0$。用 $A_i(x)$ 表横移，$f_i$ 为一维 Schwartz 函数，$s_i$ 实，$L\to\infty$，
$$
       B_i=L^{-1/2}\int e^{is_i x} f_i(x/L) A_i(x)\,dx,
                  \qquad P_E=\mathbf1_{H\le E}.
$$
允许固定有限组，$s_i$ 在紧集内可变。则对每个固定 $E$，
$$
 \boxed{\begin{aligned}
    \|B_iP_E\|+\|B_i^*P_E\|&\le C_E,\\
    \|([B_i^*,B_j]-\langle B_i\Omega,B_j\Omega\rangle)P_E\|
                    +\|[B_i,B_j]P_E\|&=o(1) .
 \end{aligned}}                                                     \tag{1}
$$
真空内积属于同一 $X$ 和同一 $L$。$F_i,f_i$ 在共同有界的 Schwartz 族中也成立，转移紧集和下端固定。

取正类时能量 $a+\tau b$，$\tau>0$ 固定充分小，使所有 $A_i^*$ 都至少降 $d/2$。故由探测器平方积分及 Cauchy，
$\|B_i^*P_E\|\le C_E\|f_i\|_2$。任意两枚 $A_i,A_j$ 或其伴随在固定能带的交换子按横间距有任意次快降，
$$
       \|P_{E'}[A_i(x)^*,A_j(y)]P_E\|
                          \le C_{m,E,E'}(1+|x-y|)^{-m}.
$$
这是把两枚时空窗在间距的固定小分数处截成严格类空，其余按两槽磁场的能量图控制。因转移紧，未截断时 $E'$ 可固定到足以包含全部输出。以 $L^{-1}|f_i(x/L) f_j(y/L)|$ 积分，得交换子上盖 $C_E\|f_i\|_2\|f_j\|_2$。将 $B_i^*B_i$ 改序即得 (1) 首行及其对横窗的二次范数连续性。

## 拼接窄带

先设各 $\widehat f_i$ 支在 $[-D,D]$。将输入、输出 $k$ 轴各以宽度 $1/L$ 分格，能带仍限 $E,E'$。对任一对格子，上述点对交换子减其真空值后的块按[两带 (1)](stripgram.md)趋零，**对两个格号一致**。这里先固定 $x-y$，中心可共同平移。用快降交换子界支配差值，且
$$
   L^{-1}\int |f_i((y+t)/L) f_j(y/L)|\,dy\le\|f_i\|_2\|f_j\|_2 .
$$
所以积分后每个格块的误差都是 $o(1)$。$[B_i^*,B_j]$ 的横动量转移距 $s_j-s_i$ 至多 $2D/L$，$[B_i,B_j]$ 则用 $s_j+s_i$。真空常数乘恒等算子只多一条对角。每行和每列均只有 $O_D(1)$ 个非零块，与带内格子总数无关。块矩阵的范数因此趋零。最后以二次范数逼近一般横窗，由第一行及共同转移紧集撤去近似。$B_i^*\Omega=0$ 给 (1) 的真空项。

特别在 $\Delta a$ 的下端以下任取输入带 $P=P_E\mathbf1_{a\le d/2}$，有
$$
        \big\|P B_i^* B_j P
                       -\langle B_i\Omega,B_j\Omega\rangle P\big\|=o(1).
                                                                    \tag{2}
$$
更一般地对任意固定字长的 $B_i,B_i^*$ 乘积，压到该带的结果等于按真空二点收缩的和乘 $P$，加 $o(1)$。从右向左移所有湮灭算子，只有原次序中左为 $B_i^*$、右为 $B_j$ 的配对给非零因子。有限步只碰固定稍大能带，且 $B_i^*P=0$，故所有误差可直接用 (1) 相加。不需从近似交换关系猜测输出态。

## 换回固定物理输入

取 $q\to\infty$，$\sigma,\rho\in\mathbb R$，并令
$$
      T_{q,\sigma}
          =m(\operatorname{ad}_a/q^2,\operatorname{ad}_b)
                            \phi(e^{i q\sigma y}f),
          \qquad m\in C_c^\infty((0,\infty)\times\mathbb R).
$$
对多份测试各取自己的 $m,f$，写 $h_X(q)=\sqrt{K_X(1/q)/q}$。则对固定普通能带
$$
 \boxed{\quad
   \left\|P_E T_{q,\sigma}^*T_{q,\rho}P_E
        -\langle T_{q,\sigma}\Omega,T_{q,\rho}\Omega\rangle P_E\right\|
                             =o(h_X(q)^2).
   \quad}                                                          \tag{3}
$$
允许以 $E$ 换为 $a\le q^{2-\epsilon},\, b\le E_0$，$E_0,\epsilon>0$ 固定。确实按 $(a',b',k')=(a/q^2,b,k/q)$ 搬到 $X_q$，两槽的初始 $a'$ 趋零，$b'$ 有固定上端，$k'$ 由谱条件有界。$T$ 的转移使其输出也在共同能带，故可给转移 $k'$ 乘一枚固定光滑紧窗，在全部所需区域为一。原磁场换元倍率 $\sqrt{K_X(1/q)}$，横积分有 $q^{-1}$，除以 $h_X(q)$ 后恰得 $L=q$ 的上述 $B$。该转移截断在原两槽和真空腿上均不改值。用 (2) 得 (3)，固定字长亦然。

同一 $\sigma\ne0$、同一 $m,f$ 的归一化真空项按 $db\,dY/(4\pi b)$ 与 $\widehat f(k)=\int e^{-iky}f(y)dy$ 的组合规范（若用酉 Fourier，外系数相应调整）可无歧义地按下式与外测度核对。设 $\|\gamma(b)i(Y)v\|^2=C_Y\|\gamma\|_{L^2(db/b)}^2\|i\|_2^2\|v\|^2$，则
$$
    \frac{\|T_{q,\sigma}\Omega\|^2}{h_X(q)^2}
       = C_Y\|f\|_2^2\int_0^\infty\!\frac{db}b
             \int\left|m\left(\frac{n^2+\sigma^2}{2b},b\right)\right|^2
                           d\rho_{X_q}(n)+o(1).                      \tag{4}
$$
在 $db\,dY/(4\pi b)$ 规范 $C_Y=1/(4\pi)$。在 $k$ 侧直接使用 $dk$ 时对应 $1/(8\pi^2)$。证明只需在新单位用 $k'=\sigma+t/q$。$b$ 的上端固定，$t$ 有 $\widehat f$ 的快降；$|t|\le|\sigma|q/2$ 时 $b$ 有固定下端，余部用 $h_{X_q}(C\sqrt b)^2$ 的可积上盖。固定不同的 $\sigma,\rho$ 给真空交叉项趋零于同一规范，由两份横窗频率分离。

(3) 是绝对误差式，没有把可能为零的谱密度作除数。也不能从 (3) 把两枚任意高能态之间的磁场强行换成真空二点。

[negative]: ../../20261211-conformal-locality/marginal/negative.md
