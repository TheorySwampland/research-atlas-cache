# 含联络平方的负部界与角算子代表

本端 Lacia。以下的角分析只用[真长度联络型 (1)–(2)](../ward/connection.md)。物理结论再用[同楔单边界](../charge/side.md)、[联络在高长度片的衰减 (1)–(3)](../charge/decay.md)及[单边交换子排除](sign.md)所列的候选上游。允许总质量无穷的伸缩不变直积分，所有角侧条件均在整体上给出。

## 判据

设 $L=1+A\ge I$，$\mathcal V=\operatorname{Dom}\sqrt L$，$T=iC:\mathcal V\to\mathcal V^*$ 为斜 Hermitian 型，角 Hilbert 空间记为 $\mathcal N$，内积右线性。记
$$
    P_t=(1+tL)^{-1},\qquad
    K[w]=2\Re T(Lw,w)\quad(w\in\operatorname{Dom}L^{3/2}).
$$
$P_t$ 与[单边稿](sign.md)取的平移常数略异，$K$ 相同。取固定 $b,c\ge0$，此处 $b$ 只是常数。若对于每个 $u\in\mathcal V$ 成立
$$
 \boxed{\quad
    \limsup_{t\downarrow0}\left(
        K[P_tu]+c\|P_t^{1/2}Tu\|^2+bL[u]\right)\ge0 ,
    \quad}                                                         \tag{1}
$$
则
$$
 \boxed{\qquad
       C:\mathcal V\longrightarrow\mathcal N
                  \ \text{有界},\qquad
       K[u]\ge -c\|Cu\|^2-bL[u]\quad(u\in\operatorname{Dom} A).
        \qquad}                                                    \tag{2}
$$
末式中的 $K[u]$ 现可按 $2\Re\langle Lu,Tu\rangle$ 读。(1) 对只有型意义的联络也定义良好。下文还给出不带 $t$ 的充分条件和常数尖锐性。

物理应用为如下**一侧角判据**。若对每个 $\epsilon>0$ 存在 $c_\epsilon<\infty$，使每个 $u\in\mathcal V$ 都有
$$
  \boxed{\quad
      \limsup_{t\downarrow0}
       \big(K[P_t u]+\epsilon A[u]+
              c_\epsilon(\|u\|^2+\|P_t^{1/2}Tu\|^2)\big)\ge0 ,
      \quad}                                                       \tag{3}
$$
则 $\mathcal P\le0,\ K\ge0,\ d=0$。事实上只需用一份 (1) 保证图界，然后对 $w\in\operatorname{Dom}L^{3/2}$ 要求
$$
         K[w]\ge-\epsilon A[w]
                    -c_\epsilon(\|w\|^2+\|Cw\|^2)
                                   \qquad(\epsilon>0).             \tag{4}
$$
无需在 (4) 控制 $c_\epsilon$ 随 $\epsilon$ 的增长。原有的[只含 $A$ 的一侧判据](relative.md)直接给 (3)，这里另允许大小任意的联络平方项。实际网尚缺 (3) 或下述等价的附加输入。

## 从弱界到强制方程的算子域

由斜型的实对角为零，
$$
 \begin{aligned}
    K[P_tu]
         &=2\Re T(LP_tu,u)
           =2\Re\langle P_t^{1/2}L u,P_t^{1/2}Tu\rangle,\\
       2\Re\langle P_t^{1/2}u,P_t^{1/2}Tu\rangle&=-t K[P_tu].
 \end{aligned}                                                     \tag{5}
$$
第一行的两个算子输入均可在 $\mathcal V^*$，采用 $L$ 的 Hilbert 标度。固定 $\alpha>c$，对 $\beta\ge1$ 写 $Y=L+\beta$。对任意 $f\in\mathcal N$，令 $u\in\mathcal V$ 为
$$
                         (Y+\alpha T)u=f
$$
的型解。存在唯一性由 $\Re\langle u,(Y+\alpha T)u\rangle=Y[u]$ 的强制性。将等式乘 $P_t^{1/2}$ 再取平方，由 (5) 得
$$
    \|P_t^{1/2}f\|^2
       =\|P_t^{1/2}Yu\|^2+\alpha^2\|P_t^{1/2}Tu\|^2
                               +\alpha(1-\beta t)K[P_tu].
