# 最高 Laurent 次数的任意幂求和

[混合收缩](mixed.md) 给出首槽 $e,R$ 任意串在六点双标度上的递推。这里将**所有串一次求和**。全纯投影中，任意圈 $L$、任意幂 $N$ 下，$n$ 颗同号束缚态只需取两个正整数组 $\mathbf m,\mathbf k$ 和一组零点留数。$M=\sum m_i$ 是横向 $Y^M$ 的次数，$N=\sum k_i$ 是 $[v^N A^N]_{\rm rat}$ 中的幂。两组指标各有一套整数平移。只有 $n\le\min(M,N,\lfloor\sqrt L\rfloor)$ 参与。这里 $A=w/u$，振幅端先交换小交比，$Y$ 取 [双标度 (7)](scaling.md) 中交换后的全纯横向变量，实线方向为 $A^{-1}$。

这里比较的是反序后各正幂的**最高 Laurent 次数**，仍保留其所有迭代长度。取全纯投影指把未读槽送入该投影，先于末端原函数的求和。对混合字母，全纯值尚不能替代实线值。

## 原函数中显式导数的消失

先用六点 $\mathcal W_6$ 的双标度谱。记 $a$ 为记录 $vA$ 次数的形式变量，$L=L_*$ 为能标对数，以下以 $g$ 阶数标记圈数。对给定首槽 $p$，用 $H(p)$ 表示收缩后再取全纯投影、将剩余词反序。边界操作 $s_*H=\partial_L H$。普通末端原函数读 $e$ 时不增加 $a$ 次数，读正次 $j$ 时给 $(-a)^j R$。除法用 $N+s_*$，$N$ 是该格左侧及本格已经形成的次数。于是每个 $R$ 前的 $e$ 块可用
$$
 \sum_{i\ge0}\frac{e^i}{(N+s_*)^{i+1}}
   =\sum_{i\ge0}\frac{(e-s_*)^i}{N^{i+1}}
\tag{1}
$$
来计算。$s_*$ 在投影后作用，和所有读字可交换。展开后每项都按固定字长截断。整个读串最右是 $R$，因为已经遇到全部正幂后的 $e$ 读数被边界吸收。

在 [极部递推 (6)](mixed.md) 中，
$$
 \log r=L-\ell/2,\qquad \gamma=L+\ell/2,\qquad\ell=\log Y .
$$
最终 $\partial_L$ 恰给 $\partial+\partial_\gamma+\sum_i s_i$。所有显式对数导数与共同源平移和 $c_i$ 取值交换，故可一开始就把 $e-s_*$ 写成下式的 $\mathfrak e$。对每条仍活跃的腿 $i$，有
$$
\begin{aligned}
 \mathfrak e_i G
 &=\frac{G-\mathcal T(c_i)\varepsilon_i G}{c_i}-s_iG,\\
 R_iG&=\frac{1-\mathcal T(c_i)}{c_i}\varepsilon_iG
           -\operatorname{fix}_i\,\varepsilon_iG .
\end{aligned}
\tag{2}
$$
$\operatorname{fix}$ 表示此项的该腿此后不再活跃。$\mathcal T(c)$ 在共同源 $(\bar A,B)$ 上平移 $(v(c),-v(-c))$。$\varepsilon_i$ 只令 $c_i=0$。没有被选中的腿不动。故两种操作都是 (2) 对活跃腿求和，**不同腿的操作彼此交换**，这用到了平移在同一对源上相加。

### 题面比率的一圈项

按 [一圈转换 (8)](scaling.md) 除以未变分的投影后，(1)–(2) 对 BDS-like 振幅的最高 Laurent 次数也原样成立。给出核验。在一圈上，$\widetilde A_6^{(1)}$ 的 $R$ 读数在边界是 $\log(1+Y)$，$e$ 读数为 $-2L$，两个 $e$ 给 $-2$，其余两字给零。由 $x_i\otimes(X_i-x_i)$ 和 [双标度投影](mixed.md) 直接得到。$\mathcal W_6^{(1)}$ 的 $R$ 读数是
$$
 -\sum_{m\ge1}(-Y)^m/m=\log(1+Y),
$$
由一条线的 (5) 或 (6) 立即得到。含 $e$ 或更长的读数全为零。两者之差在只读 $e$ 时是未变分值的 $\partial_L$，在含 $R$ 时均为零。故对其 shuffle 指数，所有有 $\mathfrak e,R$ 的非空串投影均为零。逐格 Leibniz 只保留指数的未变分值，恰由归一化除去。

## 逐腿闭式

