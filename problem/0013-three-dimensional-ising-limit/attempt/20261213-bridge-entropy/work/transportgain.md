# 运动长度窗与超过平方根的质量能量

## 1　改进

采用[输运稿 (1)–(6)、(13)](currenttransport.md)的记号、型域和候选输入。保留该稿的 $\delta=\delta_+<1/4$，即二点维数上界减去 $1/2$。下面的指数只用它与 $1/4$ 之间的严格距离。取
$$
    \lambda=\frac12+\epsilon,\qquad
               0<\epsilon<\frac{1/4-\delta}{4}.
$$
若 Comparator C 失败，则有**同一条**切线 $Z$，使对每个充分大的 $Y$，取 $X=\sigma_{\frac12\log(1+Y^2)}Z$ 后，总有一个整数 $j$，满足
$$
 \boxed{\quad
  0\le j\le \lceil\tfrac12\log Y\rceil+2,\qquad
      \int_{Ye^j}^{Ye^{j+1}}\mathscr M_X(y)\frac{dy}{y}
                          >(Ye^j)^\lambda .
 \quad}                                                               \tag{1}
$$
$Z$ 可取任意在半单位虚时、某个有限截面上有严格正磁网模期望的切线。区间左端允许随 $Y$ 在约 $Y$ 到 $Y^{3/2}$ 间选。这使其对应的[截锥增量](conerate.md)的临界衰减指数可以严格小于 $1/2$。

有三个要点。热波的全范数在长时间中增长，但跟着收缩的长度窗只看见一致有界的质量。交叉相位中最高阶的共同虚系数只留下一个一阶交换子。最后按频率逐档估计差商，避免在所有低频上支付最大的相对误差。

## 2　先运普通概率

若 (1) 不成立，沿一个 $Y\to\infty$ 的序列每个所列 $j$ 的积分都不超过右端。令
$$
   L=\tfrac12\log Y,\qquad
   D=e^t,\quad B_0=e^{\delta t},\quad
   A=Y^{\lambda/2}e^{(\delta+\lambda/2)t},\qquad 0\le t\le L .
$$
$D$ 这里只是数。沿用输运稿的 $B=\sqrt Q,C=i[H,Q],U(t+s)$，时间窗 $0<s<2$。由反设及该稿 (4)、(5)，
$$
 \|U\|_{L^2_s}\lesssim B_0,\qquad
 \|\sqrt H U\|_{L^2_s}\lesssim A,\qquad
 \|B U\|_{L^2_s}\lesssim R B_0,\qquad R=\sqrt{C_2\log Y}.
                                                                    \tag{2}
$$
该稿 (5) 用正指数尾推出第二行的证明在 $y\le e^2Y^{3/2}$ 仍逐字成立，增大 $C_2$ 即可。下文 $\lesssim_*$ 允许损失固定次 $(1+R)$。注意
$$
 \max A=Y^{3\lambda/4+\delta/2}\le Y^{1-\lambda-\kappa},
 \quad D\le Y^{1/2},\qquad A/D\le Y^{\lambda/2},                      \tag{3}
$$
某个 $\kappa>0$ 存在，因为 $7\lambda/4+\delta/2<1$。

用输运稿第 3 节的 $m_t,g_t=m_t^2$，也允许将初始窗 $m_0$ 的平顶半径扩大成 $2R$ 或 $4R$，仍按同一公式输运。这些窗满足 $\|m_t'\|_\infty\lesssim_* D$。有关键界
$$
                \|m_t U(t+\cdot)\|_{L^2_s}\lesssim 1 .              \tag{4}
$$
证明对非负固定时间窗 $\chi_0(s)$ 积分 $\langle U,g_t U\rangle$ 后求 $t$ 导数，主项由输运稿 (6) 与窗方程抵消。可令 $\chi_0$ 在 $[0,2]$ 为一，左端稍作扩充时亦可直接改用 $[0,2]$ 的示性函数，因没有对 $s$ 分部积分。这里取示性函数。按该稿 (2)–(3) 的乘窗图界，余项绝对值至多
$$
                  C(1+R)^c\, A(A+D B_0)/(YD).
$$
确实 $H$ 按两端 $\sqrt H$ 范数计，$C$ 用极化后的 $\sqrt H$ 与 $B$ 范数，$Q$ 按两端 $B$ 范数计。第一项 $A^2/(YD)\le Y^{\lambda-1}$，因为 $2\delta+\lambda<1$。第二项 $AB_0/Y\le Y^{-\lambda-\kappa+\delta/2}$。积分至 $L$ 得 $o(1)$，初值有界。这证明 (4)。

由 $|m_t'|\lesssim_* D\widetilde m_t$，其中波浪号表示扩大平顶，故 $\|m_t'U\|_{L^2_s}\lesssim_* D$，$g_t'$ 同样。下面对 $m=m_t,g_t$ 均用
$$
            \|\sqrt H\,m(B)U\|_{L^2_s}\lesssim_* A+D .               \tag{5}
