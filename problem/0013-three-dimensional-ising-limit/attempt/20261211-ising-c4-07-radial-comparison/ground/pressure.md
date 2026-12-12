# 固定物理热时间的三层位置差读出光面压力

本端 ising-c4-07，Lacia。采用[推进坐标](channel.md)、t16v [刚体推进 (2)](../../20261211-tangent-uniqueness/shell/ground/boost.md)、05 [双楔磁波 (2)–(4)](../../20261211-ising-c4-05/energy/packet.md)、[二阶尾 (1)](../../20261211-ising-c4-05/energy/tail.md)、[有界位置强极限 (1)](../../20261211-ising-c4-05/boost/strong.md)、08 [单磁预解压力 (1)–(3)](../../20261211-ising-c4-08-even-spectrum/cluster/magnet.md)及其候选前提。本页把 08 已给的内部压力换成**真面上一次固定正时间**的物理热核和位置型差。两次热流都用 $A$，没有以截锥热核代替。

## 一个有限时间的恒等式

在任一实际切线上，$A$ 为物理能量，$P$ 为任一水平轴动量，$N=A-P$，$Q=D^*|y|^2D$ 为真面位置型。内积第二槽线性。记
$$
    E_L(t;v)=Q[e^{-tL}v]-\Re Q(v,e^{-2tL}v),\qquad
         L=A,N,\qquad t>0 .
$$
先对水平动量紧带上的光滑磁波 $v$ 作以下计算，所需三份波在共同位置及能量型域内，且 $v,e^{-2tN}v$ 在 $J$ 算子域，$J$ 为该轴推进。则有精确等式
$$
 \boxed{\begin{aligned}
   2 A[e^{-tA}e^{tP}v]-\tfrac{2}{t^2}E_A(t;e^{tP}v)
                &=4N[e^{-tN}v]-\tfrac{2}{t^2}E_N(t;v).
 \end{aligned}}                                                     \tag{1}
$$

确实把 $w=e^{-2tN}v$ 放入
$$
       Q(e^{tP}v,e^{-tP}w)
             =Q(v,w)-t^2\langle v,A w\rangle+2it\langle Jv,w\rangle .
$$
这是两份水平 Fourier 梯度的乘积律和刚体推进式。紧带外光滑截断，即可在有界乘子上使用。由 $i[J,N]=-N$，
$$
       2\Re\, i\langle Jv,e^{-2tN}v\rangle
                        =2t\langle v,N e^{-2tN}v\rangle .
$$
代入得 (1)。特别 $t$ 不必趋零。这个交叉项中需要 $\langle Jv,w\rangle$ 的虚部，不能在前一步就去掉它。

## 单枚磁波的大推进

记光坐标 $A=(a+b)/\sqrt2$、$P=(b-a)/\sqrt2$、$2ab=M^2+k^2$，谱测度 $db\,dk/b$，$M$ 是内部质量，$m$ 是磁质量，$I$ 为单磁等距。写
$$
 U_\epsilon=e^{i\log(1/\epsilon)J},\qquad
 d_\epsilon=\sqrt2\,\epsilon,\qquad
 C_\epsilon=d_\epsilon U_\epsilon Q U_\epsilon^*,\qquad
 \mathcal Q=b(-\partial_k^2+\Lambda^2).
$$
$\Lambda$ 为内部长度，$U_\epsilon N U_\epsilon^*=d_\epsilon a$。固定 05 双楔磁波稿 (4) 的 $h(b)$，$h_0\in C_c^\infty((-1/2,1/2))$ 且 $\|h_0\|_2=1$，$f\in\mathscr F$。取实 $\chi\in C_c^\infty(0,\infty)$ 非零，归一
$$
                  \int_0^\infty|\chi(b)h(b)|^2\,db/b^2=1 .
$$
在真面使用
$$
 \psi=h(b)h_0(k)I f,\qquad
 v_\epsilon=\chi(d_\epsilon P) U_\epsilon^*\psi,\qquad
 F_{\epsilon,t}=e^{tP}v_\epsilon .
$$
虚位移在一枚随 $\epsilon$ 变化的紧水平轴动量窗上进行。它本身的范数不要求一致有界。令
$$
 \mathcal J(z)=8\|M z\|^2+2\Re\langle\Lambda M^4z,\Lambda z\rangle
                                            -2\|\Lambda M^2z\|^2 .
