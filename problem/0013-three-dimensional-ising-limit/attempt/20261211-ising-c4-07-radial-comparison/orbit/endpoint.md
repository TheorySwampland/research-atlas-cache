# 等反横动量的完整低质量端点

Lacia，ising-c4-07。以 [02 单切线完整向量 (2)](../../20261211-ising-c4-02-entropy/balance/vector.md)、[本端真应力和其余输出](../metric/output.md)、[标量单纤维 (3)](contact.md) 及其上游为候选前提。下文 $M$ 是内部质量，$L$ 是静止标架的自旋生成元，$P_j$ 为其整数谱投影。$M,L$ 强对易。横反射记为 $\mathfrak r$。仅在翻号偶内部空间且 $M>0$ 工作，[零质量排除](../massless/README.md)成立时已是所需的全部非真空部分。对单切线 $X$ 记
$$
 \begin{gathered}
             F(q,r)=\nu_X(q)Z_{r,X},\qquad
   c=J_t1+J_\ell1/2,\quad z=iM,\quad R(v)=(v-z)/(v+z),\\
               \mathscr R(v)=R(v)^L\mathfrak r .
 \end{gathered}
$$
$J_t,J_w,J_\ell$ 是[质量波稿](fiber.md)的单纤维等距标签，以各自的真实质量谱作测度。$c$ 只在有界质量段上使用。结论不需要 $X$ 有伸缩律。

## 结论

令 $\widetilde t_q$ 由 $P_{\pm2}J_t1$ 各乘 $(q/(q\mp z))^2$ 后相加。则对 $q>0$，
$$
  \boxed{\qquad
         \left\|\frac{L}{M}
                 \left(F(q,-q)+\tfrac14\widetilde t_q\right)\right\|
                                      \le C q^{-1/2}.
        \qquad}                                                     \tag{1}
$$
此式**只用完整换轴等式**及质量波上盖。对自旋零另用双槽 Ward、软界和硬界，得到任意 $0<\epsilon<\min(1/2,2\alpha-1)$ 及 $0<\delta\le q$ 上
$$
  \boxed{\qquad
           \left\|\mathbf1_{0<M\le\delta}
                      \left(F(q,-q)+\tfrac14 c\right)\right\|
                \le C_\epsilon\sqrt{\delta}\,(\delta/q)^\epsilon .
       \qquad}                                                      \tag{2}
$$
这两项对 $X$ 一致，均在全部重数的二次范数中，无需动量磨光。取任意光滑紧支 $\chi$ 在零点附近为一，对 $0<s<1/2+\epsilon$ 还得到
$$
   \left\|M^{-s}
       \left(F(q,-q)+\tfrac14\chi(M/q)c\right)\right\|
                   \le C_{s,\chi,\epsilon}q^{1/2-s}.               \tag{3}
$$
确实小质量端按二幂段用 (2)，大质量端用[质量波 (7)](fiber.md)和质量测度的线性增长。$q<0$ 时用横反射。

## 全部非零自旋

由上述完整向量式，
$$
  F(q,r)=\frac{q^2}{r^2}\mathscr R(q+r)F(r,q)+q^2\mathcal E(q,r).
$$
$\mathcal E$ 是真剪切波，$P_2$ 方向上相对于 $P_2J_t$ 的系数为
$$
             \frac{v z}{(v+z)^2(q-z)(r+z)},\qquad v=q+r ,
$$
$P_{-2}$ 将 $z$ 换为 $-z$。先取 $M$ 正紧带及有界自旋截断。在 $r=-q$ 处，
$$
 \mathcal E=0,\qquad
 \mathscr R'(0)\mathscr R(0)^{-1}=-2L/z,\qquad
          q^2\partial_r\mathcal E(q,-q)
                                =-\frac{2L}{z}\frac{\widetilde t_q}{4}.