$$
实窗 $m/2$ 与 $(1-m^2/4)^{1/2}$ 的二重交换子分割式中，两项导数平方和受 $C|m'|^2$ 控制，留其中一项即得。这里保留局部导数，没有把它换成全局上确界。

## 3　交叉时刻的共同虚系数

取输运稿第 3 节的 $I_t(h)$，$0<h<1/2$。两槽时刻 $t+s,t+s+h$。$s$ 积分始终由固定时间窗限制，故 (2)、(4)、(5) 同时适用。记 $y=Y e^{t+s}$。在输运稿 (6) 中，
$$
      a_y=-\frac{i}{4y}+O(y^{-2}),\qquad
         a_{ye^h}-a_y=O(h/y).
$$
主项已由输运窗消去。余项中 $H$ 的两次配对先取共同纯虚系数，所得是 $[H,g_t]$ 的交叉型乘模为 $1/(4y)$ 的系数。该交换子按 $s$ 积分的绝对代价至多 $C(1+R)^c AD$。事实上对角有
$$
       |\langle v,i[H,g_t]v\rangle|
                 \le 2\|\sqrt H v\|\|g_t'(B)v\|
$$
由径向速度与相位二次式得到，极化到两时刻再用 Cauchy 即可。其余系数用 (2)、(5)。$C$ 的交叉型按两端和的对角界极化，给 $C(1+R)^c(A+D) B_0$。$Q$ 的代价更小。因此
$$
 |\partial_t I_t(h)|
       \lesssim_*\frac A Y+
       \left(\frac h{YD}+\frac1{Y^2D^2}\right) A(A+D)
                       +\frac{(A+D)B_0}{YD}.                      \tag{6}
$$
由 (3)，首项为 $O(Y^{-\lambda-\kappa})$，末项至多 $O(Y^{-1+\lambda/2})$，用 $\lambda/2+2\delta<1$。$h$ 前的系数为 $O(Y^{\lambda-1}+Y^{-\lambda-\kappa})$。可取固定充分小 $\eta>0$，令
$$
                h=Y^{-\lambda-\eta}.
$$
对 (6) 积分，得 $(I_L(h)-I_0(h))/h=o(1)$。

## 4　两端的导数

$J_t,W,V,E,A_N$ 均取[输运稿第 4 节](currenttransport.md)的定义，$t=0,L$。这次由 (2)、(5) 得
$$
 \begin{gathered}
   \|W\|_{L^2_s\mathcal V}\lesssim_* A+D,\qquad
   \|V\|_{L^2_s\mathcal H}\lesssim_* B_0,\qquad
   \|E\|_{L^2_s\mathcal V^*}\lesssim_* A/Y .
 \end{gathered}
$$
末项用图单位球测试，乘 $m_t$ 付 $O((1+R)^cD)$，补偿 $1/(YD)$ 中的 $D$。由 (3)，$A(A+D)/Y$ 为负幂。用同一 Fourier 型配对，在 $B\lesssim R/D$ 的支撑上得
$$
 A_N\lesssim_* \big((A+D)/D+B_0\big)\sqrt{A_N/N}
                           +A(A+D)/Y,\qquad
 A_N\lesssim_* Y^\lambda/N+Y^{-\kappa'}
                                                                    \tag{7}
$$
某个 $\kappa'>0$，第二步用 $B_0\le Y^{\delta/2}$。将 $\sin(h\omega)/h$ 换成 $\omega$，对 $|\omega|\le1$ 的误差为 $O(h^2)$，由 (4)。对 $1\le|\omega|\le1/h$ 分二幂档，左端 $N$ 上的误差至多 $C h^2N^2 A_{N/2}$，首档直接用 $A_1$。因此低段误差总和至多常数及对数因子乘 $hY^\lambda+Y^{-\kappa'}$，高段用 $2A_{1/h}$，均趋零。故 $I_t(h)/h-J_t=o(1)$。

末端 $J_L$ 由输运稿 (3) 中 $G_L'=2r g_L$ 的对角界，主项
$$
        \lesssim_* A/D=o(1)
$$
因为 (4) 和 $D=Y^{1/2}$，$A\le Y^{1-\lambda-\kappa}$。余项至多常数及对数因子乘 $A(A+D)/(YD)=o(1)$。因此 $J_0=o(1)$。如输运稿第 5 节在初端撤去 $g_0$，与该稿第 6 节由严格正有限截锥取得的固定符号矛盾，得 (1)。

改进的来源是传播过程中同一长度窗的概率没有增长，以及两时刻的质量项只在系数差上支付完整二阶能量。$\delta<1/4$ 的严格性给出了跨过平方根的余量。尚未控制原格是否容许 (1)。