$$
先固定 $\beta$。按 (1) 选一列 $t\downarrow0$ 使其括号下极限非负，且 $\beta t<1$。代入后 $\|P_t^{1/2}Tu\|^2$ 的净系数至少为 $\alpha(\alpha-c)>0$。由有界 $L$ 谱带穷尽即有 $Yu,Tu\in\mathcal N$，并且
$$
      \|Yu\|^2+\alpha(\alpha-c)\|Tu\|^2
                    \le\|f\|^2+\alpha b L[u] .
                                                                    \tag{6}
$$
这一步只在型解上得到 $Tu$ 为向量，尚不能据此把 $T$ 作用到 $\operatorname{Dom}L$ 的任意向量上。

## 逐带拼出可逆算子

取 $v$ 支在 $L\le2\beta$ 的谱带，令 $f=Yv$，仍记相应型解为 $u$，置 $r=u-v$。有
$$
    Y[u]\le Y[v],\qquad
    \|Y^{1/2}r\|\le\alpha\|Y^{-1/2}Tv\|\le C_1\|v\| .
$$
第一式由原方程配 $u$，第二式由 $(Y+\alpha T)r=-\alpha Tv$ 配 $r$。对最后一步，由 $|C[w]|\le\|w\|\sqrt{A[w]}\le Y[w]/(2\sqrt\beta)$，$Y^{-1/2}TY^{-1/2}$ 的算子范数至多为 $1/(2\sqrt\beta)$。故 $\|r\|\le C_1\beta^{-1/2}\|v\|$。又由 (6)，
$$
  \|Yr\|^2\le -2\Re\langle Y^2v,r\rangle+\alpha b L[u]
                         \le C_2\beta^{3/2}\|v\|^2 .
$$
因 $Yr=-\alpha Tu$，得到一致估计
$$
       \boxed{\qquad
           \|Yr\|+\|Tu\|\le C_3\beta^{3/4}\|v\| .
            \qquad}                                                \tag{7}
$$

选充分大的二幂 $\beta_0$，取 $\beta_j=2^j\beta_0$，$j\ge0$。把 $L<2\beta_0$ 合成第零带，其余各带为 $[\beta_j,2\beta_j)$，$j\ge1$。给定 $v\in\operatorname{Dom} L$，写 $v_j$ 为各带投影，$u_j$ 为取 $\beta=\beta_j$、输入 $v_j$ 的上述解。令 $Uv=\sum_j u_j$。在 $\operatorname{Dom} L$ 上取等价范数 $\|v\|_*=\|(L+\beta_0)v\|$，则
$$
 \begin{split}
      \sum_j \big(\|u_j-v_j\|_*+\|T u_j\|\big)
         &\le C_3\sum_j \beta_j^{-1/4}\|v_j\|_*\\
         &\le C_4\beta_0^{-1/4}\|v\|_* .
 \end{split}
$$
故和在所需图中收敛。$T Uv=\sum_j T u_j$ 在反对偶中成立，右侧其实在 $\mathcal N$。$C_4$ 与 $\beta_0$ 无关，选到 $C_4\beta_0^{-1/4}<1$，则 $U$ 在 $\operatorname{Dom} L$ 的该图上有有界逆。由 $T=(TU)U^{-1}$，$T$ 从 $\operatorname{Dom}L$ 有界到 $\mathcal N$。这也说明为何一开始只在强制方程的解上取 (1) 已够。

现在对 $u\in\operatorname{Dom} L$，有 $P_tu\to u$ 于该算子图，故 (1) 给 (2) 第二式。对每一带的 $v_j=u_j-(u_j-v_j)$，用刚得的算子图界及 (7) 再得
$$
              \|T v_j\|\le C_5\beta_j^{3/4}\|v_j\| .                \tag{8}
$$
以下改回从一开始的二幂带 $E_j=\mathbf1_{\{2^j\le L<2^{j+1}\}}$，低端有限个带只改常数。

## 从四分之三阶到半阶