$$
则对每个固定 $t>0$，
$$
 \boxed{\quad
     \lim_{\epsilon\downarrow0}
       \frac8{d_\epsilon}\left[
             A[e^{-tA}F_{\epsilon,t}]
                         -\frac1{t^2} E_A(t;F_{\epsilon,t})\right]
                         =\mathcal J(I f) .
       \quad}                                                       \tag{2}
$$
$A[\cdot]$ 是能量型。两项可各为 $1/\epsilon$ 阶，(2) 中先相减再放大。不同的固定 $t$、$h_0$ 及归一化外窗给同一极限。

## 在光坐标中作有限次展开

令 $w_\epsilon=U_\epsilon v_\epsilon=\chi(b-\epsilon^2 a)\psi$。每个固定非负整数 $j$ 都有
$$
 \begin{aligned}
       a^j w_\epsilon &\longrightarrow a^j\chi(b)\psi,\\
       C_\epsilon(a^j w_\epsilon,a^l w_\epsilon)
          &\longrightarrow\mathcal Q(a^j\chi(b)\psi,a^l\chi(b)\psi)
                                     \qquad (l\ge0).
 \end{aligned}                                                      \tag{3}
$$
首项可带任意固定能量幂，由物理磁谱及包络。第二项在推进前对 $a^j\psi$ 用 05 双楔磁波的多项式版本。具体地，位置型读作标记梯度乘 $y$ 的二次范数，计入 $d_\epsilon$。先乘 $\chi(d_\epsilon P)$ 再取位置，只另付 $O(d_\epsilon)$ 乘对应的零阶范数，后者由 $d_\epsilon U_\epsilon A U_\epsilon^*=b+\epsilon^2a$ 控制。有限水平频率乘子在标记空间通过水平平移作用。其与任意固定有界 Lipschitz 位置截断的交换子范数为 $O(d_\epsilon)$，由 $\chi$ 的平移 Fourier 一次矩直接得到。因而乘子后仍有 05 的一致二阶尾。确实用在半径 $L$ 内为零、$2L$ 外为一的光滑截断，交换后多付 $C d_\epsilon/L$ 乘原本有全局上盖的带位置向量。对有界位置的读数，先将 $\chi(b-\epsilon^2a)$ 强换为 $\chi(b)$，在 $b+\epsilon^2a$ 的根图中误差趋零，再用有界位置极限。送 $L\to\infty$ 并极化得 (3)。这个步骤没有主张 $\chi(b)$ 本身保持两楔表示。

还需控制 $e^{-t d_\epsilon a}$ 的余项。对 $u\ge0$、$e^{-u}$ 到三阶的 Taylor 多项式 $p_3(u)$，
$$
      e^{-u}-p_3(u)=u^4\int_0^1(1-r)^3 e^{-ru}\,dr/6 .
$$
$0\le c\le1$ 时 $a^4 e^{-c a}\psi$ 是共同 Schwartz 半范数的一族实时间磁测试波。确实在前向锥上将双楔测试的 Fourier 变换乘以 $a^4e^{-ca}$，在 $a\le-1$ 以光滑开关截掉，半范数共同有界。由 05 双楔磁波稿 (3) 的单侧粗界，
$$
     \|C_\epsilon^{1/2}a^4 e^{-ca}w_\epsilon\|\le C\epsilon^{-1}.
$$
这里仍可先加水平窗，付刚才的乘积律费用。固定 $t$，因而 $e^{-t d_\epsilon a}w_\epsilon$、$e^{-2t d_\epsilon a}w_\epsilon$ 各自的三阶余项在 $C_\epsilon$ 根图中至多 $C_t\epsilon^3$。三次项本身也只有这个量级，由 (3)。这同样给 (1) 各槽的域条件，$J$ 图由 Schwartz 及固定 $\epsilon,t$ 下的平滑紧水平窗给出。

在 $C_\epsilon$ 型中展开到二阶，零次和一次项相消，得
$$
 \begin{aligned}
 \frac{E_N(t;v_\epsilon)}{t^2 d_\epsilon}
    &= C_\epsilon[a w_\epsilon]
                  -\Re C_\epsilon(w_\epsilon,a^2 w_\epsilon)+o(1),\\
 \frac{N[e^{-tN}v_\epsilon]}{d_\epsilon}
    &\longrightarrow \langle w,a w\rangle,\qquad
                        w=\chi(b)\psi .
 \end{aligned}                                                       \tag{4}
