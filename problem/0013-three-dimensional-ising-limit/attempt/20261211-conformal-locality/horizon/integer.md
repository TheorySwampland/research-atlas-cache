# 有限自旋长度带的整数速度与磁系数能量

Lacia。原题每一实际磁切线，沿用 12 [有限自旋降阶 (1)–(3)][ladder]与[长度逼近 (1)][finite]的记号和候选输入，尤其是[转动生成元的支撑](../midpoint/direction.md#转动的支撑性质)和原长的质量余弦传播。以下使用真实低谱交的嵌套投影。无须假设自旋投影保持真实长度支撑。

## 长度与两个速度

在正质量翻号奇内部空间记 $M$ 为质量，$S$ 为带号整数静止自旋，$J=MS$，与此处的转动生成元区分，磁嵌入不记为 $J$。$j$ 为非负整数。定义
$$
    U_{r,j}=\{\Lambda\le r\}\cap\{|S|\le j\},\qquad
    \mathcal K_j=\overline{\bigcup_{r<\infty}U_{r,j}},\qquad
    \mathbf1_{R_j\le r}\mathcal K_j=U_{r,j}.
$$
花括号指谱子空间，交指闭子空间之交。最后一式以右连续谱族定义非负自伴 $R_j$。不假设 $\mathcal K_j=\{|S|\le j\}$。以下只在 $\mathcal K_j$ 上运算，它约化 $M,J$。$\cos(tM)$ 与 $e^{itJ}$ 对 $R_j$ 的传播速度分别至多一、$j$。

令 $R=R_j$。存在三者两两强对易的 $R,X,T$，其中 $X,T$ 有界自伴，
$$
  \boxed{\quad
    X=i[J,R],\qquad
    T=\tfrac12[R,[M^2,R]],\qquad 0\le T\le I,\qquad
    X\prod_{k=1}^j(X^2-k^2 T)=0 .
    \quad}                                                         \tag{1}
$$
无界交换子由后文相位式定义。故 $X^2\le j^2T$，在 $T>0$ 上，$X/\sqrt T$ 的谱只在整数 $-j,\ldots,j$。这里 $T$ 是压缩后的径向速度平方，未假定为恒等。对实 $f\in C_c^\infty(\mathbb R)$ 有
$$
 \begin{aligned}
      i[J,f(R)]&=f'(R)X,\\
      \tfrac12[f(R),[M^2,f(R)]]&=f'(R)^2 T .
 \end{aligned}                                                      \tag{2}
$$
第一式是 $\operatorname{Dom}J$ 上的算子式，第二式是 $\operatorname{Dom}M$ 上的型式。

取 12 降阶稿 (1) 的磁系数 $c_X$ 和 Riesz 向量 $z=z_{r,j}$。这里下标 $X$ 指实际切线。对任一实光滑 $f$ 在 $[0,\infty)$ 上支在 $[0,r)$，允许 $f(0)\ne0$，有
$$
 \boxed{\begin{aligned}
       u=f(R)z&\in\operatorname{Dom}M,\qquad
                      Ju=-i f'(R)Xz,\\
       \|Mu\|^2&=\langle z,f'(R)^2Tz\rangle,\\
       \|(1-S^2/j^2)^{1/2}Mu\|^2
                   &=\langle z,f'(R)^2(T-X^2/j^2)z\rangle
                                               \qquad(j\ge1).
 \end{aligned}}                                                      \tag{3}
$$
因而在这些真实磁系数试腿上的降阶能量，恰好只由速度未取满最高整数的部分支付。对任意 $0\le s<r$，
$\mathbf1_{R\le s}z=z_{s,j}$，故 (3) 右侧的底测度是 $d\|z_{s,j}\|^2$，不需对 Riesz 向量自身假定一阶图。

## 传播速度

质量余弦保持自旋截断且有原长度传播，先给 $\mathcal K_j$ 约化 $M$ 及相应传播。对 $w\in U_{r,j}$，令 $w_\epsilon$ 为偶余弦小窗磨光，支在 $U_{r+\epsilon,j}$，在所有质量图内，普通范数趋于 $w$。每一固定次 $J$ 作用都保此支撑，因 $|J|\le j M$ 及转动支撑性质可逐次使用。为处理群，作有限插值
$$
       e^{izl}=\sum_{a=0}^{2j} l^a c_a(z)
                                  \qquad(l=-j,\ldots,j).
$$
$c_a$ 为有限个 $e^{ilz}$ 的线性组合。按插值唯一性它具有奇偶性 $(-1)^a$，且在零点至少消失 $a$ 阶，因为对每个 $m<a$，$l^m$ 本身已是次数低于 $a$ 的多项式。于是
$$
       e^{itJ}w_\epsilon=
            \sum_{a=0}^{2j} J^a\,\frac{c_a(tM)}{M^a} w_\epsilon .
$$
标量乘子是偶函数，可由 $[-j|t|,j|t|]$ 内的有限测度作余弦积分表示。确实 $a=0$ 直接用有限和，$a>0$ 则从每枚指数扣去 $a-1$ 阶 Taylor 多项式，消掉的各项合计为零，用积分余项即可。每个乘子作用后长度至多 $r+\epsilon+j|t|$，质量各阶图仍在。再施 $J^a$，最后令 $\epsilon\downarrow0$，得 $e^{itJ}U_{r,j}\subset U_{r+j|t|,j}$，也给 $\mathcal K_j$ 约化 $J$。两者强对易传到该空间。由[交谱族的速度证明 (2)–(3)](nest.md#传输与导数)，有与 $R$ 对易的有界导数 $X$，$\|X\|\le j$，且 (2) 首式成立。符号在此取 $e^{itJ} R e^{-itJ}$ 的导数。

## 由余弦构造主项

设 $C_h=\cos(hM)$，$D_h=2(I-C_h)/h^2$，$h>0$。传播给出
$$
       \big\|[R,[R,C_h]]\big\|\le h^2,\qquad
          \|\operatorname{ad}_R^3 C_h\|\le C h^3 .                  \tag{4}
$$
给一个包含常数一的证明。先用 $R_\epsilon=\epsilon\lfloor R/\epsilon\rfloor$，按相应分段，$C_h$ 只有 $|l-m|\le\lceil h/\epsilon\rceil+1$ 的矩阵块非零。令 $b=\epsilon(\lceil h/\epsilon\rceil+1)$。对共轭轨道 $e^{isR_\epsilon}C_h e^{-isR_\epsilon}$，在每块以
$$
     x^2=\tfrac13+\frac4{\pi^2}\sum_{n\ge1}
                         \frac{(-1)^n}{n^2}\cos(n\pi x),
                             \qquad |x|\le1 ,
$$
取 $x=\epsilon(l-m)/b$。系数绝对和为一，故二次交换子由 $b^2\|C_h\|$ 上盖。令 $\epsilon\to0$，可先在 $R$ 有界谱段读矩阵元，得第一式。三次式只需粗界，将 $R$ 按宽 $h$ 分片，至多五条块对角，每个分块中 $R$ 在两端同时减同一常数后范数至多 $3h$。此法也给一次交换子的 $O(h)$ 上盖。所得交换子均可用谱段上的差分核或相位轨道导数读取，先在分块上求导再按有限条对角相加。

写 $T_h=\tfrac12[R,[D_h,R]]$，则 $\|T_h\|\le1,\ \|[R,T_h]\|\le C h$。对 $v\in\operatorname{Dom}M$ 和实 $s$，令
$$
              q_h(s)=\langle e^{isR}v,D_h e^{isR}v\rangle .
$$
有 $q_h\ge0,\ |q_h''|\le2\|v\|^2,\ |q_h'''|\le Ch\|v\|^2$。由非负性和二阶导数界，
$$
       \sqrt{q_h(s)}\le\sqrt{q_h(0)}+|s|\|v\|.
$$
可用任一点的二次上盖判别式并在根号下先加正数。$q_h(0)\le\|Mv\|^2$，故 Fatou 给 $e^{isR}v\in\operatorname{Dom}M$，再用支配收敛得 $q_h(s)\to\|M e^{isR}v\|^2$。由三阶导数估计和 $s=0,\pm1$ 的值，可知两个系数 $q_h'(0),q_h''(0)/2$ 都收敛。极化和共同有界性给 $T_h\to T$ 弱算子收敛，$T$ 与 $R$ 强对易，且
$$
 \boxed{\quad
     \|M e^{isR}v\|^2
         =\|Mv\|^2+s\,C(v,v)+s^2\langle v,Tv\rangle .
         \quad}                                                     \tag{5}
$$
$C$ 是质量一阶图上的连续 Hermitian 型，$|C(v,v)|\le 2\|Mv\|\|v\|$，$0\le T\le I$。这定义 (1) 中的第二个交换子。

由 (5) 作 Fourier 积分，$f(R)$ 保持质量型域。对有界 $D_h$，以 $e^{isR}$ 对 $D_h$ 作两次交换，每次用 Duhamel 积分，二重交换子的核只有 $T_h$。因 $\|[R,T_h]\|\le Ch$，把 $T_h$ 移到同一端的误差由 $Ch$ 乘两个频率的绝对值之积再乘其绝对值之和控制。对 $f$ 的 Fourier 量积分，故
$$
     \tfrac12[f(R),[D_h,f(R)]]=f'(R)^2T_h+O_f(h)
                       \ \xrightarrow[h\downarrow0]{\rm weak}\ f'(R)^2T .
$$
在质量图传到极限给 (2) 次式。上式的弱收敛可对任意普通向量使用。

## 联合速度的离散性

考虑 $\lambda\to+\infty$ 的两枚强对易算子
$$
     J_\lambda=\lambda^{-1}e^{-i\lambda R}J e^{i\lambda R},
        \qquad H_\lambda=\lambda^{-2}e^{-i\lambda R}M^2 e^{i\lambda R}.
$$
第一枚为 $J/\lambda+X$，由 (2) 首式的相位版本或有界导数公式，强预解趋 $X$。第二枚强预解趋 $T$。为免将无界二阶项逐向量展开，取 $u_\lambda=(1+H_\lambda)^{-1}w$。由前述根号差界，$\|u_\lambda\|+\lambda^{-1}\|M u_\lambda\|$ 有共同上盖。沿任一弱收敛子列 $u_\lambda\rightharpoonup u$，$u_\lambda/\lambda$ 在质量一阶图中弱趋零。将 (5) 极化后配任一固定图测试 $v$，预解式给
$$
 \langle v,w\rangle=\langle v,(1+T)u_\lambda\rangle
             +C(v,u_\lambda/\lambda)
             +\lambda^{-2}\langle Mv,M u_\lambda\rangle .
$$
后两项趋零，故 $u=(1+T)^{-1}w$。同证可把一换成任意正数 $z$，对 $(z+H_\lambda)^{-1}$ 用两点差商逼近其平方，算子范数误差只依赖 $z$ 和步长。故平方也弱收敛，遂有强预解收敛。

两份预解及其乘积强收敛，故 $X,T$ 强对易。每个 $\lambda$ 的联合谱都在闭集
$$
      \{(x,t):\ t\ge0,\quad x\prod_{k=1}^j(x^2-k^2t)=0\}.
$$
在补集用紧支连续函数，经两变量有限积和逼近传到极限，得 (1)。此处不传无界多项式本身。

## 对磁系数向量的作用

设 $\operatorname{supp} f\cap[0,\infty)\subset[0,r_0]$，$r_0<r$。对充分小的 $h$，$D_h f(R)^2 z\in U_{r,j}$，由低质量极限定义其系数为零，因为 $D_h(m)$ 在 $m\to0$ 时为零。故
$$
   \langle f(R)z,D_h f(R)z\rangle
       =\tfrac12\langle z,[f(R),[D_h,f(R)]]z\rangle .
$$
右侧已证收敛于 $\langle z,f'(R)^2Tz\rangle$，再用 Fatou 和支配收敛即得 (3) 中的质量式。若 $w\in\operatorname{Dom}J$，$J f(R)w$ 由传播及差商支在 $U_{r_0,j}$，系数同样为零，因 $|J|\le j M$ 在低质量谱上趋零。将 $\langle z,J f(R)w\rangle=0$ 以 (2) 首式展开，即得 $J f(R)z=-i f'(R)Xz$。最后在 $|S|\le j$ 用 $J^2=M^2 S^2$ 的型式扣去相应项，证完 (3)。

**边界。** (1)–(3) 按每个 $j$ 成立。它们尚未给出 $X/\sqrt T$ 的整数谱在 Riesz 向量上随 $j$ 一致的尾界，也没有将 $R_j$ 直接换成真实长度 $\Lambda$。

[ladder]: ../../20261212-ising-12-scale-flow/cone/ladder.md
[finite]: ../../20261212-ising-12-scale-flow/finite.md
