# 加强实场偏置后，协方差的第一空间矩

ising-04，Lacia。固定 [单窗稿](window.md) 的三维临界最近邻 Ising 切线 $X$ 及其场单位。作白报告 $W+X$ 的后验计算，实际输入为 $W+\lambda h$，其中 $W$ 是标准白噪声，$h$ 为任意确定的有界实函数，$\lambda\ge1$。设全空间计算的磁化、条件协方差为 $m_\lambda(x),C_\lambda(x,y)$。这里的 $\lambda$ 只改变输入均值，模型始终保持不动。下列断言用同题候选原格结果，不假设切线有尺度律。

## 结论

设 $1/2<\alpha\le\beta<3/4$ 为 [滑动幂 (1)–(2)](../../20261211-tangent-uniqueness/rigidity/upper.md) 的指数。记 $\zeta=\beta/(3-\beta)$。选定
$$
           \frac1{4-2\beta}<q<\frac1{3-\alpha},\qquad
                 r=\lambda^{-q}.                                    \tag{1}
$$
区间非空。若有界区域 $U$ 的一个固定正宽邻域内 $h\ge c_0>0$，则对任意固定 $j\ge0,N,p<\infty$，$p\ge1$，有
$$
 \begin{aligned}
      \|m_\lambda(y)\|_p
         &\le C_p\lambda^\zeta \qquad (y\in\mathbb R^3),\\
     \int_{|y-x|_\infty\ge r}(1+|x-y|)^j
                       \|C_\lambda(x,y)\|_p\,dy
         &\le C_{j,p,N}\lambda^{-N} \qquad (x\in U),\\
     \int |x-y|^j\|C_\lambda(x,y)\|_p\,dy
         &\le C_{j,p}\, r^{3+j-2\beta} \qquad (x\in U).
 \end{aligned}                                                       \tag{2}
$$
点态均指几乎处处，范数只对输入白噪声取。常数可依赖 $U$ 的邻域宽度、$c_0$、$\|h\|_\infty$ 及场单位。特别地，在 $U$ 内
$$
 \boxed{\quad
   \lambda\int |x-y|\,E C_\lambda(x,y)\,dy
       + E\int C_\lambda(x,y)|m_\lambda(y)|\,dy=o(1).
 \quad}                                                              \tag{3}
$$
令 $f$ 为支在 $U$ 中的有界实窗，另有
$$
                    \operatorname{Var}_W(m_\lambda(f))=o(1).        \tag{4}
$$
负偏置区可由翻号得到同一结论。$h$ 在正宽邻域外可变号、可有跳跃，无须有紧支撑。证明所用的正场估计只在给定的正偏置区的环带上施加。尤其不能把白噪声扰动后每一份随机格场当作处处非负。

## 格胞和上游

采用 [单窗稿](window.md) 的上游及 t13s [正实场质量隙 (4)、(7)](../../20261211-tangent-uniqueness/entropy/mass.md)、[任意实场赔率 (3)](../../20261211-tangent-uniqueness/box/posterior.md)、[错配屏蔽 (4)–(10)](../../20261211-tangent-uniqueness/box/mismatch.md)。质量隙稿只取其单环带的多项式小量。格上先在充分大自由宿主中计算，可先固定有限测量盒，再耗尽宿主。以 $n$ 表物理单位内的格距数，$g_n^2=E[\sigma_0\sigma_{\lfloor n\rfloor e_1}]$，磁密度单位记作 $u_n\sigma_i$，其中 $u_n\asymp1/g_n$。对完整观测格胞，指数内实场为
$$
               H_i=u_n n^{-3}\lambda\bar h_i
                           + u_n n^{-3/2} Z_i,                      \tag{5}
$$
$\bar h_i$ 是格胞平均，$Z_i$ 为独立标准高斯。白报告似然的信号平方项不影响自旋分布。以下固定 $\lambda$，取 $n$ 足够大，特别是 (1) 的半径所对应的站数趋于无穷。

对于每个固定 $\lambda$，输入在任何固定大小立方的白噪声参照密度有全部正负矩。因而 [后验估计 (3)–(4)](../../20261211-c4-06-exterior-response/information/input.md)、[条件核 (3)–(4)](../../20261211-c4-06-exterior-response/information/kernel.md) 的固定测量盒收敛和完整壳比较适用。所需的单个局部密度界耗费可依赖 $\lambda$。先对固定盒、固定测试传格极限，再扩大测量盒，可在每个有界区域以 $L^p(dP;L^2(dx))$ 和 $L^p(dP;L^2(dx\,dy))$ 分别取 $m_\lambda,C_\lambda$ 的局部极限。远尾的具体一致性见下文。逐核有
$$
       0\le C_\lambda(x,y)\le K(x-y),\qquad
       K(z)\le C |z|^{-2\beta}\quad (0<|z|\le1),                    \tag{6}
