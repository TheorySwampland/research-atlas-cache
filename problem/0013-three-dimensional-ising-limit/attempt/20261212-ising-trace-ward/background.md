# 任意外图样的实源 Ward 和均匀弱场的严格幂余量

Lacia，`ising-trace`。用[格点磁标 (1)–(7)](pin.md)、[局部实源](source.md)和[压强稿](equation.md)及其上游候选。$h_i$ 直接进入指数。基本态及所有格上函数仍在精确临界零场无限自由态确定，不按 $h$ 重选。

## 结论

有共同的 $\epsilon>0$。设 $R$ 为大正实数、$L\ge1$，$f,v$ 为固定光滑实标量和紧支光滑速度。在速度支撑外保持固定正距的缓冲区内也给定 $f$，其它地方的场及边界图样可任意。写 $g_R^2=q_{\lfloor R\rfloor}$，$a_R=R^{-3}/g_R$，在该区域内 $h_i=a_R f(i/(LR))$。有
$$
 \boxed{\quad
 \left|\sum_z
     \left(Dv(z/(LR)):E_h T^\circ(z)
           +a_R\operatorname{div}(fv)(z/(LR)) m_h(z)\right)\right|
                      \le C_{f,v} L^4 R^{-\epsilon}.
 \quad}                                                            \tag{1}
