# 奇偏振的统一图误差

Lacia，ising-c4-07。供 04 [奇偏振 (4a)–(4b)](../../20261211-scale-information/relative/triangle.md#只撤去一个二次位置权)及[严格性 (1)–(3)](../../20261211-scale-information/relative/uniform.md)使用。沿用其伸缩不变概率、同一增广网、完整两光线、混合二重对易子及速度饱和等候选输入。额外用[完整换轴 (1)](../global/vector.md)及 [08 正弦支撑](../../20261211-ising-c4-08-even-spectrum/parabola.md)。令单剪切谱系数 $D=1$。$W=J_w\mathcal S$，$T=J_t\mathcal C$，$\Lambda^2=\kappa$，$\mathcal V=\operatorname{Dom}M$，$J=MS$，$S$ 为自旋，$D_0=(1+M^2)^{1/2}$。$r$ 指参考长度，$\lambda$ 指真长度。

## 结论

设 $\delta=\pi_{\rm c}/8-\|\Lambda Z_{1,w}\|^2$，$\pi_{\rm c}$ 为圆周率。对充分小的 $\delta$，存在正长度的单位角向量 $b$，令 $I_b f(\lambda)=bf(\lambda)$ 在零长度处延零。对任一固定内紧段内的 $f\in C_c^\infty(0,\infty)$，
$$
 \boxed{\quad
    \|W f-I_b f\|+\|\kappa W f-W(r^2 f)\|_{\mathcal V}
                   \le C_f\sqrt\delta .
      \quad}                                                        \tag{1}
$$
对任意实奇光滑紧支剖面 $g$，记 $G=G(g)$，则有
$$
 \boxed{\qquad
       \|D_0^{-1}J G W f\|\le C_{g,f} .
        \qquad}                                                     \tag{2}
$$
常数仅要求固定紧段上有限个波半范数，放大缩小紧段只付多项式。对 $g=\sin(y\,\cdot)$ 先取空间光滑截断，允许上盖随截断半径至多多项式增长。在 04 [奇偏振 (4b)](../../20261211-scale-information/relative/triangle.md) 的两端取 $u=W f,v=W h$，将所有 $\kappa W$ 替为 $W r^2$，等式误差为 $O_{g,f,h}(\sqrt\delta)$。这个说法无需控制 $J\kappa W f$，特别也不声称它在 $\mathcal V^*$ 中。下文给出非紧支指数波的具体误差，以及用于分离测试的推论。

## 半阶长度谱的缺量

设 $m$ 为 $W$ 在正长度上的对数 Fourier 乘子，号为负，按[长度振荡](../metric/front.md#记号及结论)它是上半平面全纯收缩。对 $j=1,2$，记 $D_j(\xi)=1-\|m(\xi+ij)\|^2$，$\mathscr F$ 是酉对数换元与酉 Fourier 的复合。由长度支撑及对数卷积，
$$
  \langle\Lambda^j W f,\Lambda^j W h\rangle
     =\int(1-D_j(\xi))
                    \overline{\mathscr F[r^j f](\xi)}
                              \mathscr F[r^j h](\xi)d\xi .
       \tag{3}
$$
取 $j=1,f=h=e^{-r}$。$Z_{1,w}=\sqrt{\pi_{\rm c}/2}\,W e^{-r}$ 于正长度，故
$$
       \delta=\tfrac14\int_{\mathbb R}
                        |\Gamma(3/2-i\xi)|^2 D_1(\xi)\,d\xi .
$$
可选 $|\xi_0|\le1$ 使 $D_1(\xi_0)\le C\delta$。令 $b=m(\xi_0+i)/\|m(\xi_0+i)\|$。标量函数 $1-\langle b,m(z)\rangle$ 的实部非负，在所选点至多 $C\delta$。由 Poisson 平均和各高度的核之比，
$$
 \begin{split}
     &\int_{\mathbb R}\frac{1-\Re\langle b,m(\xi)\rangle}{1+\xi^2}d\xi
                     \le C\delta,\\
     &D_j(\xi)\le2(1-\Re\langle b,m(\xi+ij)\rangle)
                       \le C_j(1+\xi^2)\delta \quad(j=1,2).
 \end{split}                                                        \tag{4}
$$
因此 $\|W f-I_b f\|^2\le C\delta\sup_\xi(1+\xi^2)|\mathscr F f(\xi)|^2$，由 $W,I_b$ 等距。这一步不需先排除 $W$ 的零长度分量。内紧段上可用 $\|f\|_{H^1}$ 上盖平方根处的半范数。

## 质量图中的二次长度权

写 $H=-\partial_r^2$，取半轴 Dirichlet 实现。$M^2 W=W H$ 在测试波上成立。由[质量型的长度双对易 (4)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md#对数长度上的闭型)或 [02 的内部型 (3)](../../20261211-ising-c4-02-entropy/review/internal.md#无界抛物线)，有
$$
       \|M\kappa W f\|^2
          =\Re\langle\kappa W(H f),\kappa W f\rangle
                                         +4\|\Lambda W f\|^2 .
      \tag{5}
$$
核验无界端。先把 $\kappa$ 换成 $F_R(\kappa)$，$F_R(t)=t\chi(t/R)$，$\chi$ 在零点附近一，光滑紧支。由抛物线酉群二阶型和 Fourier 积分，最后一项换成 $4\|\Lambda F_R'(\kappa)W f\|^2$。同式用于两截断之差；(3) 同时控制 $f,H f$ 的二次长度矩，故左边是图 Cauchy，闭性给 (5)。

于是
$$
 \begin{split}
    \|M(\kappa W f-Wr^2 f)\|^2
      ={}&\Re\langle\kappa W(H f),\kappa W f\rangle+4\|\Lambda W f\|^2\\
        &-2\Re\langle\Lambda W f,\Lambda W H(r^2 f)\rangle
                                     +\|(r^2 f)'\|^2 .
 \end{split}
$$
对普通范数平方也只有 (3) 的 $j=1,2$ 读数及 $\|r^2 f\|^2$。全部 $D_j=0$ 时两式右侧均为零，可直接用参考半轴的 $W=1$、$\Lambda=r$ 及 (5)。所以 (3)–(4) 给 (1)，在固定紧段上 $\|f\|_{H^3}$ 已够。至此没有使用复零点。

## 两符号复指数波

令 $p=a+i t$，$a>0$，$e_p(r)=e^{-pr}$，$\nu(q)=1-G(e^{iqx})$。在此节 $q>0$。由[接触长度公式 (3)](../../20261211-ising-c4-02-entropy/contact.md)，$W e_p=(Z_p-Z_{-p})/(\sqrt{2\pi_{\rm c}}p)$ 于正长度，$Z_{-p}$ 取左半平面的分式。$\nu(q)$ 消灭零长度。对 $\Re p\ge\epsilon>0$，有
$$
      \|D_0\nu(q) Z_{\pm p}\|
                \le C q^2(1+|p|)^2 (1+\epsilon^{-1})^{5/2}.
       \tag{6}
$$
由两列参考长度输入 $(r^{-1}+p)e^{-pr},\,\pm p e^{-pr}$，可直接用
$$
   \|\Lambda Z_{\pm p}\|\le C(a^{-1/2}+|p|a^{-3/2}),\quad
   \|\kappa Z_{\pm p}\|\le C(a^{-3/2}+|p|a^{-5/2}).
$$
短端先截去再按乘长度后的二次范数取极限。由 $\mu$ 质心为零，$|\nu(q)|\le q^2\kappa/2$。质量加权用[复调和估计](../wave/speed.md#换轴后的有理项)，此处无须 $\Re(p^2)>0$。具体对 $g=1-\cos(qx),\sin(qx)$ 分开，有
$$
    \|M G(g) Z_{\pm p}\|^2
        \le q^4\|\Lambda Z_{\pm p}\|^2+|p|^2\|G(g)Z_{\pm p}\|^2 .
$$
确实对 [02 调和近似 (4)](../../20261211-ising-c4-02-entropy/harmonic.md#调和近似) 把实次项改为 $\Re(p^2)$ 并移至右侧，短端余项仍由 $G(g)^2\le C_q\Lambda^4$ 消掉。导数方差中扣掉原点值。结合普通上盖即得 (6)，局部有界及谱截断还给 $\mathcal V$ 值全纯性。

只用单个角谐波的复零点会给 $|j|/(1+M^2)$ 的指数权。所需 $D_0^{-1}J$ 在质量图输入上还差一个大质量因子。下面先对剖面作动量平均，使用换轴相位在整个紧环上的变化。

## 实参数的换轴分部

取 $g\in C_c^\infty$，$g(0)=0$，不要求奇性，写 $g(x)=\int\varphi(q)e^{iqx}\,dq$。设 $g$ 支于 $[-R,R]$，$R\ge1$。按 dyadic 半径 $Q=2^k$ 对正半轴分解，取固定的光滑单位分割 $\chi(q/Q)$，支于 $[1/2,2]$，具有二阶 Gevrey 上盖
$$
                   \|\chi^{(n)}\|_\infty\le C^{n+1}(n!)^2.
$$
例如先把 $e^{-1/x}$ 在 $x\le0$ 处补零，与其反射平移的同类函数相乘再归一积分，得一到零的过渡，取两个倍数的过渡差。导数界由 $x>0$ 作半径 $x/2$ 的 Cauchy 圆及 $\sup_x x^{-n}e^{-c/x}\le C^n n!$ 给出。

写 $P_L$ 为同时满足 $|j|\ge3$ 及 $|j|M/(1+M^2)\ge L$ 的投影，$L\ge1$。取
$$
          U_Q(p)=\int_0^\infty
                     \chi(q/Q)\varphi(q)\nu(q) Z_{\pm p}\,dq .
$$
负半轴可由反射化到相同问题。固定足够大的整数 $m$，令 $C_g$ 表 $g$ 的有限阶半范数乘 $R$ 的固定多项式，以下允许放大。对 $\Re p\ge1/4$，由 (6) 有
$$
       \|D_0 U_Q(p)\|\le C_g Q^3(1+Q)^{-m}(1+|p|)^2 .
       \tag{7}
$$
对 $1/2\le p\le2$ 实，另有
$$
 \|P_L D_0 U_Q(p)\|
     \le C_g Q^3(1+Q)^{-m}\,(1+Q+Q^{-1})^k
                   \exp\!\left[-c_0\sqrt{\frac{LQ}{R(1+Q)^3}}\right] ,
       \tag{8}
$$
其中 $k$ 是某个固定数。系数 $c_0>0$ 与模型、$R$ 无关。

证明。高自旋没有显式余项，[完整换轴](../global/vector.md#结论)给
$$
     P_j\nu(q) Z_{\pm p}
             ={q^2\over p^2}
              \left({q\pm p-iM\over q\pm p+iM}\right)^j
                           P_j\mathfrak r\,\nu(\pm p) Z_q ,
$$
$\mathfrak r$ 为横反射。令 $q=Qt$。相位的对数导数为 $2ij M Q/((Qt\pm p)^2+M^2)$。在所取谱上，倒数及其任意阶导数用 $C(1+Q)^2/(QL)$ 上盖，因它仅是二次多项式。其余振幅含
$$
     \chi(t)\,\varphi(Qt)\,Q^3t^2p^{-2}
                           P_L\mathfrak r\, D_0\nu(\pm p) Z_{Qt} .
$$
最后的图向量在 $t$ 的一个固定复邻域中由 (6) 以 $C(1+Q+Q^{-1})^k$ 上盖，故其导数只付 $C^{n+1}n!$。对 $\varphi(Qt)$，以 $x^n g(x)$ 的 Fourier 变换再分部 $m$ 次有
$$
       |\partial_t^n\varphi(Qt)|
             \le C_g(1+Q)^{-m}
                            (C R(1+Q))^n n! .
$$
合并得振幅的 $n$ 阶导数在 (8) 的指数以外上盖下只多 $(CR(1+Q))^n(n!)^2$。

从而每次分部把振幅 $a$ 换成 $-\partial_t(Ba)$，$B$ 为前面相位导数的倒数。重复 $n$ 次的费用至多
$$
                   \left(\frac{CR(1+Q)^3}{QL}\right)^n(n!)^2.
$$
可直接按归纳核验，令 $H=CR(1+Q)$、$B_0=C(1+Q)^2/(QL)$，第 $l$ 次后再求 $d$ 阶导数的界取 $(C' B_0)^l H^{l+d}((l+d)!)^2$ 乘固定上盖。下次 Leibniz 只保留 $B$ 的前两阶及自身，二项系数被阶乘比吸收。所有操作先在有界正质量带、有限自旋下同时进行，倒数是共同谱乘子，按同一范数界解除。取 $n$ 为小常数乘根号量的整数部分，得到 (8)。

## 从实段延到竖线

在 $\Re p>1/4,\Im p>0$ 用共形参数 $(p-1/4)^2$。从 $p=1+it$ 看实轴区间 $[1/2,2]$ 的调和测度至少是 $c(1+t)^{-3}$，$t\ge0$。直接对实段平方换元后的区间积分 Poisson 核即可，大 $t$ 时分子为 $3t/2$，分母为 $O(t^4)$。下半侧用反射。对 $P_LD_0U_Q(p)/(1+p)^3$ 的标量配对应用两常数定理，(7)–(8) 给
$$
   \|P_L D_0U_Q(1+it)\|
    \le C_g Q^3(1+Q)^{-m}(1+|t|)^3
                \min(1,\,B_Q^k e^{-\sqrt{L/L_0}}),
$$
其中 $B_Q=2+Q+Q^{-1}$，
$$
             L_0=C R(1+Q)^3(1+|t|)^6/Q .
$$
可增大绝对常数使 $L_0\ge1$。以门槛 $L_1=C' L_0(1+\log B_Q)^2$ 切开，高于此门槛时将指数中的一半支付 $B_Q^k$。再按二幂 $L\ge L_1$ 叠加，得
$$
       \|D_0^{-1}J U_Q(1+it)\|
           \le C_g Q^2(1+Q)^{3-m}
                               (1+\log B_Q)^2(1+|t|)^9 .
$$
低自旋用 $|J|\le 2M$。取 $m\ge6$ 后，全部正负动量环可和。因 $g(0)=0$，$G(g)Z_{\pm p}$ 正是这份和的负数。可先在长度紧带按普通向量积分，再以 (7) 穷尽。于是
$$
            \|D_0^{-1}J G(g) W e_{1+it}\|
                         \le C_g (1+|t|)^9 .
       \tag{9}
$$
负号波和正号波都使用了换轴，没有交换真实旋转与复参数。若用任意固定竖线 $a+it$，先按尺度换元把 $a$ 归到一，$g$ 的支撑、导数、质量权和 $W$ 的输入波只付 $a,a^{-1}$ 的固定多项式。

对 $f$ 的支撑在 $[r_0,r_1]\Subset(0,\infty)$ 取 $a=1/r_1$，将 $e^{ar} f(r)$ 零延拓后作 Fourier 反演。于是 $W f$ 是 $W e_{a+it}$ 的叠加。由 (9) 和 $D_0^{-1}J$ 的闭性得 (2)。例如在固定长度紧段，$H^{11}$ 上盖够用，伸缩段只需前述多项式。整个推导同样适用于任意满足 $g(0)=0$ 的光滑紧支剖面，无须奇性。

## 传给混合式

取 $u=W f,v=W h$，$f,h$ 实光滑紧支于正长度内。按 (2)，固定 $R$ 时 $G u,G v,K_R u,K_R v$ 都在 07 [混合公式 (5)](../commutator/power.md#只在一端作图逼近) 的图域，其中 $K_R=G(x^2\chi(x/R))$。此时 $u,v$ 也在 $\operatorname{Dom}J\cap\mathcal V$。故 04 [奇偏振 (4a)](../../20261211-scale-information/relative/triangle.md#只撤去一个二次位置权) 适用。先把两份 $J$ 留在 $G u,G v$。撤 $R$ 时，$K_Ru\to\kappa u$ 在 $\mathcal V$ 的证明只需[02 的质量型 (1)](../../20261211-ising-c4-02-entropy/review/internal.md#有界剖面)。具体取两枚截断差，普通收敛由 $|\kappa|=\mu(x^2)$ 支配，能量平方为
$$
 \Re\langle M^2u,(K_R-K_L)^2u\rangle+
      \langle u,\Gamma_{k_R-k_L}u\rangle .
$$
首项由 $\kappa^2u$ 存在和支配收敛趋零，因 $W$ 的长度支撑使 $\lambda$ 有界。第二项至多 $C\int_{|x|\gtrsim\min(R,L)}x^2 d\langle u,\mu(dx)u\rangle$。对 $v$ 同理。右侧 $G(k'_R)$ 的极限由质心零及 $C\Lambda$ 上盖给出。于是可得 (4b) 的转动仍在 $G u,G v$ 上的版本。

用 (1) 把所有 $\kappa W$ 换为 $W r^2$，(2) 保证误差 $O_{g,f,h}(\sqrt\delta)$。此后 $J$ 可以移回 $W(r^2 f),W(r^2 h)$。各常数所用 $g,f,h$ 支撑大小及有限次导数均只付多项式。特别 $f$ 与 $h$ 分居某个长度切口的低、高侧时，$J W f,JW(r^2 f)$ 在低侧，由所引 04 [尾 (3)](../../20261211-scale-information/relative/triangle.md#剪切的两种传递) 用两份导数的积分零得到。$W h,W(r^2h)$ 在低侧的误差为 $O_h(\sqrt\delta)$。以
$$
               A_g(f,h)=\langle G W f,J W h\rangle
$$
记相应的形式，得到
$$
       |A_g(f,r^2 h)-A_g(r^2 f,h)|
                          \le C_{g,f,h}\sqrt\delta .
       \tag{10}
$$
这里没有用模型列取极限。$C_{g,f,h}$ 可取上述各变量有限阶上盖的乘积。
