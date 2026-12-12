# 实坐标与复坐标的同一组高次矩

Lacia，ising-07。采用[无穷远源实半径 (1)–(5)](orbit.md)、[球面坐标 (1)、(4)](../ground/coordinate.md)、10 [高频源 (1)–(3)](../../20261211-ising-c4-10-replica-coupling/orbit/source.md)、[实磁源判据 (1)–(7)](../../20261211-ising-c4-10-replica-coupling/orbit/green.md)及各自候选输入。下文始终固定目标切线 $X$，$r>0$ 取实半径，$C_r=Q+r^2 A$，$U_r=C_r^{-1}\Lambda_X$，$G(r)=\|D U_r\|^2$，$H'(r)=2rG(r)$，$H(0)=0$。

## 准确的两个算子矩

置 $T_i=2r C_r^{-1/2}J_i C_r^{-1/2}$，$i=1,2$，按型定义，$T_+=T_1+iT_2$。$T_i$ 是自伴压缩，$T_+$ 也是压缩，因为标记位置上相应乘子模至多一。取符号 $w=C_r^{1/2}U_r$，它不是普通二次向量。下列只对 $n\ge1$ 的矩使用此记号，第一次作用均指
$$
      T_i w=2r C_r^{-1/2}J_i U_r .
$$
[物理图 (1)](pole.md)保证右端是真二次向量。令
$$
       a_n(r)=\|T_1^n w\|^2,\qquad b_n(r)=\|T_+^n w\|^2 .
$$
有
$$
 \boxed{\begin{aligned}
      \sum_{n\ge1} z^{2n} a_n(r)
              &= H(r)-H(r\sqrt{1-z^2})\qquad(0<z<1),\\
      b_n(r)&=\frac{2n^2 r^{2n}}{(n!)^2}
                  \int_0^\infty p^{2n-1}\|\Phi_{U_r}(p)\|^2\,dp .
 \end{aligned}}                                                     \tag{1}
$$
这里 $\Phi$ 的径向梯度单位同[水平热时间](arrival.md)。特别 $a_1=r^2G(r)$，$b_1=2a_1$。

为证，实 $z$ 时取 $W=U_{r\sqrt{1-z^2},rz e_1}$。按[实半径 (1)–(3)](orbit.md)，$\Delta=W-U_r$ 在共同图中，且
$$
       C_r^{1/2}\Delta=z(I-zT_1)^{-1}T_1 w,\qquad
       \Lambda_X(\Delta)=2rz(U_r,J_1 W).
$$
第二式右边 $W$ 可换为 $\Delta$，因 $(U_r,J_1U_r)=0$。于是它等于 $z^2(T_1w,(I-zT_1)^{-1}T_1w)$，按轴反射展开即得第一式。

再取水平复位移 $rz(1,i)$，其复双线性长度平方为零。由 [实半径 (1)](orbit.md)的局部图解析性及同样的 Neumann 级数，差的 $n$ 次系数为
$$
        T_+^n w=\frac{r^n}{n!}C_r^{1/2}(\partial_1+i\partial_2)^n U_r .