$$
最后一式在正行直接为 $-q^2/[z(q-z)^2]$。另一方面 $F(q,-q)$ 范数为 $O(\sqrt q)$，$r$ 在 $-q$ 附近时
$$
   \|\partial_r F(q,r)\|\le 2\|\partial_r v_r\|,\qquad
   \|\partial_r F(r,q)\|\le \|\Lambda Z_q\|\le Cq^{-1/2}.
$$
第二项是第一自变量求导，使用交换测度二阶矩控制一阶绝对矩及强收敛，$\Lambda=\sqrt\kappa$。第一项也为 $O(q^{-1/2})$。故对完整向量式求导，将 $\mathscr R'$ 项和显式 $\partial_r\mathcal E$ 放在同一边得 (1)。穷尽质量带和自旋截断用谱单调收敛，避免在 $M=0$ 直接对酉求导。于是
$$
   \left\|\mathbf1_{M\le\delta}(1-P_0)
                      \left(F(q,-q)+\tfrac14 c\right)\right\|
              \le C\left(\delta q^{-1/2}+\delta^{3/2}/q\right).    \tag{4}
$$
第二项来自 $\widetilde t_q-J_t1$ 的系数在该段由 $C M/q$ 上盖。

## 自旋零的向量硬界

取 $I=[1/2,1]$，允许稍大的正紧片。令 $\psi$ 为支在稍大正紧片内且在 $I$ 上为一的光滑函数。对 $x$ 限于任一预定正紧段取紧支测试 $\varphi$，$Q\ge1$。由[标量稿](contact.md)的同一硬界，在自旋零有
$$
 \left\|\psi(M)\int\varphi(x) P_0
                \left(F(Qx,-Qx)+\tfrac14 c\right)\,dx\right\|
              \le C_{\epsilon_0} Q^{-\epsilon_0}\|\varphi\|_{C^m},
   \quad 0<\epsilon_0<\min(1/2,2\alpha-1).                         \tag{5}
$$
这里特意保留全部自旋零重数。说明与只读真实标量的差别。