在 $\operatorname{Dom} L$ 上取正型
$$
                       B_*=K+cT^*T+bL ,
$$
其中 $T^*T$ 只代表平方范数型。$K$ 的第 $jj$ 块由同频 $C$ 的原型上盖控制在 $O(2^{3j/2})$，(8) 给 $T^*T$ 的同阶上盖。因此由正型的 Cauchy 不等式，
$$
            \|(B_*)_{jk}\|\le C_6\,2^{3(j+k)/4}.
$$
用 (8) 扣回 $T^*T$ 仍是同一上盖，所以 $K_{jk}$ 也有此界。对 $j\ge k+2$ 用 $i(L_j C_{jk}-C_{jk}L_k)=K_{jk}$，按[一侧界的隔带积分](relative.md#由一侧界取得角算子代表)得
$$
        \|C_{jk}\|\le C_7\, 2^{k/2}2^{-(j-k)/4}.
$$
反向用伴随，相邻和同带直接由原型界。对 $2^{k/2}\|E_k u\|$ 用可和核的卷积界，故 $C:\mathcal V\to\mathcal N$ 有界，证 (2)。

## 不带正则参数的版本

若 $T$ 在 $\operatorname{Dom}L$ 上已有 $\mathcal N$ 值，且在 $\operatorname{Dom}L^{3/2}$ 上有
$$
      K[w]\ge-c\|Tw\|^2-bL[w],
$$
则只需另设
$$
     \boxed{\qquad
       c\,r<2,\qquad
         r=\lim_{\beta\to\infty}\|T(L+\beta)^{-1}\| .
       \qquad}                                                     \tag{9}
$$
这里 $T$ 在 $\operatorname{Dom} L$ 的图上自动有界，由原型连续性及闭图定理。极限存在，因范数随 $\beta$ 单调下降。它就是 $T$ 对 $L$ 的相对算子界，直接用 $\|(L+\beta)u\|\le\|Lu\|+\beta\|u\|$ 及反向取极限即可。特别 $r=0$ 可用。

取 $\alpha>c$ 且 $\alpha r<2$。原一侧界按 $L$ 谱带逼近延到 $\operatorname{Dom}L$。对 $S_\beta=T(L+\beta)^{-1}$，展开平方即有
$$
      \|(I+\alpha S_\beta)y\|^2
          \ge (1-\alpha b/(4\beta))\|y\|^2 ,
$$
因为 $\sup_{t\ge0}t/(t+\beta)^2=1/(4\beta)$。令 $0\le h\le1$，由两端平方的凸组合减去 $h(1-h)\alpha^2\|S_\beta y\|^2$，
$$
     \|(I+h\alpha S_\beta)y\|^2
        \ge (1-\alpha b/(4\beta)-\alpha^2\|S_\beta\|^2/4)\|y\|^2 .
$$
大 $\beta$ 时括号有统一正下界。因此从 $h=0$ 的恒等出发，按范数连续性和此逆上盖，整段可逆。严格地说可逆参数集是开集，由一致逆界及 Neumann 级数也是闭集。所以 $Y+\alpha T$ 将 $\operatorname{Dom}L$ 映满 $\mathcal N$。型解唯一，故大 $\beta$ 下全部型解已在 $\operatorname{Dom}L$。展开原界得 (6)，前述 (7)–(8) 及隔带证明适用。于是 (2) 成立。

## 常数二的边界

以下纯角模型说明，若只在算子核上读未正则的下界，(9) 的严格号不可去掉。取 $\ell^2(\mathbb N_{\ge1})$，令 $A e_n=a_n e_n$，$a_{n+1}=a_n^2$，$a_1$ 充分大。取 $0<\delta\le1/2$，$a_0=0$，置
$$
           T e_n=\delta(a_n e_{n+1}-a_{n-1} e_{n-1}),\qquad C=-iT .
$$
有限支撑时有
$$
       |C[u]|\le2\delta\sum_n a_n |u_nu_{n+1}|
              \le2\delta\|u\|\sqrt{A[u]} ,
$$
故 $C$ 在 $\mathcal V$ 上给连续 Hermitian 型，实结构变号，满足全部 $A+2\xi C+\xi^2\ge0$。$T$ 将 $\operatorname{Dom}L$ 连续送入 $\mathcal N$，$r=\delta$。确实正移部分对 $L+\beta$ 的相对范数为 $\delta$，负移部分的相对范数至多 $\delta/(2\sqrt\beta)$。但 $\|T e_n\|/\sqrt{1+a_n}\to\infty$。

有精确的一侧界
$$
                  K[u]\ge-(2/\delta)\|Tu\|^2 .
$$
为证此式，令 $y_n=a_n u_n$，$d_n=a_n/a_{n+1}=1/a_n$，$y_0=0$，则
$$
 \begin{aligned}
       K[u]&=2\delta\sum_{n\ge1}(1-d_n)\Re(\overline y_{n+1}y_n),\\
       \|Tu\|^2&=\delta^2\sum_{n\ge1}|y_{n-1}-d_n y_{n+1}|^2 .
 \end{aligned}
$$
若将两式中 $d_n$ 项先去掉，则 $K+(2/\delta)\|T\cdot\|^2$ 的值为
$$
            \delta D,\qquad D=|y_1|^2+\sum_{n\ge1}|y_n+y_{n+1}|^2 .
$$
由交错求和和 Cauchy 得 $|y_n|\le\sqrt n\sqrt D$。所去项中的负贡献绝对值至多 $6\delta D\sum_{n\ge1}(n+1)d_n$，$d_n^2$ 项非负。取 $a_1$ 大到此和乘六小于一，得证。故 $cr=2$ 已允许 (4) 对每个 $\epsilon$ 成立而 $C$ 没有所需的角图界。本模型只检验角型判据，没有实现实际网、应力标签及完整换轴。

## 导入同楔压力的上界

由 (1) 和 (4)，或直接由 (3)，已经得到 $C:\mathcal V\to\mathcal N$ 图有界。后一种情形取任一固定 $\epsilon$ 即有 (1)，然后对 $\operatorname{Dom}L^{3/2}$ 上的 $w$ 解正则便得到 (4)。不带正则参数时，(9) 配一份固定下界也可替代 (1)。

此时照[同楔单边稿 (4)](../charge/side.md#从一侧得到联络的算子代表)逐频率使用 (4)，对紧正长度、全质量光滑并有 $D_\lambda$ 导数的波 $z$ 得
$$
 \begin{aligned}
    \mathcal J(z,z)
      &\le 8\epsilon\left(\|\mathsf M z\|^2+
                      \|\Lambda^{-1}(D_\lambda-\tfrac12)z\|^2\right)\\
      &\quad+4c_\epsilon\left(\|\Lambda^{-1}z\|^2+
                                    \|\Lambda^{-1} C z\|^2\right).
 \end{aligned}                                                       \tag{10}
$$
这里 $D_\lambda=\lambda\partial_\lambda$，$C$ 的范数按 $d\lambda$ 取。换元 $v=\lambda^{-1/2}z$ 后正是 Fourier 积分的 $\int\|C\widehat v\|^2$。对于[同楔测试](../charge/side.md#两簇对角值)的平滑高片，由[联络衰减 (3)](../charge/decay.md#平滑高片的误差)末项仍为 $O(L_0^{-2})$，$L_0$ 是高片长度阈值。该稿 (1)、(5) 给质量与伸缩图逼近时这一项的收敛。对测试的有限和用三角不等式即可。故仍可依次令簇距趋于无穷、$L_0$ 趋于无穷、$\epsilon$ 趋零，得到[同楔单边稿 (5)–(6)](../charge/side.md#两簇对角值)。其余单簇还原和频率局部化原样给 $\mathcal P\le0,\ K\ge0$。最后由[一侧交换子排除](sign.md)得 $d=0$，无穷测度使用该稿的有限片归约。

**范围。** 判据 (3) 在联络有角图代表时与 (4) 等价。对一般型，(1) 正是为避免只在算子核上验证不等式留下的缺口。只要在强制方程的解上有一份固定的 (1)，就已能配合全部 (4) 使用。这里未从实际网证明这些不等式。