取一条线，暂省下标。定义 $U_N(G)$ 为 (1) 对这一条活跃腿作用后的 $a^N$ 系数，最终必须被固定。已固定的常数项只在 $N=0$ 保留。由首步递推，
$$
 (N+s)U_N(G)=
 U_N\!\left(\frac{G-\mathcal T(c)G(0)}c\right)
 +\sum_{b=1}^{N-1}(-1)^{N-b}
 U_b\!\left(\frac{1-\mathcal T(c)}cG(0)\right)-(-1)^N G(0).
$$
对 $G=c^k G_0$，$k>0$ 且 $G_0$ 不含 $c$，右边只剩 $U_N(c^{k-1}G_0)$。故令 $x_N=1/(N+s)$，则 $U_N(G)=u_N G(x_N)$，其中 $u_N$ 只含共同源平移。写 $\mathcal T_j=\mathcal T(x_j)$。代回常数项得到
$$
 (1+s)u_1\mathcal T_1=1,\qquad
 (N+s)u_N\mathcal T_N=-(N-1+s)u_{N-1}\quad(N\ge2).
$$
第二式将相邻两式相加即可。于是
$$
 \boxed{\displaystyle U_N(G)=
 \frac{(-1)^{N+1}}{N+s}
 \prod_{j=1}^N\mathcal T_j^{-1}\ G(1/(N+s)).}
\tag{3}
$$
这里第一个等号中的 $s$ 始终是本腿 Mellin 参数。所有 $1/(N+s)$ 在 $s=0$ 取 Taylor 展开，$N>0$。

多腿解是这些生成级数在 $a$ 上的普通乘积，平移复合。确实，对状态 $G$，完整求和的结果 $U(G)$ 满足
$$
 a\partial_a U(G)=U\left(\sum_{\text{活跃 }i}
    \big(\mathfrak e_i-\tfrac{a}{1+a}R_i\big)G\right).
$$
逐系数唯一性由 (1) 给出，或在耦合、字长、$s_i$ 正次幂的有限截断下作三角递推。单腿乘积按 Leibniz 律满足同一方程，且所有腿固定时给原有常数。此证明允许初值含 $\Delta(c)$，不要求初值按腿分解。


### 双整数和

置 $d_0=n(n-1)/2,\ t_i=m_i-s_i,\ u_i=k_i+s_i$。沿用 [混合收缩 (4)](mixed.md) 的 $K_{\mathbf m},F$，源 $f=(\Theta_j,B)$ 采用 [单胶子 (1)](sister.md) 的记号，其去常数的极部向量为 $V=(V_j,r_0)$。每个分量均逐 $g$ 次数使用。用 $F'$ 表示把原来两组总源分别换成
$$
 \begin{aligned}
 A'&=-\sum_i\sum_{l=0}^{k_i-1} V(l+s_i),\\
 B'&=-\sum_i\sum_{l=1}^{m_i} V(l-s_i)
        +\sum_i\sum_{l=1}^{k_i} V(-l-s_i).
 \end{aligned}
$$
**不改变**原来的裸 $s_i,t_i$、初等根、$\log r$ 或 $\gamma$。则所求生成式的 $n>0$ 部分为
$$
\boxed{\displaystyle
 \frac{(-1)^{d_0+n}q^{n^2}}{n!}
 \sum_{\mathbf k,\mathbf m\ge1}
 \prod_i(-a)^{k_i}(-Y)^{m_i}
 \operatorname{Res}_{\mathbf s=0}
 \left[
 r^{\sum s_i}
 \frac{\Delta(1/u)}{\prod_i u_i}\,
 K_{\mathbf m}(\mathbf s)\,F'
 \prod_i ds_i \right] .
}
\tag{4}
$$
输出按 [有序和 (8)](sister.md) 反序。求 $[a^N]$ 时对 $k_i$ 作有限和，$Y$ 端照 [混合收缩](mixed.md) 的权证明求和即可。$F'$ 各阶在 $s=0$ 只有有限极点，故无固定字长下的传输歧义。

代入 (3) 时，初值中的 $v(1/u_i)=V(u_i)$ 恰与反向平移中的最后一项抵消，$\bar A=-\sum V(s_i)$ 给 $l=0$。而 $B$ 在 $t_i=m_i-s_i$ 处用零点平移，去常数后只剩上式中的第一个负和。这就得到 (4)。特别地，对 $k_i=1$ 全部成立的部分，
$$
 \frac{\Delta(1/u)}{\prod_i u_i}
   =\frac{(-1)^{d_0}\Delta(s)}{\prod_i(1+s_i)^n}.
$$
此时两种交替因子均已显现。

## 换根后的两个特例