在直积分 $\int^\oplus\mathcal H_{X_t}\,dt$ 上用 $\zeta(t)\Omega_{X_t}$ 作真空截面，$\zeta\in C_c^\infty(\mathbb R)$ 实且 $\|\zeta\|_2=1$，$X_t=\sigma_t X$。任意重数行的色散用 [02 平滑截面](../../20261211-ising-c4-02-entropy/balance/angular.md#有限中心截面上的因果限制)，与[本端任意自旋](../global/angle.md)相同。选同一份[双槽分裂](../metric/output.md#直接取任意输出)，所有重数方向的实际共同振幅均适用。按 $P_0$ 读取的物理共同值在正质量紧带为
$$
    P_0\big(\zeta\,r^2 F(q,r)\big)
            +\tfrac1{16}[3(q^2+r^2)+4qr-M^2]\,
                                    (\zeta J_\ell1).               \tag{6}
$$
确实逐行的第一项已满足换轴式，反射可在重数空间作用。各槽减项之差于是为联合多项式。软界的零、一次项由第一及第二 Ward 给出，恰为已写的第二项，余下 $q^2r^2$ 倍多项式由硬界排除。反射奇的标量行没有第二项。在此推导中 $\zeta$ 及其伸缩导数仅用于证明色散的光滑限制，允许常数依赖 $\zeta$。

对 (6) 的**硬界估计本身**，与[标量稿 (3)](contact.md)相同，在测试前就对有界能量输出取向量范数。现在直接在每个 $t$ 的能带付 $C Q^{2-\epsilon_0}\|\varphi\|_{C^m}|\zeta(t)|$，再对 $dt$ 取二次范数。任意自旋零输出测试作共同静止标架平均时不转动内部向量，平面反射不是补坐标所需的连续转动。可在正质量开轨道的 $dM$ 表示中用任意自旋零重数测试，先取光滑有限和再取二次范数闭包。输出向量无需质量导数，理由仍是将外部光滑系数单独按输出 $p$ 作 Fourier 级数。由此上盖仅依赖 $\|\zeta\|_2$。同样取 $v$ 紧窗，置 $q=Qx,r=v-Qx$，除以 $Q^2x^2$，按[标量稿 (4)](contact.md)前的估计去掉 $v$。多项式项得到 $\zeta J_\ell1/8=\zeta P_0 c/4$。故 (5) 对左端乘 $\zeta$ 后的直积分范数成立。由单纤维换元和 $\psi$ 的连续性，被积范数对 $t$ 连续。令 $|\zeta|^2$ 趋于零点的近似单位，证明 (5)。

## 去掉动量测试

这里只用实 $x$ 接近一时的 (5)。给定 $x,y$ 在一附近的固定小区间，考虑向量
$$
               W_Q(x,y)=\psi(M)P_0 F(Qx,-Qy).
$$
对固定实 $x$，它在 $y$ 的固定复邻域全纯，范数 $O(\sqrt Q)$。事实上
$$
     F(Qx,-Qy)=\nu(Qx)Z-\nu(Qx)v_{-Qy},
$$
零长度部分由 $\nu$ 消去，且 $v_{-Qy}$ 的有理质量波按线性谱上盖在该邻域有同一范数界。由完整换轴式
$$
    W_Q(x,y)=\frac{x^2}{y^2}\psi(M)P_0\mathfrak r F(-Qy,Qx)
$$
对固定实 $y$ 也有关于 $x$ 的全纯性和同样的上盖。无须假定 $\nu$ 对复动量有界。

将两个实小区间线性换成 $[-1,1]$。二元 Chebyshev 级数的 $(k,l)$ 系数范数至多 $C\sqrt Q\,e^{-c\max(k,l)}$。确实固定一实变量，以另一变量取余弦参数并在小条带内移线，分别给两种指数。级数绝对一致收敛，在一个固定更小复邻域也如此。对角线上
$$
       H_Q(x)=\psi(M)P_0\left(F(Qx,-Qx)+c/4\right)
$$
因此有次数 $2n$ 的多项式逼近，误差在任意固定阶导数范数下至多 $C_m\sqrt Q\,e^{-c' n}$。这里 $c'$ 为常数，$c/4$ 仍指真空波。

对 $x=1$ 处的值，在该小区间内部取一枚支撑固定、复现 $2n$ 次多项式值的光滑测试 $\varphi_n$，$\|\varphi_n\|_{C^m}\le C_m(1+n)^{C_m}$。例如在 $[1-d,1+d]$ 用次数 $\le 2n$ 的 Legendre 正交投影在中心的核，再对正半径 $d$ 的一个内部紧段作光滑概率平均。每个半径的核在区间内及其固定阶导数均有多项式上盖，由 Legendre 上界和多项式 Markov 不等式得出。微分移动端点时只引入同类端点导数和半径窗的导数，故平均后光滑且仍有上述界。固定阶导数取值也可复现，只需对核的输出端求导。

取 $n$ 为充分大常数乘 $\log(2+Q)$，以 $\varphi_n$ 代入 (5)，吸收所有对数损失即得
$$
              \|H_Q(1)\|\le C_\epsilon Q^{-\epsilon},
                           \qquad 0<\epsilon<\epsilon_0 .          \tag{7}
$$
同一证明给任意固定阶 $x$ 导数。把 $[1/2,1]$ 换到 $[d/2,d]$，由[单切线换元](contact.md#回到每个纤维) 将 $Q$ 取为 $q/d$，右端再乘 $\sqrt d$。对 $d=\delta, \delta/2,\ldots$ 求和，结合 (4) 得 (2)。

本页未给单个 $M$ 的谱密度上盖。尤其 (1) 只在 $q+r=0$ 的截面控制角动量，仍未控制[调和波 (6)](../wave/gram.md)中的软端 $\kappa Z_q$。
