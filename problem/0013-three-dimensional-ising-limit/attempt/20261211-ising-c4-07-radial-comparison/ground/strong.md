# 递增近本征列的合并与首态强连续

本端 ising-c4-07，Lacia。取[梯度比 (1)–(5)](picone.md)、[联合平均 (1)](average.md)及所有候选前提。另用[底态 (1)](../review-heat/ground.md)、[高矩稿末节](../review-heat/moment.md)、[递增类](../review-heat/strict.md)和[时钟](../review-heat/clock.md)。不调用原先的[单重稿](../review-heat/simple.md)。

## 结论

记 $X_n$ 为任一列实际切线，可重复。每枚切线上取两份有界递增类向量 $f_{j,n}$，$j=1,2$，中心化、二次范数一，分别在 $B_n=B_{1+|y|^2}$ 的算子域。两份递增类沿同一实现序列定义，不要求共同上确界。设 $\lambda_n$ 为中心化谱底，

$$
          \sum_j\|(B_n-\lambda_n) f_{j,n}\|_2\longrightarrow0 .
$$

则

$$
     \boxed{\qquad
       \|f_{1,n}-f_{2,n}\|_2+
       \|B_n^{1/2}(f_{1,n}-f_{2,n})\|_2\longrightarrow0 .
     \qquad}                                                      \tag{1}
$$

特别设 $P_X=\mathbf1_{\{\lambda_X\}}(B_X)$，$h_X$ 为单位正磁窗的面预测。$P_X$ 秩一，取向 $g_X=P_X h_X/\|P_X h_X\|$，则

$$
 \boxed{\begin{aligned}
   &\lim_{t\to\infty}\sup_X
      \left\|(1+B_X)^{1/2}\left(
       \frac{e^{-tB_X}h_X}{\|e^{-tB_X}h_X\|}-g_X\right)\right\|_2=0,\\
   & X_n\to X\quad\Longrightarrow\quad
      \lambda_{X_n}\to\lambda_X,\qquad
      g_{X_n}\to g_X\ \text{强},\qquad
      P_{X_n}u_n\to P_X u\ \text{强}\quad(u_n\to u\ \text{强}).
 \end{aligned}}                                                   \tag{2}
$$

实际切线按单位轴距二点定标。场的收敛采用原格子列紧性所用的场与片迹收敛，强收敛可用任意使可数面迹依概率收敛的共同耦合下二次收敛。不同切线间没有预设酉识别。

## 一条从梯度回到面读数的判据

取中心化面变量列 $u_n$，假定 $|u_n|^2$ 一致可积，$\|B_n^{1/2}u_n\|_2$ 有共同上盖。若 $Du_n\to0$ 于 $\mu_n$ 测度，即每个固定正阈以上的联合测度质量趋零，则

$$
                         \|u_n\|_2\to0 .                            \tag{3}
$$