第一个取任意 $n$ 和 $N=n$，第二个取 $n=1$ 和任意 $N$。下节的比较只用 $N\le2$。沿用 [同号生成式 (1)](gas.md) 的记号。用 $\mathfrak Y_n$ 表示对反序全纯词作以下运算，
$$
 q^{n^2}\operatorname{sh}\left[
 \Delta(\mathsf L)\Delta(\mathsf R)\,
 e^{g\ell\Sigma/2}\mathcal F_n
 \left.\mathcal H P^{\otimes n}\right|_{\Theta(x)=2gL_*z(x)}
 \right].
$$
允许每一槽附加末端标记 $b_i$，其一次作用是**只删去末尾 $X_0$**，若末字不是 $X_0$ 则为零。先在每个带有左右连接的全纯词上完成所有标记，再让外部普通 $\ell$ 参与 shuffle。标记内部的时间须在共同热微分以前插入。即使表达式同时含 $\mathsf R_i$ 和 $b_i$，也是先加上**所有** $\mathsf R_i$，再统一删字。普通系数运算在这一次序规定下进行。记
$$
 E_j^-(b)=\exp[-\Theta(-(j-b)^{-1})],
 \qquad L_i=g z(\mathsf L_i),\quad R_i=g z(\mathsf R_i).
$$
此处的下标 $i$ 表示第几对。

**任意 $n$ 的最早幂。** 式 (4) 的 $[a^n]$ 为
$$
 \boxed{\displaystyle
 \frac{(-1)^{d_0}}{n!}\,
 \mathfrak Y_n\left[
    \frac{\prod_i E_1^-(b_i)}
         {\prod_{i<j}(1-(b_i-b_j)^2)}
 \right].}
\tag{5}
$$

**一颗的任意幂。** 对 $n=1$，省去 $b$ 的槽号。定义
$$
 w_j=\xi(j-b),\qquad
 \xi(t)=\frac{t+\sqrt{t^2+4q}}2\sim t .
$$
式 (4) 的 $[a^N]$ 为
$$
 \boxed{\displaystyle
 \frac{(-1)^{N+1}}{N!}
 \mathfrak Y_1\left[
 \left(\prod_{j=1}^N E_j^-(b)\right)
 \frac{\displaystyle\prod_{j=1}^{N-1}
        (w_j-L_1)(w_j-R_1)e^{q\ell/w_j}/j}
      {\displaystyle\prod_{i,j=1}^{N-1}(1+q/(w_i w_j))}
 \right] .}
\tag{6}
$$
$j-b$ 在 $b=0$ 可逆，所有级数在固定长度的标记下有限。两式在 $n=N=1$ 一致。


## 两种特例的证明

用 $p_i=\xi(s_i),\ v_i=\xi(t_i)$ 及 [同号稿 (6)–(7)](gas.md) 的 $J_{p,v},U_j,V_j,a_j,\epsilon_j,Q_j$。这里 $V_j$ 无自变量表示对 $\mathbf t$ 求和，$V_j(x)$ 仍是单个参数的源。新引入两列
$$
 \begin{aligned}
 \mathbf w&=(\xi(l+s_i):1\le l< k_i),&
 \mathbf y&=(\xi(k_i+s_i):1\le i\le n),\\
 c_j&=\sum_{i,l<k_i}V_j(l+s_i),&
 D_j&=c_j+\sum_i V_j(k_i+s_i).
 \end{aligned}
$$
$c_j$ 的内层从 $l=1$ 开始，与余切无关。设 $Z_j=a_j+(V_j-\epsilon_j U_j)/2$。当不加新移位，$A'=-U,B'=-a-V$，原被积式是 [同号稿 (6)](gas.md)。现在 (4) 的两套源变为
$$
 A'_j=-U_j-c_j,\qquad B'_j=-a_j-V_j+\epsilon_j D_j .
$$
直接代 [两平方 (1)](sister.md)，每个 $j$ 的指数为
$$
 -Q_j\left[
 (Z_j-\epsilon_jD_j)^2+
 \left((U_j-\epsilon_jV_j)/2+c_j\right)^2\right] .
\tag{7}
$$
核查可将原来两个平方底数取为 $A'_j-\epsilon_jB'_j$ 与 $A'_j+U_j+\epsilon_j(B'_j+V_j)$，取和差即得。相对于无新移位的传播，额外的指数为 $2gL_* D_1+g\ell c_1$。每一腿的初等指数多乘 $(u_i/y_i)^n$，因为 $r_0$ 是偶函数，两列移位的内部点抵消。第二个平方的额外因子为
$$
 \frac{J_{w,-v}}{J_{w,p}J_{w,w}} .