$$
来自格上的实场比较和全尺度上界。下述仅有积分意义的逐点上盖也可先在有界区域用非负简单函数检验，再用格极限的依测度收敛及 Fatou 传递。

## 任意有界偏置下的磁化

对一枚站点，取物理半宽 $s=\lambda^{-1/(3-\beta)}$ 的小盒。给定其外部记录，中心磁化相对只在盒内保留 (5) 的磁化至多相差 $C s^{-\beta}$，由实场下正负边界差和单臂界。若处在下文的双壁图中，取 $s$ 与到壁距离的小固定倍数中较小者，最后一层直接用 $u_n\le Cn^\beta$。只留盒内的白噪部分时，磁化关于 $Z$ 翻号为奇，欧氏 Lipschitz 常数由二点平方泡积分上盖于常数，因为 $4\beta<3$。用高斯集中得每个有限阶矩有界，这也适用于噪声项乘 $[0,1]$ 内的系数。再加确定场一项，磁化改变量至多
$$
          C\lambda\int_{|w|\lesssim s} K(w)\,dw
                              \le C\lambda s^{3-2\beta} .
$$
在格上近对角一格使用 $C n^{2\beta}$。便得 (2) 第一行。双壁图上得到
$$
         \|E_{H,\mathrm{wall}}[u_n\sigma_i]\|_p
                    \le C_p\big(\lambda^\zeta+\delta_i^{-\beta}\big),\tag{7}
$$
$\delta_i$ 为距较近壁的物理距离，截在 $1/n$ 与一之间。这条估计允许壁上任意固定图样，常数不依赖壁的相互距离。

## 一道偏置为正的环带

取紧含于正偏置区的一道立方环带，内外半径为 $\rho,4\rho$，其中 $\rho$ 与 $r$ 可比，固定比例常数可依赖待证的幂。壁上按全正、全负给值。记 $J(H)$ 为两个同号配分的积除以两个异号配分的积的对数，不除四。对任意实场，由上游的双壁比较有 $0\le J(H)\le C$，仅用固定宽度比。

先去掉 (5) 中的白噪声项，得到 $H^0$。设 $s_0=A\lambda^{-1/(3-\alpha)}$，$A$ 固定且足够大。取 $m=\lfloor n s_0\rfloor$，则
$$
   \inf_i H_i^0\,m^3g_m\ \gtrsim\ c_0\lambda s_0^3 g_m/g_n
                         \ \gtrsim\ c_0\lambda s_0^{3-\alpha}.
$$
故可用 [质量隙 (7)](../../20261211-tangent-uniqueness/entropy/mass.md) 的条件，得到 $J(H^0)\lesssim s_0/\rho$。若要求内半径为 $m$ 的整数倍，可取相邻的略小整数倍构成一道更小的等比环带并将两端扩大固定比例作为余量。以下只需存在足够多这样互不相交的环带。场只在环带内计算，端壁场自行抵消。

沿 $H^\tau_i=H_i^0+\sqrt\tau\,u_n n^{-3/2} Z_i$ 作高斯插值。写 $\mu_i^{ab}=E_{H^\tau,ab}[u_n\sigma_i]$，$a,b$ 为两壁符号。自旋平方恒一使二阶导数中的四份常数抵消，得到
$$
  \partial_\tau E J(H^\tau)
   =-\frac1{2n^3}\sum_i E\!\left[
        (\mu_i^{++})^2+(\mu_i^{--})^2
            -(\mu_i^{+-})^2-(\mu_i^{-+})^2\right].                 \tag{8}