$$
由 (1)、(3)，(2) 左端的极限是
$$
        4\big(4\langle w,a w\rangle-2\mathcal Q[a w]
                                   +2\Re\mathcal Q(w,a^2 w)\big) .
$$
对 $-\partial_k^2$ 的型按乘积律计算，
$2\mathcal Q_{\rm ext}[a w]-2\Re\mathcal Q_{\rm ext}(w,a^2 w)$
为 $2k^2/b$ 的期望，抵消 $4a$ 中的横动量项。剩余括号内逐 $b,k$ 是 $|\chi h h_0|^2\mathcal J(I f)/(4b)$。积分及外窗归一便得 (2)。

## 正时间下的标记读数

写 $S_t=e^{-tK}$ 为标记传递，$D e^{-tA}=S_t D$。按 t16v [标记传播 (2)](../../20261211-tangent-uniqueness/harnack/rotation/propagation.md)，$S_t$ 保位置一次图。对 $u=F_{\epsilon,t}$ 令 $G=D u$，则
$$
 \boxed{\begin{aligned}
    A[e^{-tA}u]&=\|S_t G\|^2,\\
    E_A(t;u)&=\|y S_tG\|^2-\Re\langle yG,y S_{2t}G\rangle,\\
    \langle y_i S_tG,S_tG\rangle
                    &=\Re\langle y_i G,S_{2t}G\rangle\qquad(i=1,2).
 \end{aligned}}                                                     \tag{5}
$$
末行是刚体的一次矩消去。确实 $D^* y_iD=J_i$，且 $[J_i,A]=-iP_i$ 与 $A$ 对易，故 $e^{-tA}J_i e^{-tA}=(J_i e^{-2tA}+e^{-2tA}J_i)/2$ 在这里为精确配对式。于是第二行中的位置都可减去同一个固定中心。两热时间无需同时趋零。

令 $\Pi$ 为标记空间向真实梯度闭像的投影，$R(u)=(1-\Pi)y D u$。还可精确拆出速度项，
$$
 \boxed{\quad
   A[e^{-tA}u]-t^{-2}E_A(t;u)=
      \left\|\frac{M}{\sqrt A}e^{-tA}u\right\|^2
       +t^{-2}\left[\Re\langle R(u),R(e^{-2tA}u)\rangle
                                -\|R(e^{-tA}u)\|^2\right].
       \quad}                                                      \tag{6}
$$
这里 $M^2=A^2-|\mathbf P|^2$。由 t16v [刚体平方分解 (1)](../../20261211-tangent-uniqueness/shell/stationary/wind.md)，$\Pi y_i D$ 的内积等同于 $A^{-1/2}J_i$。在 $J_i e^{-sA}u=e^{-sA}(J_i+i sP_i)u$ 中展开，投影后的第二行 (5) 等于 $t^2\sum_i\|P_i A^{-1/2}e^{-tA}u\|^2$，一次交叉抵消，故得 (6)。在这份差中可将 $R$ 的三个自变量分别换成 $v_\epsilon,e^{-tN}v_\epsilon,e^{-2tN}v_\epsilon$，位置各自仍用原顺序。原因是 $(1-\Pi)$ 去掉水平乘子微分后产生的纯梯度，故 $R$ 交织水平乘子，两个反向的 $e^{\pm tP}$ 在配对中相消。

## 接回单预解窗

固定 $t=1$。在 (2) 左端先令 $\epsilon\downarrow0$，再使 $f\in\mathscr F$ 在偶 Schwartz 拓扑趋于
$e^{-\eta m^2}(1+m^2)^{-2}$，最后令 $\eta\downarrow0$。按 05 双楔磁波稿 (4) 的稠密性、t16w [磁窗图连续性](../../20261211-conformal-locality/light/scalar.md)和 08 单磁预解压力 (1)，这个有序极限恰是
$$
      j_X(1,1)=
         2\int\frac{4m^2}{(1+m^2)^4}\,d\rho_X(m)
                  -2\|\Lambda I[(1+m^2)^{-1}]\|^2 .                \tag{7}
$$
所以只要每枚实际切线的 (2) 左端在该次序下非正，就由 08 该稿 (2)–(3) 得完整 C。由 (6)，这要求位置乘梯度的正交余项在两次等长物理热步间有足量的中间增益。只有 (5) 的一次矩相消、热核保正或总二次收缩，均未给出此项。特别这里的输入是频带磁波，不能直接当作非负标记密度。