$$
位移导数在共同图中取，零次项仍须扣掉。将 $C_r$ 型写成径向梯度 Fourier 表示，乘子 $p^n e^{in\varphi}$ 的梯度模平方是 $2n^2p^{2n-2}$。相位与原角导数的交叉项积分为零，按关于第一轴的反射，原向量不变而角导数变号。其余的 $p^{2n}$ 零阶项及径向交叉项之和恰是 $U_r$ 与 $p^{2n}U_r$ 的形式配对，为零。可直接用磁环 $W_{r,l}$ 与 $p^{2n}U_r$ 配对，$C_r W_{r,l}=Z_l$ 的右端因 $\|p Z_l\|\to0$ 消失。为说明左侧可传递，$\partial_i W_{r,l}\to\partial_i U_r$ 于 $C_r$ 图，见[紧环方程 (3) 后](arrival.md#穿过原点之外的型方程)。在径向导数项可将一份动量先移入 $W_{r,l}$，再计乘子微分的零阶项，后者只需 $D W_{r,l}\to DU_r$。其余固定次幂均由实半径局部图解析性给出。故得到 (1) 次式。

## 实矩是实半径上的 Stieltjes 矩

在物理梯度闭像上以 $\int |y|^2 |F|^2 d\mu$ 为闭型，域取 $F=Dv,\ v\in\operatorname{Dom}\sqrt B$，生成元记 $R$。确实 $\|\sqrt B v\|$ 控制 $\|v\|$，所以该域在型范数下完备；正高度紧支有界预测已给物理型核，故稠密。设 $d\sigma_X(t)$ 为 $DU_1$ 的 $R$ 谱测度乘 $(1+t)^2$。由[两半径差 (1)](orbit.md)有
$$
       D U_r=\frac{1+R}{r^2+R}D U_1,\qquad
       G(r)=\int_0^\infty\frac{d\sigma_X(t)}{(r^2+t)^2}.
$$
第一式先以型域梯度测试两半径之差，$D U_1$ 本身不需在 $R$ 型域。故
$$
   \boxed{\qquad
       a_n(r)=r^{2n}\int_0^\infty
                          \frac{d\sigma_X(t)}{(r^2+t)^{n+1}} .
          \qquad}                                                  \tag{2}
$$
由 (1) 首行及 $H'(r)=2rG(r)$ 展成正级数即可。特别 $r^2a_n(r)\to\int e^{-qt}d\sigma_X(t)$，若 $n/r^2\to q>0$。可按 $(1+t)^{-2}$ 支配，因前二次多项式项已给 $(1+t/r^2)^{n+1}$ 的对应正下盖。

另令 $W=\sqrt{2/\pi}K_0$，$K_0$ 为第二类修正 Bessel 函数。定义实半径的密度比
$$
               m_X(r,p)=\|\Phi_{U_r}(p)\|^2/W(rp)^2 .
$$
由 (1) 以 $u=rp$ 换元，
$$
    \boxed{\quad
      b_n(r)=\frac{\Gamma(n)}{\sqrt\pi\,\Gamma(n+1/2)}
        \frac{\int_0^\infty u^{2n-1}W(u)^2 m_X(r,u/r)\,du}
             {\int_0^\infty u^{2n-1}W(u)^2\,du}.
         \quad}                                                     \tag{3}
$$
确实用 $K_0(u)=\frac12\int_0^\infty t^{-1}e^{-t-u^2/(4t)}dt$，两次代入后先积 $u$，再把两个时间积分拆成和与比，得 $\int_0^\infty u^{2n-1}W(u)^2du=2^{2n-2}\Gamma(n)^4/(\pi\Gamma(2n))$。该式的检测在 $n\to\infty$ 时位于 $u/n\to1$，由在两相邻阶使用该积分恒等式即可核对二阶矩。

## 接到 10 的平移差

令 $Y=X_{[r]}$，$r\to\infty$，$\theta=1-1/(2r^2)$。10 的[位移差 (1)–(4)](../../20261211-ising-c4-10-replica-coupling/orbit/increment.md)给
$$
 \boxed{\begin{aligned}
   \mathcal N_Y(r^2)
      &=r\sum_{n\ge1}\frac{1-\theta^{2n}}{2n}\,b_n(r)+o(1),\\
   \lim_{r\to\infty}r\sum_{n\ge1}\frac{1-\theta^{2n}}{2n}
                 \frac{4^n}{\binom{2n}n}a_n(r)
      &=\mathcal L_{\rm real}(X)
           :=\int_0^\infty [H(\sqrt{1+s^2})-H(s)]\,ds .
 \end{aligned}}                                                     \tag{4}
$$
第一式误差一致于实际切线。第二式只由实半径决定。

核对第一式。按 (1) 次行和正项求和，若 $d\nu_{r,A}=p\|\Phi_{U_r}(p)\|^2dp$，则
$$
   r\sum_{n\ge1}\frac{1-\theta^{2n}}{2n}b_n(r)
    =r^2\int \frac{I_1(2rp)-\theta I_1(2\theta rp)}p\,d\nu_{r,A}(p) ,
$$
其中 $I_1=I_0'$。改用 $Y$ 的单位，$U_1^Y$ 对应 $r g_X(r)U_r^X$，$p_Y=r p_X$，$d\nu_A$ 多付 $r^3 K_X(r)$。因此右边成为
$$
       K_Y(1/r)\int
        \frac{I_1(2p)-\theta I_1(2\theta p)}{p}\,d\nu^Y_{1,A}(p).
$$
在 $p\ge3$，方括号的差与 $I_0(2p)-I_0(2\theta p)$ 相对误差 $O(1/p)$。确实 $d[uI_1(2up)]/du=2up I_0(2up)$，与 $2p I_1(2up)$ 比较。$I_1/I_0=1+O(1/p)$，将首个 $u$ 因子换成一只多付 $O(1/p)$ 的相对量，按截断指数积分的一阶矩即得。余项在 $p\ge3$ 处按 $W(p)^2\lesssim e^{-2p}/p$ 及 10 的密度上盖积分，至多 $C r^{2\beta-2}$。小动量处两差除以 $p$ 也至多 $C(1-\theta)$，由导数式直接得到。余下正是该稿 (4) 证明中把 $d\nu$ 换成 $(E/p)d\nu$ 后的量，t16y [质量上盖 (1)](../../20261211-scale-rigidity/sphere/green.md)使替换的绝对误差为 $o(1)$。

第二式用 $\frac{4^n}{2n\binom{2n}n}=\frac12\int_0^1 u^{n-1}(1-u)^{-1/2}du$，由 (1) 首行，换元 $s=r\sqrt{1-u}$，得到取极限前的值恰为
$$
       \int_0^r
          \frac{H(\sqrt{s^2+(1-\frac1{4r^2})(1-s^2/r^2)})-H(s)}
                       {1-s^2/r^2}\,ds .
$$
$G$ 递减，故 $s\ge1$ 时被积式至多 $G(s)\lesssim s^{-3+2\beta}$。$s<1$ 且 $r$ 大时由 $H$ 在有界区间的上盖即可。因此支配收敛。等价地，
$$
       \mathcal L_{\rm real}(X)
           =\frac{\pi}{2}\int_0^\infty
                   \left(t^{-1/2}-(1+t)^{-1/2}\right)d\sigma_X(t) .
                                                                    \tag{5}
$$
代入 (2) 前的 $G$ 表达并用 Tonelli 即得。

## 固定点的所有阶都相等

若 $X$ 整场尺度固定，维数为 $\Delta\in(1/2,3/4)$，令 $\delta=\Delta-1/2$。则
$$
 \boxed{\qquad
       a_n(r)=\frac{\Gamma(\Delta)}{2\sqrt\pi}
                       \frac{\Gamma(n-\delta)}{\Gamma(n+1)}r^{2\delta},
       \qquad
       b_n(r)=\frac{4^n}{\binom{2n}n}\,a_n(r).
          \qquad}                                                  \tag{6}
$$
给出不依赖极限顺序的常数核对。按 10 [固定点预解 (6)](../../20261211-ising-c4-10-replica-coupling/orbit/green.md)，
$$
       U_1=\int_1^\infty (t^2-1)^{\Delta-1}u_t\,dt .
$$
于是
$$
 \begin{aligned}
   G(1)&=2\Delta\iint_{s,t>1}
        \frac{(s^2-1)^{\Delta-1}(t^2-1)^{\Delta-1}}
                    {(s+t)^{2\Delta+1}}ds\,dt\\
       &=\Delta\int_0^\infty
               \frac{u\cosh u-\sinh u}{(\sinh u)^{2\Delta+1}}\,du
        =\frac{\Gamma(\Delta)\Gamma(1-\delta)}{2\sqrt\pi}.
 \end{aligned}
$$
中间取 $s=\coth x,t=\coth y,u=x+y$。末步可先对 $0<\Delta<1/2$ 分部并用 Beta 积分，再对 $0<\Re\Delta<3/2$ 作解析延拓，使用前一行差已合并的积分。故 $H(r)=G(1)r^{2\delta}/\delta$，(1) 首行给 (6) 首式。

再在单位半径算 $b_n$。以 $E=\sqrt{p^2+M^2}$，上式磁波的系数为
$L(E)=\Gamma(\Delta)(2/E)^\delta K_\delta(E)/\sqrt\pi$。用同一质量谱规范，
$$
   \|\Phi_{U_1}(p)\|^2
          =\int_0^\infty L(E)^2
                                  \frac{M^{2\delta-1}}{\Gamma(2\delta)}\,dM .
$$
在第一象限以 $p=E\sin t,\ M=E\cos t$ 变换。(1) 次行中角积分为 $B(n,\delta)/2$，径向积分用
$$
       \int_0^\infty E^{2n-1}K_\delta(E)^2dE
                =\frac{2^{2n-3}\Gamma(n)^2
                         \Gamma(n+\delta)\Gamma(n-\delta)}{\Gamma(2n)} .
$$
此式同 (3) 使用两份 $K_\delta$ 的指数积分即可。代入 Gamma 倍角得
$b_n(1)=\Gamma(\Delta)\Gamma(n-\delta)/(2\Gamma(n+1/2))$，即 (6) 次式。一般 $r$ 恢复 $r^{2\delta}$。由此和[位移差 (2)](../../20261211-ising-c4-10-replica-coupling/orbit/increment.md)，固定点上必有 $\mathcal L_{\rm real}(X)=\mathcal L(X)$。

## 仍需的比较

取 $d_n(r)=b_n(r)-4^na_n(r)/\binom{2n}n$。由 (4)，10 所需的反向在每个固定 $X$ 上精确等价于
$$
          \liminf_{r\to\infty}r\sum_{n\ge1}
                    \frac{1-\theta^{2n}}{2n}d_n(r)
                     \le \mathcal L(X)-\mathcal L_{\rm real}(X).
                                                                    \tag{7}
$$
这里去掉右侧的实预解项须另有 $\mathcal L_{\rm real}(X)\le\mathcal L(X)$。仅由水平旋转和两个自伴坐标的压缩性不能把 $d_n$ 当成非正。例如在 $\ell^2(\mathbb Z)$ 上取双边加权移位 $S e_j=c_j e_{j+1}$，$c_{-1}=c_0=c\in(0,1)$，其余权一。令 $T_+=S$，$T_1=(S+S^*)/2$，$T_2=(S-S^*)/(2i)$，$w=e_0$，旋转按整数角阶对角作用，另有 $e_j\mapsto e_{-j}$ 的反射。此时 $b_2=c^2$，$a_2=c^4/4+c^2/8$，所以 $d_2=2c^2(1-c^2)/3>0$。这仅检验抽象压缩的推理，没有实现真实 Ising 的多半径关系。
