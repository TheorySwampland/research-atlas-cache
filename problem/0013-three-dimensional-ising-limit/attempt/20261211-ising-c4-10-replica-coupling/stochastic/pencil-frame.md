# 把二次铅笔实现为完整位置型

在[环境补全 (1)–(4)](pencil-full.md)上构造平移交织的闭线性算子 $\mathcal D$，取值为水平面上的 Hilbert 值二次函数，使
$$
        A[\Psi]=\|\mathcal D\Psi\|^2,\qquad
        Q[\Psi]=\||y|\mathcal D\Psi\|^2 .                           \tag{1}
$$
第二式采用第一式域内使右侧有限的全体向量。因此[位置铅笔](pencil-full.md)的本征问题可取完整加权域。以下只实现位置矩，不把该算子视为概率空间上的导子，也没有构造真实楔转动。

## 对数半径上的局部形式

沿用环境补全稿的 $p,k,\mathscr H,\mathscr E,\mathscr E_0,\mathscr Z$。写 $p=k(\cos\theta,\sin\theta)$，$t=\log k$，$c=(d-1)/2$，
$$
      u=k^c\Psi=V f+\zeta,\qquad
                f=k^c\phi,\quad \zeta=k^c\eta .
$$
于是 $A[\Psi]=\int \|u\|_{\mathscr E}^2 d^2p$。这里的水平 Fourier 归一选为酉。记
$$
 \begin{aligned}
   S_0 f&=-c f-(a-a^{-1})\partial_a f,\\
   W_0[f]&=\int (1-a^{-2})|\partial_a f|^2\,a\,d\mu(a).
 \end{aligned}
$$
以下先在 $a$ 有界支撑且到一光滑的函数上计算。$S_0$ 在 $\mathscr E_0$ 中反对称，因为 $(a-a^{-1})\partial_a$ 关于 $a\,d\mu(a)$ 的散度为 $d-1$，端点通量为零。由[压缩铅笔 (1)](pencil.md)，
$$
       Q_0[\phi]=\int
          \left[\|\partial_t f+S_0 f\|_{\mathscr E_0}^2+
                   W_0[f]+\|\partial_\theta f\|_{\mathscr E_0}^2\right]
                                                dt\,d\theta .       \tag{2}
$$
确实求 $p$ 导数时固定 $E=ka$，故径向导数贡献
$k^{-c-1}(\partial_t-c-a\partial_a)f$，而 $\partial_E$ 贡献 $k^{-c-1}\partial_a f$。配方给 (2)。$\zeta$ 的对应项为
$$
      \int\big(\|\partial_t\zeta\|_{\mathscr E}^2+
         \|\partial_\theta\zeta\|_{\mathscr E}^2+
                   (M+c^2)\|\zeta\|_{\mathscr E}^2\big)dt\,d\theta .
$$
这里去掉了对 $t$ 的一个全导数。环境补全稿 (3) 的末项成为
$-2d\,\Re\langle\zeta,V\partial_a f\rangle_{\mathscr H}$ 的积分。它逐点至多为 $C\|\zeta\|_{\mathscr E}\sqrt{W_0[f]}$，只需大 $a$ 的部分。

设 $T(a,b),B(k,E,F),Z_+(k,E,F)$ 为压缩铅笔稿的核。令 $B_1(a,b)=B(1,a,b)$，$Z_1(a,b)=Z_+(1,a,b)$。它们随 $k,E,F$ 同比缩放时的齐次次数分别为 $d-4,d-5$。令 $v=\partial_t f$，$L=v-c f-a\partial_a f$。把同稿 (4) 改写为 $dt\,d\theta$ 积分，角向项恰为 $T[\partial_\theta f,\partial_\theta f]$，其余为
$$
     \iint\left[T(a,b)\overline{L(a)}L(b)+
           2\Re\big(B_1(a,b)\overline{L(a)} f(b)\big)+
            Z_1(a,b)\overline{f(a)}f(b)\right]da\,db .              \tag{3}
$$
绝对值至多 $C(\|v+S_0 f\|_{\mathscr E_0}^2+W_0[f])$。确实 $L=v+S_0 f-a^{-1}\partial_a f$，在支撑内 $a\ge L_0$。第二项用零行减 $f(a)$，末项用零行零列换成差的平方，再照压缩铅笔稿的二幂段积分。

## 移去对称一次项

(3) 中与 $v$ 一次的部分写为 $2\Re\langle v,K f\rangle_{\mathscr E_0}$。按 Lebesgue 核看，$K$ 的对称部分为
$$
            K_{\rm s}(a,b)=
              \tfrac12(a\partial_a+b\partial_b+3-d)T(a,b).
$$
这里对称部分按双线性型写，内积的权已含在核里。公式由 $B_1$ 反对称以及 $-b\partial_b$ 向核分部得到。由
$T(a,b)=\int_{L_0}^\infty L^{d-3}H(a/L,b/L)dL/L$
可见该核等于 $\tfrac12 L_0^{d-3}H(a/L_0,b/L_0)$，只在固定紧段，仍有零行零列。故 $2\Re\langle v,K_{\rm s} f\rangle$ 为全导数，可去掉。去掉后 (3) 的上盖仍成立。事实上将 $v$ 写成 $(v+S_0 f)-S_0 f$，后者中的导数在固定紧段可由 $W_0$ 控制。所有不带导数的 $f$ 在该核中都可减去该段均值，再用一维 Poincaré 不等式。