为证，暂略 $n$，写 $P_t^A=e^{-tA}$。有
$\|u\|^2=\int_0^\infty\langle Du,D P_t^A u\rangle dt$。
起段 $[0,d]$ 至多 $C d$。长时尾 $\langle u,P_T^A u\rangle$ 一致趋零。后者用[底态稿的低能估计](../review-heat/ground.md#从一次下盖到固定磁窗)，在 $0<\lambda\le\epsilon$ 上由 $A\ge|\mathbf P|$ 及二维 $H^1$ 界给谱质量 $O(\epsilon^{1/2})$，只用中心化及二次位置能量上盖。固定 $d,T$ 后把第二槽的 $u$ 截到 $[-k,k]$，误差由 $\|D P_t^A\|\le C d^{-1/2}$ 和平方一致可积性任意压小。$|y|>R$ 上用第一槽的加权能量，费用 $O_{d,T}(1/R)$。在所余紧片上，第二槽梯度由[严格隙 (2) 后的固定几何界](../review-heat/strict.md)上盖于 $C_{d,T,R}k\,Dh=C_{d,T,R}k$。第一槽在 $\mu_n$ 下一次范数趋零，由二次范数有界及 $\sup_n\mu_n(1)<\infty$。依次取极限即得 (3)。这一步允许 $u_n$ 变号且不递增。

## 封顶与撤去封顶

以下 $\lambda=\lambda_n$，$B=B_n$，$f_j=f_{j,n}$。先将两份输入改为

$$
             v_j=(1+\lambda)(1+B)^{-1}f_j .
$$

此改动在 $(1+B)^{1/2}$ 范数内趋零，由
$v_j-f_j=(1+B)^{-1}(\lambda-B)f_j$。故 $\|v_j\|\to1$，且 $|v_j|^2$ 一致可积，由[递增近本征列的尾部](../review-heat/moment.md)及二次小量。对固定的 $n$，用 $c_N=1+(|y|\wedge N)^2$ 置 $v_{j,N}=(1+\lambda)(1+B_{c_N})^{-1}f_j$。这给有界且梯度非负的读数。确实[变速热浴](../review-heat/speed.md)的强收敛使各正时半群保持递增类，预解式用正时间平均和二次闭包，随后可先用物理时间正则再取极限，见[递增类的梯度](../review-heat/strict.md)。无需假定任意非负梯度都来自递增类。

由单调型极限，在每枚切线上有

$$
    v_{j,N}\to v_j,\quad B_{c_N}v_{j,N}\to Bv_j,\quad
      \sqrt{c_N}\,Dv_{j,N}\to\sqrt w\,Dv_j                         \tag{4}
$$

均为二次强收敛。末项先由 $D$ 闭性和局部截断得弱收敛，再用前两项给范数。选 $e_n\downarrow0$，可忽略有限首项，使每个 $n$ 的充分大 $N$ 都有 $\sum_j\|(B_{c_N}-\lambda_n)v_{j,N}\|_2\le e_n$。这是 (4) 及 $\|(B-\lambda)v_j\|\le(1+\lambda)\|(B-\lambda)f_j\|$ 的直接后果。取 $a=a_n\downarrow0$，$b=a^3\ge e_n$，$a<1/2$。

置 $F=Dv_{1,N}$，$G=Dv_{1,N}+Dv_{2,N}$，

$$
         l_a(s)=\min\{1,\log(1+s/a)/\log(1/a)\},
     \qquad L=l_a(G),\qquad S=L\,F/(G+b).
$$

两乘子取值在 $[0,1]$。由[梯度比 (5)](picone.md)，有

$$
        \mathcal E_{c_N}(L)+\mathcal E_{c_N}(S)
                    \le C\big(|\log a|^{-2}+a\big).                \tag{5}
$$

确实 $l_a$ 对 $\log(s+a)$ 的 Lipschitz 常数至多 $1/|\log a|$。对第二项，记录微分按乘积法则，跳差按 $|L_y-L_z|+\min(L_y,L_z)|r_y-r_z|$ 上盖，$r=F/(G+b)$。由 $l_a(s)\le C(s+b)/a$，除第一项外只花 $C a^{-2}\mathcal E_{c_N}^{G+b}(r)\le C a$。

固定 $n$ 后送 $N\to\infty$，下文用 $F=Dv_1$、$G=Dv_1+Dv_2$ 及相应 $L,S$。则 (5) 仍成立，左边换成全权 $w$。由 (4) 两乘子在 $L^2(\mu_n)$ 中强收敛，(5) 给无权联合型有界。按联合闭性得相应的记录微分及跳差弱收敛，先对两位置都乘固定有界截权作弱下极限，再撤去该截权即可。

## 消去比值的记录依赖

按[联合平均 (1)](average.md)，$L,S$ 在 $L^2(w\mu_n)$ 中各与一个确定常数相差 $o(1)$。$L$ 的常数必趋一。否则沿子列对某个 $\epsilon>0$，$L$ 在测度下至多 $1-\epsilon$，即超过该阈值的测度趋零。对每个固定 $s>0$ 有 $l_a(s)\to1$，故 $G\to0$ 于 $\mu_n$ 测度。由 $0\le Dv_1\le G$ 和 (3) 得 $\|v_1\|\to0$，矛盾。

于是存在 $0\le p_n\le1$ 使 $r-p_n\to0$ 于 $\mu_n$ 测度。乘回 $G+b$ 仍趋零，因为 $\int G^2d\mu_n$ 一致有界。故 $(1-p_n)v_1-p_n v_2$ 的梯度在该测度下趋零。它满足 (3) 的两个上盖，由此

$$
                     \|(1-p_n)v_1-p_n v_2\|\to0 .
$$

两槽范数都趋一，故 $p_n\to1/2$。换回原向量得 $\|f_1-f_2\|\to0$。用 $\|B(f_1-f_2)\|\le C$ 再得型范数结论，证 (1)。证明没有从梯度比的测度收敛直接推断梯度平方一致可积。

## 谱投影

在任一条固定切线上，递增类的线性张成二次稠密。非零的首态投影可由相应中心化输入作足够长 $B$ 热演化并除以范数逼近，且近本征误差趋零。这是谱演算，指数倾斜后的下端原子为正。热演化后每份输入仍在递增类。故 (1) 使所有这样的归一投影相同，投影秩一。

取 $q_X(t)=e^{-t B_X}h_X/\|e^{-t B_X}h_X\|$。由[磁窗重叠 (1)](../review-heat/ground.md)，
$\|(B_X-\lambda_X)q_X(t)\|\le C/t$，用 $x e^{-tx}\le1/(et)$ 和谱投影下盖即可。任意两列趋于无穷的时长用于 (1)，给出对全部切线一致的型范数 Cauchy 性。对固定切线，极限由谱演算为 $g_X$，即 (2) 首行。

最后核对固定时间比较。由[锐面 (7)](../../20261211-tangent-uniqueness/fk/sharp.md)及[时钟末节](../review-heat/clock.md)，在任一实现序列上，正高度磁窗的预测及其固定 $t$ 的二次时钟热演化，都从同一份格上规则强收敛。该规则使用速率 $\gamma_*(R+|i|^2/R)/2$。因此当 $X_n\to X$ 时，这两份面向量均强收敛。具体对其范数平方及与可数有界连续面柱的内积作检验。若某个检验不收敛，从每条实现序列取一个足够大格宽，在前 $n$ 个检验及场和片迹的弱收敛度量中均逼近 $X_n$ 到 $1/n$。所取格宽可要求大于 $n$。这条对角序列实现 $X$，与同一格上规则的强收敛矛盾。内积及范数收敛给强收敛，在共同耦合中用柱逼近展开平方即可。

由固定时间的 $\langle h_X,e^{-tB_X}h_X\rangle$ 负对数除以 $t$ 一致逼近 $\lambda_X$，得谱底连续。固定时长下分母有正下盖，故 $q_X(t)$ 强连续。由 (2) 首行，$g_X$ 也强连续。秩一给投影对任意强收敛输入的结论。以上不蕴含所有有号向量上存在统一的第二谱隙。