\tag{8}
$$
例如交叉 $Q_j\epsilon_j c_j V_j=-j c_j V_j$ 给分子的 $J_{w,-v}$。

### 反根

如 [同号稿 (7)](gas.md)，先把该稿 $\mathcal K_n$ 拿掉，考虑其 $\Omega_n(\rho)$，同时在 $A_j(\rho)$ 内减 $\epsilon_jD_j$，在 $B_\rho$ 内加 $2gD_1$。将新旧两种平方之差分别在原被积式和 $\rho_i=-q/p_i$ 的换根式中比较。记 $\widetilde U_j=\sum_i(-p_i/g)^j/j$。由于 $Z_j-A_j(-q/p)=-\epsilon_j(U_j+\widetilde U_j)/2$，所需的相对因子为
$$
 \exp\left[-\sum_j Q_j D_j(U_j+\widetilde U_j)\right]
 =\prod_{i,h}\prod_{l=1}^{k_i}
  \frac{\xi(l+s_i)}{l+s_i-s_h}.
\tag{9}
$$
等式逐项用 $(1+q/(wp_h))(1-p_h/w)=(l+s_i-s_h)/w$。在 $\rho=-q/p$ 时把 (8) 写成
$$
 \frac{J_{w,-v}}{J_{w,w}}\prod_{w\in\mathbf w,h}(1-\rho_h/w)^{-1}.
\tag{10}
$$
故移到 $\Omega_n$ 的全部新增因子为 (9)、(10)、$\prod_i (u_i/y_i)^n$、$e^{g\ell c_1}$，另乘 (4) 与原先 $\Delta(s)$ 的比。其余根变换与原稿完全相同。

只在两个特例中使用此步骤。$n=1$ 时没有换根的二体分母。全部新分母在 $s,\rho,q/\rho$ 视为独立小量时有非零常数项，除去 $g$ 的形式负次由每个 $D_j$ 至少带 $g^j$ 抵消。$N=n$ 时 $\mathbf w$ 为空，余下因子对 $\mathbf s$ 对称，$\mathbf m$ 的每一组置换仍可如原稿提出 $\Delta(s)$ 来约去两体分母。故均可同时取回大根 $\rho_i=p_i$，不需要对不同 $k_i$ 的一般多体式任意改变级数展开方向。

若 $N=n$，(4) 的 $\Delta(1/u)/\prod u_i$ 除以 $\Delta(s)$ 后，与 (9) 及初等因子相乘，正好剩
$$
 (-1)^{d_0}\prod_{i,h}(1+s_i-s_h)^{-1}.
$$
若 $n=1$，先计入 (4) 的 $1/(N+s)$，与初等因子和 (9) 合并成 $\prod_{w\in\mathbf w}w/N!$。再由 $w-w^{-1}q=l+s$，
$$
 (1-\rho/w)^{-1}=(w+q/\rho)/l .
$$
故 (10) 连同此乘积给
$$
 \frac{1}{N!J_{w,w}}\prod_{l=1}^{N-1}
   \frac{(\xi(l+s)+q/\rho)(\xi(l+s)-q/v)}{l}.
$$

### 换为全纯词

[有序和 (8)](sister.md) 中，乘 $1/s_i$ 在所属的反序词右端接 $-X_0$，乘 $1/t_i$ 在左端接 $X_0$。反过来，乘额外的正幂 $s_i^j$ 恰等于在已经接好两端的词上删去末 $j$ 个 $X_0$，乘 $(-1)^j$。确实该式最后一个 $Z$ 后的 $X_0$ 数目就是额外的裸 $1/s_i$ 次数，删穿时原点留数也为零。这里 $\Delta(t)/\prod_i t_i^n$ 保证始终有最外面一个正指标，词中至少有一个 $Z$。这就证明了 $s_i\mapsto-b_i$ 的**末端**约定。

在 $A_j(\rho)$ 中减 $\epsilon_j D_j$，按该稿 (9) 的时间生成式，正好对第 $i$ 个槽乘 $\prod_{l=1}^{k_i} E_l^-(b_i)$。具体地，$\partial_{\theta_{h-1}}$ 读它的对数时多出 $-\sum_{l=1}^{k_i}(-1)^h/(l+s_i)^h$，与 $\Delta_j$ 合成即为 $-j\epsilon_jD_j$。该标记不含 $X_0$ 字母，只规定切去原有的末字。最后 $q/v\mapsto L_1,\ -q/\rho\mapsto R_1$，其余共同因子照 [同号稿 (8)](gas.md) 变为 $\mathfrak Y_n$。核对 (4) 中 $(-1)^{n+N}$ 的号即得 (5)–(6)。