综上，对 $w=\partial_t u$，(3) 乘 $\epsilon$ 和原各项合并后，$\partial_\theta$ 的平方项恰为 $\|\partial_\theta u\|_{\mathscr E}^2$。径向的被积式可写为一份二次型 $\mathcal F(w,u)$，它满足
$$
 \begin{aligned}
    \mathcal F(w,u)&=\|w\|_{\mathscr E}^2+
                   2\Re\langle w,S u\rangle_{\mathscr E}
                         +\mathcal F(0,u),\\
    \mathcal F(Vv+\omega,Vf+\zeta)
       &\asymp\|v+S_0 f\|_{\mathscr E_0}^2+W_0[f]+
                           \|\omega\|_{\mathscr E}^2+M\|\zeta\|_{\mathscr E}^2 .
 \end{aligned}                                                       \tag{4}
$$
$S$ 在 $\mathscr E$ 中反对称。这里 $w$ 可任取 $\mathscr E$，$u$ 先在上述稠密测试域内，$\omega,\zeta\in\mathscr Z$。第一行的向量由 $w$ 的连续配对给出。反对称性正是上文去掉对称部分的内容。第二行只须先取小 $\epsilon$ 再取大 $M$。全部常数都在固定 $d$ 下使用。

## 等距的联络实现

由 (4)，$\mathcal F(0,u)-\|Su\|^2$ 非负。用相应半内积的商及完备化写成 $\|Ru\|_{\mathscr R}^2$。列算子
$$
        \mathcal T\iota u=(Su,Ru),\qquad
             \iota u=(u,0)\in\mathscr E\oplus\mathscr R
$$
在子空间 $\iota\mathscr E$ 上为反对称列，且可闭。确实它的图范数等价于
$\|u\|^2+\|S_0 f\|^2+W_0[f]+M\|\zeta\|^2$ 的平方根，后者的导数在每个内部紧段上由弱导数唯一性可闭。取列的闭包。

将环境再加大，可取反自伴算子 $\mathcal S$，使
$$
      \operatorname{Dom}\mathcal S\cap\iota\mathscr E
                =\operatorname{Dom}\mathcal T,\qquad
       \mathcal S\iota u=\mathcal T\iota u .
$$
具体地，$x-\mathcal T x\mapsto x+\mathcal T x$ 是两个闭子空间之间的等距。把定义域的正交补按单侧移位送入其无穷多份副本，将值域的正交补从另一侧的无穷多份副本依次移入。所得酉算子 $U$ 的输入若在原环境且输出也在原环境，则必在原等距图内。$U$ 无本征值 $-1$，因为两侧副本中这样的向量由平方可和性只能全零，原等距图内则 $2x=0$。取 $\mathcal S=(U-I)(U+I)^{-1}$。若 $(U+I)y\in\iota\mathscr E$，同样由两侧移位的尾递推，副本分量必全零，且 $y,Uy$ 都在原环境，证明所需的精确图交。所有算子可先保持实结构，再复化。

现在令
$$
            \widehat{\mathcal D\Psi}(p)=e^{t\mathcal S}\iota u(t,\theta) .
                                                                    \tag{5}
$$
它与平移相位对易，范数平方为 $A[\Psi]$。用极坐标的二维 Dirichlet 积分，(5) 对 $p$ 的梯度平方积分为
$$
              \int\big(\|\iota\partial_t u+\mathcal S\iota u\|^2+
                                \|\partial_\theta u\|^2\big)dt\,d\theta .
$$
第一项恰为 $\mathcal F(\partial_t u,u)$。由 Plancherel 得 (1)。这也证明所用 $Q+A$ 型可闭。

## 完整域

设 (5) 的右侧 $Z(p)$ 属于 $H^1(\mathbb R^2)$，且 $\Psi$ 在状态二次空间与 $A$ 型域。先以仅依赖 $t$ 的光滑标量函数截到正有限环。远端截断没有费用问题。在 $t\to-\infty$，$\|\partial_t Z\|_{L^2(dt\,d\theta)}<\infty$ 给 $\|Z(t,\cdot)\|_{L^2(d\theta)}=o(\sqrt{|t|})$，由先固定起点再对尾部 Cauchy 得到。在 $[-2n,-n]$ 取斜率至多 $C/n$ 的截断，额外导数费用趋零。状态范数及 $A$ 型的收敛均由支配收敛。

在固定有限环内，沿 $t,\theta$ 对 $u$ 作平滑卷积。对 $Z$ 而言，沿 $t$ 平移 $h$ 时另乘固定的酉 $e^{h\mathcal S}$，故这些卷积在 $H^1$ 中仍然收敛。$u$ 本身在 $\mathscr E$ 值二次空间收敛，亦控制状态范数。平滑后的 $u$ 逐点在列图域内。事实上写
$$
               \iota u(t,\theta)=e^{-t\mathcal S}Z(t,\theta).
$$
经卷积后 $Z$ 可继续沿上述合成平移平滑，且其普通 $t$ 导数在二次空间中。对 $e^{t\mathcal S}\iota u$ 作差商，减去 $u$ 的普通导数，得到 $\mathcal S\iota u$ 在二次空间中存在，故几乎处处 $\iota u\in\operatorname{Dom}\mathcal T$。这一步也可在 $\mathcal S$ 的有限谱段做完再单调去截断。再一次普通卷积即可在图范数中平滑。最后用列图的稠密测试与光滑有限秩函数逼近，误差同时按 $u$ 的一阶范数和 $\mathcal T\iota u$ 的二次范数控制，足以按 (5) 保留位置型。由此最大型域没有多出的低能试探向量。

这一完成只针对位置一、二阶矩与水平平移。辅助空间的内部坐标不携带真空场代数，没有把它的 $J_i=\mathcal D^* y_i\mathcal D$ 等同物理 Lorentz 推进。