$$
每枚站点总有一道壁距它至少 $c\rho$。把方括号按**只改变这道较远壁**分成两个平方差。两份磁化的差至多 $C\rho^{-\beta}$，由同一实场上正负边界差。靠近另一道固定壁时也成立，先将该固定壁移成场，再撤场、补回缺站，以整格零场通往半径 $c\rho$ 的接线臂上盖。平方差里的和用 (7)。$\beta<1$ 使
$n^{-3}\sum_i\delta_i^{-\beta}\lesssim \rho^{3-\beta}$，于是
$$
 \boxed{\quad E J(H)\le C\big[
      \lambda^{-1/(3-\alpha)}\rho^{-1}
                +\rho^{3-2\beta}+\lambda^\zeta\rho^{3-\beta}\big]
                   \le C'\lambda^{-\eta}\quad}                     \tag{9}
$$
对某个 $\eta>0$。第一项由 (1) 的右不等式，第三项用 $q(3-\beta)>\zeta$，这从 (1) 和 $\zeta<1/3$ 得出。这个证明只对两壁对数交叉比作插值，避免各个配分的白噪声自能。

## 乘积和空间尾

对 $x\in U$ 及 $|x-y|_\infty\ge r$，在 $x$ 周围半径小于 $r/2$ 以内安放任意固定枚数 $k$ 的上述同心环带，各内半径与 $r$ 可比，比较常数可依赖 $k$。最内、最外墙距相应目标站点有至少 $c_k r$ 的余量。对固定实场，原格按面切开的 [振幅乘积 (10)](../../20261211-tangent-uniqueness/box/mismatch.md) 将两端记录的相对密度误差上盖于 $C_k\prod J_i$。两环带间的额外转移只缩小振幅。每个 $J_i$ 仅用本环带内部的噪声，互相独立。对两目标磁化先分别条件到对应端面，条件均值的振幅由实场下单臂上盖于 $C_k r^{-\beta}$，故
$$
                    E C_\lambda(x,y)
                       \le C_k r^{-2\beta}\lambda^{-k\eta}.       \tag{10}
$$
可对 $k$ 任意增大，(9) 的 $\eta$ 不随 $k$ 改变。这里允许另加任意远方的实场，不要求余下空间也有正偏置。由 (6) 的 $C r^{-2\beta}$ 上盖，(10) 对固定 $p$ 次范数仍给任意幂衰减。

需要避免将 (10) 的常数直接积分到无穷远。取固定充分大 $B$。对 $d=|y-x|_\infty\ge C_M(1+\lambda)^B$，有
$$
                     E C_\lambda(x,y)\le C_M d^{-M}              \tag{11}
$$
对任意固定 $M$，常数与 $\lambda$ 无关。为核对此点，按 [错配稿 (4)–(9)](../../20261211-tangent-uniqueness/box/mismatch.md) 在两端间用物理宽度一的自然小盒。每盒局部输入密度的二次范数至多 $\exp(C\lambda^2)$。该稿 (4) 的上盖故可写成 $C\exp(C\lambda^2-c\epsilon^{-a})$，$a>0$ 固定。按该稿 (5) 在每一固定比例环带取 $\epsilon=(c_k d)^{-\delta/2}$，$\delta>0$ 固定。取 $B>4/(a\delta)$，则在 $d\ge C_k(1+\lambda)^B$ 时负项吸收平移代价。信号本身确定，故各盒直接使用噪声期望。余下 (9) 的单段负幂及 (10) 的独立段乘积照用，需要任意多少段只影响 $C_k$。两端照上段用振幅，即得 (11)。需要吸收的系数 $C_k$ 可放进阈值，或在阈值与 $C_k$ 倍之间沿用 (10)。这个尾估计只要求 $x$ 周围直到 $y$ 距离的一个固定小倍数有完整测量，故在同心大盒内对固定 $x$ 和所有 $y$ 一致适用。取有限次范数也仍有任意幂。

先将 (10) 积分到上述多项式阈值，再用 (11) 支付其外，得到 (2) 第二行。第一行对任意 $y$ 使用一般磁化估计。第三行在近区只用 (6) 的可积上盖。由 $1-q(4-2\beta)<0$、$\zeta-q(3-2\beta)<0$，用 Cauchy 即得 (3)。

## 噪声引起的磁化波动

固定有限盒中，沿噪声的磁化导数为 $C_\lambda(f,\cdot)$。由 Gaussian Poincaré，
$$
          \operatorname{Var}_W(m_\lambda(f))
                     \le E\int |C_\lambda(f,y)|^2dy .
$$
可先在格上使用。$|C_\lambda(f,y)|\le K*|f|(y)\le C_f$，余下的一次积分用 (2) 的 $j=0$，得右侧至多 $C_f r^{3-2\beta}$。对一般有限盒取极限时，远尾由 (11) 控制。于是 (4) 成立。这里只消去波动，强偏置下的均值本身可增长。
