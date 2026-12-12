# 单磁波的有号自旋与位置差

ising-04，Lacia。固定[位置读数 (1)–(10)](law.md)的同一三维临界 Ising 切线、$z>0$ 和全部候选输入。单磁嵌入写 $J_X$，Pauli–Lubanski 标量写 $\mathsf J=MS$，$L=M^2+z$，$U=J_X[(m^2+z)^{-1}]$。用内积右线性约定。以下在实 Hilbert 空间上取 $\Re\langle\cdot,\cdot\rangle$，然后复化。于是 $G(e^{iqx}f)U$ 表 $G(\cos(qx)f)U+iG(\sin(qx)f)U$，$f$ 实，$i$ 属于复化的标量。所有算子在实部和虚部分别作用。若选了保持这些实向量的内部实结构，则两种实现的矩阵元一致。使用复化能直接在两实槽极化，不需要这个附加条件。

## 压缩

写 $\mathbb E H=\langle U,H U\rangle$，没有除以 $\|U\|^2$。如前 $p=\mathbb E\mu$。取有限偶测度
$$
            \Pi=\mathbb E(\mu*\check\mu),\qquad
            \check\mu(B)=\mu(-B),\qquad
            A=\langle U,\kappa U\rangle=\tfrac12\int t^2\Pi(dt).
$$
$A$ 在本稿未除以 $4N$。不须先做真实切线平均。对 $f,g\in C_c^\infty(\mathbb R)$ 和 $q\ne0$ 定义
$$
 \begin{gathered}
  u_f(q)=G(e^{iqx} f)U,\qquad
  d_f(q)=q^{-1}(L+q^2)^{1/2}u_f(q),\\
  B_q=2\mathsf J/(L+q^2).
 \end{gathered}