$$
式中 $T^\circ$ 取[接触常数 (1)](coefficient.md)的固定版本，截断只用在证明内。对充分小的均匀实场还有某个 $\epsilon'>0$ 使
$$
 \boxed{\quad
      E_h\Theta^\circ(0)
        =3\big(p(h)-h m(h)\big)
                       +O\big((|h|\,|m(h)|)^{1+\epsilon'}\big).
 \quad}                                                            \tag{2}
$$
$\epsilon,\epsilon'$ 只给出存在性。未据 (2) 交换 $h$ 微分，也未将带场结论认作零场两点小量。

## 一个格盒上的实源微分

先取尺度 $r$ 和支在单位开盒的速度 $u$，在半径 $8r$ 外指定全部自旋，内部以无场为基准，写 $E^\eta$。设 $w$ 是半径八内有一致光滑范数的实窗，令
$$
 Y=a_r\sum_{|x|_\infty<8r}w(x/r)\sigma_x,\quad
 A=\sum_z Du(z/r):T^\circ(z),\qquad
 B=X_r(-\operatorname{div}(wu)).
$$
$A$ 的未截断尾在指定图样下也按同一自旋函数计算。对 $|t|\le2$ 的复 $t$，
$$
        |E^\eta[(A-tB)e^{tY}]|\le C_{u,w}.                          \tag{3}
$$
$B$ 部分用[条件磁矩](source.md)。对每个 $z$ 的 $A$ 部分，在 $z$ 周围另取半径 $2r$ 内盒，将 $Y$ 分成内外。给定内盒外后，[局部实源 (1),(3),(4)](source.md)逐项给未除分母的 $C r^{-3}$ 上盖，内侧源系数只需在 $z$ 附近满足 Lipschitz 条件。外部指数的绝对值由原先 $8r$ 内的条件磁矩支付。求和得 (3)，没有用有符号复场下的条件概率。

该整函数在零的值和一阶导数均为 $O(r^{-\epsilon_0})$。零次用[格点磁标 (1)](pin.md)首式并加上局部截断尾。一阶须算 $E^\eta[AY-B]$。先将 $w$ 乘支在半径二内、在半径 $3/2$ 内为一的光滑窗。用[格点磁标 (7)](pin.md)，外端为指定边界事件除以其概率。剩下的 $Y$ 只读半径 $3r/2$ 外，它的条件一次范数有界，对 $A$ 以同稿 (2) 的固定比例缓冲应用无标公式即可。该公式可直接用原来[守恒 (3)](force.md)在速度区分成固定数目的小片，再[外壳 (3)](shell.md)换端，尾误差由上确界支付。以上条件期望均可先以最近外边界的实际图样作有限条件事件；未截断部分超出该边界时，另付 $O(r^3\ell^{-3-\tau})$ 的一致代价，$\ell$ 为格点磁标稿的截断半径。

故按 (3) 上的 Cauchy 余项，对实 $|t|\le1$，
$$
              |E^\eta_{t a_r w}(A-tB)|
                         \le C_{u,w}(r^{-\epsilon_0}+t^2).          \tag{4}
$$
这里分母以 Jensen 和条件磁矩下盖。实源可以在 $8r$ 外任意，因 (4) 对每份图样一致。


## 分割速度的费用

置 $r=\lfloor R^{1-\delta}\rfloor$，$\delta>0$ 充分小，设 $P=LR/r$。把物理速度 $LR\,v(z/(LR))$ 按格盒中心 $x_b$ 作固定形状光滑分割，在第 $b$ 片写成 $LR\,u_b((z-x_b)/r)$。$u_b$ 支在单位开盒，各固定阶范数一致有界，片数 $O(P^3)$。在该盒用 $w_b(y)=f((x_b+ry)/(LR))$ 及
$$
                       t=a_R/a_r\le C(r/R)^{3-\gamma}.
$$
求导多付一个 $P$，所有分片求和时分割导数精确抵消。因此由 (4)，(1) 左边上盖为
$$
    C P^4\left(r^{-\epsilon_0}+(r/R)^{6-2\gamma}\right)
       \le C L^4\left(R^{4\delta-(1-\delta)\epsilon_0}
                                +R^{-(2-2\gamma)\delta}\right).
$$
取 $4\delta<(1-\delta)\epsilon_0$，即得 (1)。本步只需要任意外端下的零次和一次磁标识别。若只在每个固定次数有无外端的误差估计，不能直接在扩大的支撑上求指数级数。

## 局部平衡的速度

用[压强稿](equation.md)的 $M_R(t)=m(a_R t)/g_R$、$Z_R(t)=R^3 E_{a_Rt}\Theta^\circ/3$，$P_R(t)=R^3p(a_R t)$。取 $A\ge8$，$0<\mu<1/200$，末壳半径 $\ell\asymp\mu R$。比较两份实场，在半径 $AR$ 内差至多 $\theta a_R$，各在中心 $4R$ 内满足[局部实源稿](source.md)的大小和一阶变化上盖。按[压强 (4) 前](equation.md)的证明，可取共同上盖
$$
 \begin{split}
    &\frac{|m_h(z)-m_{\tilde h}(z)|}{g_R}
             +R^3|E_h T^\circ(z)-E_{\tilde h}T^\circ(z)|\\
    &\hspace{6mm}\le C\left(
         \mu^\kappa+\mu^{-3-\tau}R^{-\tau}
                      +\mu^{-3}(A^{-\alpha}+A^3\theta)\right).
 \end{split}                                                       \tag{5}
$$
内场差的磁和标准差至多 $C\theta a_R (AR)^3 g_{AR}\le C A^3\theta$，中心磁化的线段改变量除以 $g_R$ 也至多 $C A^3\theta$。外场差用实场赔率、单站全正臂以及共同磁系数。$\mu R$ 的向下二幂取整只改常数。

取 $L=R^\xi$，$0<\xi<\epsilon/2$，在整格使用缓变紧支源 $h_i=a_R f(i/(LR))$。对每个 $z$ 与常值 $a_R f(z/(LR))$ 比较，$\theta\le C A/L$。取 $A=R^{\xi/10}$，再取 $\mu=R^{-\zeta}$，$0<\zeta$ 充分小，使 $(3+\tau)\zeta<\tau$ 且 $3\zeta<\alpha\xi/10$。由 (5) 误差为统一 $O(R^{-\epsilon_1})$。对相邻 Riemann 格胞内的均匀源参数比较也有同一精度。于是 (1) 除以 $L^3$，有
$$
       \int \left[ Z_R(f)+fM_R(f)-P_R(f)\right]
                             \operatorname{div}v
                        =O(R^{-\epsilon_2}).                        \tag{6}
$$
这里直接用 $P_R'=M_R$ 分部，$\epsilon_2>0$。取 $\operatorname{div}v$ 为两枚互离光滑概率窗之差，可按[单元替换 (2) 后](replace.md)的平移积分选 $v$。令 $f$ 在第一枚附近为 $t$，另一枚附近为零，$t$ 在固定实紧区间。就有
$$
               |Z_R(t)+tM_R(t)-P_R(t)|\le C R^{-\epsilon_2}.
$$
用[压强稿 (6) 后](equation.md)的单位选择，$|h|\,|m(h)|\asymp R^{-3}$，得 (2)，可取 $\epsilon'=\epsilon_2/3$。同样适用于[普通两端加强](repair.md)的迹，因为[压强稿末段](equation.md)的修正差为严格负幂。

## 零场外图样下的分离多点

若只在零场工作，(1) 的前一环节已有直接用途。对 $2n$ 个互离格点 $p_i$，$\|p_i-p_j\|\asymp R$，位于半径 $C R$，可取 $v$ 在各点附近任意指定常速度，外读数 $G$ 离速度盒保持固定正相对距离。将 $v$ 分割为每个点的小盒速度和剩余的无点速度，先给未使用的磁点取分离小盒外的条件磁化，上确界 $C g_R$。由[格点磁标 (1)](pin.md)，
$$
 \begin{split}
   E\left[ G\,\sigma_{\mathbf p}
             \sum_z Dv(z/R):T^{[m]}(z)\right]
       &=\sum_i E\!\left[G\,\sigma_{\mathbf p\setminus p_i}
                   R v(p_i/R)\cdot\nabla_{\rm c}\sigma_{p_i}\right]
                       +O(R^{-\epsilon_0} g_R^{2n}) E|G| .
 \end{split}                                                       \tag{7}
$$
各点盒的母尺度不同但均与 $R$ 固定可比，选公共的充分小截断比例；[磁标](pin.md)中各步均容许该变动。$G$ 在所有小盒外，若有磁点在速度盒外也要求与它分离。该式同样允许速度在磁点附近不恒定，保留其中心值。奇数个点也可用，按实际个数调整磁单位。这里保留局部截断，未将点态多磁式当作未经截断的普通乘积。