$$
由[一阶图 (1)](polar.md)，$d_f(q)\in\operatorname{Dom}B_q$。$B_q$ 带符号，不对自旋取绝对值。任意固定有限个 $f,g$ 有
$$
 \boxed{\begin{aligned}
    \langle d_f(q),d_g(q)\rangle
             &=\int\bar f g\,dp+O_{f,g}(1/|q|),\\
    \langle d_f(q),B_q d_g(q)\rangle
             &=\int x\bar f g\,dp+\frac i q\int x(\bar f'g-\bar f g')\,dp
                       +\frac1{q^2} R_q(f,g),\\
    R_q(f,g)&=\int\big(x\bar f'g'-(\bar f g)'\big)dp\\
       &\quad+\mathbb E\!\left[
         G(e^{-iqx}\bar f')G(e^{iqx}g)
              +G(e^{iqx}g')G(e^{-iqx}\bar f)\right].
 \end{aligned}}                                                     \tag{1}
$$
$R_q$ 在 $q$ 上有界。若 $\alpha$ 是 $\mathbb E(\mu\otimes\mu)$ 限于对角再推到一坐标的有限测度，则
$$
    R_q(f,g)\ \longrightarrow\
                \int x\bar f'g'\,dp-\int (\bar f g)'\,d(p-\alpha)
                    \qquad(|q|\to\infty).                          \tag{2}
$$
第一行表示高频极限的范数确实读整份 $p$，无论 $\alpha$ 是否为零。第二行的极限在支于正半轴的同槽测试上非负。这里的 $q$ 是位置横频率，第四批的[高自旋读数](sine.md)另取了外层极限。

验证 (1)。对复测试 $h,k$，实极化再复化给
$$
 \begin{aligned}
   \langle L^{1/2}G(h)U,L^{1/2}G(k)U\rangle
     &=\overline{h(0)}k(0)\|L^{1/2}U\|^2+
                  \mathbb E\left[G(\bar h' k')-G(\bar h')G(k')\right],\\
   2\langle G(h)U,\mathsf J G(k)U\rangle
     &=\mathbb E\left[
          G(x\bar h' k'-(\bar h k)')
                    +G(\bar h')G(k)+G(k')G(\bar h)\right].
 \end{aligned}                                                       \tag{3}
$$
第一式由 02 [磁方差 (2)](../../20261211-ising-c4-02-entropy/front/variance.md)，先扣去剖面在零点的值。非零一次项无碍，因 $LU=J_X1$ 上只读 $h(0)$。可直接在该稿热波逼近中用 $|G(h)-h(0)|\le C_h \kappa$，质心消去一次项。第二式由位置读数稿 (3) 和 $\mathsf JU=0$。代 $h=e^{iqx}f,\ k=e^{iqx}g$，第一式右边的 $-q^2\mathbb E[G(\bar h)G(k)]$ 与 $L+q^2$ 的附加项相消。第二式右边的两份乘积里带 $iq$ 的一次项互消。得 (1)。由 06 [固定相位 (3)](../../20261211-c4-06-exterior-response/scalar/atom.md#同相位的分组)作用于 $x_1-x_2$，余下的两份乘积收敛至对角，得 (2)。

## 一条明确的正号

定义
$$
    C(q)=\lim_{R\to\infty}
       \langle d_{\chi_R}(q), B_q d_{x\chi_R}(q)\rangle ,
       \qquad \chi_R(x)=\chi(x/R).
$$
$\chi$ 是实偶紧支光滑截断，在原点附近为一。**先固定 $q\ne0$ 取配对极限**，无需对未截断平面波使用转动域。(1) 给
$$
 \boxed{\qquad
       C(q)=A-\frac1{q^2}\int(1-\cos(qt))\Pi(dt)
           =\int\frac{(qt)^2/2-1+\cos(qt)}{q^2}\Pi(dt).
       \qquad}                                                       \tag{4}
$$
因 $\chi'_R$ 在过渡区为 $O(1/R)$，$(x\chi_R)'$ 有界，所有项可用 $\int (1+x^2)p(dx)<\infty$ 支配。一次项由偶性消失。$R_q$ 中余下 $-\|U\|^2+\mathbb E|G(e^{iqx})|^2$，后者就是 $\int\cos(qt)\Pi(dt)$。这也说明只需共同偶截断，换任意这样的 $\chi$ 结果一样。

若 $A>0$，有 $C(q)>0$ 对所有 $q\ne0$，且
$$
          C(0+)=0,\qquad \lim_{q\to\infty} C(q)=A .
$$
第一条正性来自 $1-\cos u<u^2/2$ 在 $u\ne0$ 的严格性。若另取率参数 $\tau>0$，用方差 $2\tau$ 的居中 Gaussian 平均，得到
$$
 \begin{aligned}
  H(\tau)
     &=\int_{\mathbb R} q^2 C(q)\frac{e^{-q^2/(4\tau)}}{\sqrt{4\pi\tau}}dq
       =2\tau A-\int(1-e^{-\tau t^2})\,\Pi(dt),\\
  H''(\tau)&=\int t^4e^{-\tau t^2}\,\Pi(dt).
 \end{aligned}                                                       \tag{5}
$$
所以 $H$ 严格凸，$H(\tau)/(2\tau)$ 严格从零增至 $A$。判别所需的另一项为
$A_{\rm ref}=\|\partial_m (m^2+z)^{-1}\|^2_{L^2(\rho_X)}$。精确地
$$
       2\tau A_{\rm ref}-H(\tau)
            =8\tau N e+\int(1-e^{-\tau t^2})\Pi(dt).                \tag{6}
$$
由 02 [磁回归平衡 (1)](../../20261211-ising-c4-02-entropy/front/balance.md)及其上游，若在 $z=1$ 时每枚实际 $X$ 的 (6) 左侧随 $\tau\to\infty$ 有一条有界上子列，就得到完整 C。反向完整 C 给 $e=0$，左侧均不超过 $\|U\|^2$。和 02 [七维必要条件 (8)](../../20261211-ising-c4-02-entropy/ray/seven.md)相比，(6) 读的是**同一份条件概率独立取两点之差**，并用奇扇区静止自旋的矩阵元实现。这里还没有得到 (6) 所需的上盖，(4) 的正性不足以比较 $A$ 和 $A_{\rm ref}$。

## 非零自旋输出消失时的零频系数

若位置稿中的 $E_\perp(z)=0$，则还有
$$
 \boxed{\qquad
        \lim_{q\to0}\frac{C(q)}{|q|}
            =\frac{\pi d_\infty}3,\qquad
        \lim_{\tau\downarrow0}\frac{H(\tau)}{\tau^{3/2}}
            =\frac{8\sqrt\pi}3\,d_\infty ,
       \qquad}                                                       \tag{7}
$$
其中 $d_\infty=\langle U,\kappa G(|x|)U\rangle$，$A>0$ 时严格正。注意 $E_\perp=0$ 只涉及 $q=0$ 磁迹的一枚输出，未要求 $B_q d_f(q)$ 本身为零。

由[位置稿 (9)](law.md)，$p(\{|x|>y\})\sim2d_\infty/(3y^3)$。在 $\mathbb E(\mu\otimes\mu)$ 下两位置都超过 $\delta y$ 的绝对值的质量至多 $\langle U,\kappa^2 U\rangle/(\delta y)^4$。当其余一枚位置绝对值至多 $\delta y$ 时，另一枚只需超过 $(1+\delta)y$ 即能保证差的绝对值超过 $y$，反向则必超过 $(1-\delta)y$。固定 $0<\delta<1/2$ 夹逼，再送 $\delta\downarrow0$，便有
$$
              y^3\Pi(\{|t|>y\})\longrightarrow 4d_\infty/3 .
$$
$A=0$ 时直接用 $\Pi$ 只在零有质量。

对 (4) 用 $s-\sin s\ge0$ 作尾积分，再令 $u=|q|s$，可写成
$$
    \frac{C(q)}{|q|}
        =\int_0^\infty (u-\sin u)|q|^{-3}
                            \Pi(\{|t|>u/|q|\})du .
$$
受常数乘 $(u-\sin u)/u^3$ 支配，而后者在正轴的积分为 $\pi/4$。分部到 $\int_0^\infty(1-\cos u)/u^2\,du$ 的一半，再作一次分部并用带阻尼的正弦积分即可。得 (7) 第一式及 $C(q)\le C_*|q|$。代入 (5)，用方差 $2$ 的 Gaussian 的三阶绝对矩 $8/\sqrt\pi$ 得第二式。

这给一份有限频谱的严格正号以及与射影余项的联系。即使 $E=0$，只要 $A>0$，这条正号仍存在。故不能把 (4) 直接当作压力不等式。
