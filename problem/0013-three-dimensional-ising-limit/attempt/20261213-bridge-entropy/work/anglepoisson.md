# 复磁热波的长度补偿与无权的严格平均差

## 1　结果

采用[高角能量单向式](anglestop.md)及其候选输入。每一条实际磁切线 $X$ 上，记
$$
 v_x=J e^{-M^2/(2x)},\quad Z(x)=\|v_x\|^2,\quad
 q(x)=\partial_{\log x}\log Z(x),\quad
 e(x)=\frac{\langle v_x,(M^2/x+x\Lambda^2)v_x\rangle}{Z(x)} .
$$
$x>0$。由[高角稿 (6)](clocksolve.md)，$1+e(x)$ 是实际二次时钟扣掉 $2n$ 后的试波能量平均极限。采用对数质量平方 $s=\log x$，向正方向走入紫外。

可以同时消去前稿中的比较参数与整段重权。令
$$
        k(l)=\frac{2}{\pi\sqrt{e^l-1}},\qquad
        \int_0^\infty k(l)\,dl=2.
$$
则
$$
 \boxed{\qquad
       e(x)+\mathcal D_X(x)
         =\int_0^\infty k(l)\,q(xe^l)\,dl,\qquad
       \mathcal D_X(x)\ge0 .
 \qquad}                                                           \tag{1}
$$
新处在于右边是对数导数的**线性**平均。$\mathcal D_X(x)$ 恰为复磁热波方向变化的平方积分，见 (5)。在任一单档取等，则 $X$ 为固定切线。因此每一条非固定切线在每一个 $x>0$ 都有严格正差。

特别地，任何支在非固定集上的伸缩不变概率 $\pi$ 下都有
$$
       \int (1+e_X(1))\,d\pi(X)
                   <1+2\int q_X(1)\,d\pi(X).
$$
若 $\pi$ 遍历，右边就是该遍历分支的真正磁维数的两倍，左边没有再按磁场强度加权。这个严格方向本身没有排除该分支存在。

## 2　为什么补偿正指数仍然可用

固定 $x$，置 $a=1/(2x)$，$\tau=1/(4a)=x/2$，辅助参数 $\delta>0$ 任意。沿用[前稿 (2)–(5)](anglestop.md)的 $D_a(T)$。在右半平面定义
$$
    \Psi(z)=v_x-\tau z\int_0^\infty
               e^{-\tau z(T-\Lambda^2)}D_a(T)\,dT .
$$
$D_a(T)$ 支于 $\Lambda^2\le T$，所以这是收缩乘子作用的绝对可积向量。由前稿的指数尾，还有跨过虚轴一小段的全纯延拓。下式是向量等式，
$$
 \boxed{\quad
   e^{-\tau z\Lambda^2}\Psi(z)
       =(1+z)^{-\delta} J\exp\!\left(-\frac{aM^2}{1+z}\right)
                \quad (\Re z\ge0).
 \quad}                                                            \tag{2}
$$
确实，对正实 $z$，按 $D_a=JG_a-(1-P_T)v_x$，其中 $P_T=\mathbf1_{\{\Lambda^2\le T\}}$，右侧由前稿 (3) 的证明取 $b=a/(1+z)$ 得
$$
                 v_x-\tau z\int_0^\infty e^{-\tau z T}JG_a(T)\,dT.
$$
而 $\tau z\int_0^\infty e^{-\tau zT}(1-P_T)v_x\,dT=(1-e^{-\tau z\Lambda^2})v_x$，两式相减即得。再用向量解析延拓和虚轴上的强连续性。由此才可以把 $\Psi$ 读成对复热波作 $e^{+\tau z\Lambda^2}$ 补偿。

设
$$
                     U(z)=\log\frac{\|\Psi(z)\|^2}{Z(x)} .
$$
由积分定义，$\|\Psi(z)\|\le C_x(1+|z|)$。由 (2) 中左侧收缩及 $0<\Re(1/(1+z))\le1$，$\|\Psi(z)\|\ge |1+z|^{-\delta}\sqrt{Z(x)}$。因此无零点，$|U(z)|\le C_x(1+\log(1+|z|))$。在虚轴上补偿为酉，故
$$
   U(iu)=\log Z(x(1+u^2))-\log Z(x)-\delta\log(1+u^2).
                                                                    \tag{3}
$$
由前稿 (5)，
$$
   \Psi'(0)=-\tau\int_0^\infty D_a(T)dT
            =\tfrac12(M^2/x+x\Lambda^2-2\delta)v_x,\qquad
   \partial_{\Re z}U(0)=e(x)-2\delta .                            \tag{4}
$$

## 3　对数 Poisson 公式

设 $\Pi_z$ 为投向 $\mathbb C\Psi(z)$ 的正交投影。则 (1) 中的差精确为
$$
 \boxed{\quad
     \mathcal D_X(x)=\frac4\pi\int_{\Re z>0}
        \frac{\Re z}{|z|^2}\,
        \frac{\|(1-\Pi_z)\Psi'(z)\|^2}{\|\Psi(z)\|^2}\,d^2z .
 \quad}                                                            \tag{5}
$$
辅助参数 $\delta$ 对该式无影响，改变它只给 (2) 中的向量乘无零点解析标量。

证明。由复微分，
$\Delta U=4\|(1-\Pi_z)\Psi'(z)\|^2/\|\Psi(z)\|^2$。
以右半圆盘为域对正实点 $t$ 作 Green 公式，半径送无穷。圆弧的调和测度为 $O_t(1/R)$，其上的函数为对数增长，直径用半平面 Poisson 核控制。Green 核单调趋于
$$
            G(t,z)=\frac1{2\pi}\log\left|\frac{t+\bar z}{t-z}\right| .
$$
因而
$$
       U(t)=\frac1\pi\int_{\mathbb R}\frac{tU(iu)}{t^2+u^2}\,du
                    -\int_{\Re z>0}G(t,z)\Delta U(z)\,d^2z .
$$
除以 $t$，令 $t\downarrow0$。(3) 在零附近为 $O(u^2)$，大端为对数增长，故边界项可支配。Green 项先由 Fatou 得 $\Re z\,\Delta U(z)/|z|^2$ 可积。$|z|\ge2t$ 时，$G(t,z)/t$ 受 $C\Re z/|z|^2$ 控制。$|z|<2t$ 时，$\Delta U$ 在原点附近有界，缩放 $z=tw$ 后这部分为 $O(t)$。故可取极限，得
$$
    e(x)-2\delta
       =\frac1\pi\int_{\mathbb R} U(iu)\frac{du}{u^2}
                                            -\mathcal D_X(x).
$$
将 (3) 写成从零到 $\log(1+u^2)$ 的 $q(xe^l)-\delta$ 积分。因 $q$ 有界，Fubini 合法，积分尾权恰为 $k(l)$。参数 $\delta$ 两边相消，证得 (1)。

## 4　一处零差

若 $\mathcal D_X(x)=0$，由连续性 $(1-\Pi_z)\Psi'(z)$ 在整个右半平面都为零。局部取一个非零线性坐标作分母，其它各坐标除以该坐标的复导数皆为零。在连通域上延拓可知所有 $\Psi(z)$ 都与 $v_x$ 共线。由 (2)，对 $0<b\le a$ 存在正标量 $c(b)$ 使
$$
             JF_b=c(b)\exp[-(1/(4b)-1/(4a))\Lambda^2]\,JF_a,
                     \qquad F_b=e^{-bM^2}.
$$
正号由与 $JF_a$ 配对可知。由高斯波解析性可微分。故存在实函数 $A(b)$ 使
$$
         \Lambda^2 JF_b=A(b)JF_b-4b^2 M^2 JF_b,\qquad 0<b<a .
$$
记 $H(t)=\int e^{-tm^2}d\rho_X(m)$。与 $JF_c$ 配对并对称化，得
$$
     \frac{A(b)-A(c)}{b-c}
                    =-4(b+c)H'(b+c)/H(b+c).
$$
每个割线斜率只依赖中点。因此 $A'''=0$，可固定中点用对称差商的二阶项读出。故 $-tH'(t)/H(t)$ 在 $(0,2a)$ 上仿射，实解析性把这一结论推到 $(0,\infty)$。磁滑动给此函数全轴有界，因而它恒等于某个 $\eta>0$。此时 $q\equiv\eta$，且在取等的 $x$ 上由 (1) 有 $e(x)=2\eta$。在[前稿 (1)](anglestop.md)以 $\delta=\eta$ 代入，得 $L_\eta(x)=0$，故整场固定。反向在固定切线由 $d_X=0$ 和 $q$ 常数立得。

## 5　沿真实轨道积分

置
$$
    B(s)=\int_0^\infty k(l)\,
         \big(\log Z(e^{s+l})-\log Z(e^s)\big)\,dl .
$$
这是全轨道一致有界的二点量，因 $q$ 有界且 $k$ 有一阶矩。由 (1)，任意 $s_0<s_1$ 都有
$$
 \boxed{\quad
 \int_{s_0}^{s_1} (e(\exp s)-2q(e^s))\,ds
   = B(s_1)-B(s_0)-\int_{s_0}^{s_1}\mathcal D_X(e^s)\,ds .
 \quad}                                                            \tag{6}
$$
不再需要按段选择磁指数。换单位 $e^{-s/2}$ 后这些无量纲函数正是在当前切线上的同一读数，见[整数半径稿第 4 节](clockray.md)。可测性也可用[高角稿 (6)](clocksolve.md)的有界段积分和真面二次型读数取得，先用局部平均再由 $e$ 连续缩点。具体地，高角波可在单磁空间以正高度磁波的有理组合按普通范数逼近，内积都由二点给出，取首个达到精度的组合。闭型值再用时钟半群的有界差商递增取极限。由 (1) 及 $q$ 上盖，$e,\mathcal D$ 有界。

于是对伸缩不变概率积分即得第 1 节的严格不等式。若概率遍历，$q$ 的平均由 $\log Z(e^s)$ 的长段斜率给出，且
$\log Z(e^s)= -s/2+\log K_X(e^{-s/2})+O(1)$，故磁维数为 $1/2+\int q\,d\pi$。对于单个非固定周期，(6) 给整周期严格负的能量差。

## 6　只比较两项正能量，允许回归总质量无限

下面直接用真磁点的物理能量代替 $q$。取 $K_X(1)=1$，记
$$
  h(X)=-K_X'(1)=\frac{A[u_{1/2}]}{\|u_{1/2}\|^2},\qquad
  g(X)=1+e_X(1)-h(X).
$$
这里 $u_{1/2}$ 是正半单位高度的磁点预测，$A$ 是物理时间能量。$g$ 的第一项 $1+e_X(1)$ 可用[整数半径稿 (1)](clockray.md)的平方角试波计算。设
$$
   C_X(s)=\log \frac{Z(e^s)}{e^{-s/2}K_X(e^{-s/2})},\qquad
                 W(X)=B(0)+2C_X(0).
$$
$W$ 在紧切线集上有界连续，第一项的连续性由 $k$ 的一阶矩和二点 Laplace 表示得出，第二项用[前稿第 5 节](anglestop.md)的相同连续性。若 $\sigma_t$ 表示长度放大 $e^t$ 并重归一，令 $X_s=\sigma_{-s/2} X$。按单位变换有 $B(s)+2C_X(s)=W(X_s)$，且
$$
             2C_X'(s)=2q(e^s)+1-h(X_s).
$$
因此得到沿原伸缩流的精确等式
$$
 \boxed{\qquad
         g(X)=-\tfrac12\left.\frac{d}{dt}W(\sigma_t X)\right|_{t=0}
                         -\mathcal D_X(1).
 \qquad}                                                           \tag{7}
$$

若 C 失败，取 [02 回归稿 (4)–(7)][return] 的 $\eta,D,A_\pm,\tau_+,m$。保持该稿的端点平衡，不把任意不变无限测度拿来替代。若 $g_-\in L^1(m)$，则 (7) 中导数项连同其系数也有可积的负部。由回归稿 (6)–(7)，它可积且平均为零，故
$$
             g\in L^1(m),\qquad \int g\,dm=-\int\mathcal D_X(1)\,dm<0 .
$$
这里用 $g_+$ 受该导数项的正部控制。

还可以完全免去负部可积性。写 $T=\sigma_1$，$\bar f(X)=\int_0^1 f(\sigma_t X)dt$，对有界读数设
$$
 \begin{aligned}
 \mathcal I_L(f)={}&\int_D
       \sum_{0\le j<\min(\tau_+(X),L)}\bar f(T^jX)\,d\eta(X)\\
      &+\int_{A_-}\sum_{j=1}^L\bar f(T^{-j}X)\,d\eta(X).
 \end{aligned}
$$
各项只有有限测度和有限和。则
$$
             \lim_{L\to\infty}\mathcal I_L(g)
                         =-\int\mathcal D_X(1)\,dm<0                 \tag{8}
$$
允许右侧为 $-\infty$。确实，(7) 导数项的单位积分是 $(W-W\circ T)/2$，在两段和中望远镜。各段由 $\|W\|_\infty$ 控制。回归段末次到达的映射按 [02 第 (5) 式后][return]消去有限回归的端点，余下趋向固定集的两类端点按该稿 (4) 相消，这里只需对两段的端点差支配收敛。对 $\mathcal D$ 则用单调收敛与回归稿 (5)。

故只要由真实时钟和物理运动证明这两项正能量在上述截断内有 $\limsup_L\mathcal I_L(g)\ge0$，就可排除全部反例。没有把整数角极限移到 $L\to\infty$ 之外。式 (7) 给出有界势与严格耗散，但能量差还占了一项，尚未得到这一反向预算。C 仍开放。

[return]: ../../20261211-ising-c4-02-entropy/balance/return.md


## 7　两个相邻尺度内的统一刚性

(5) 还能把磁二点逼近纯幂的结论与内部算子的连续性分开。记
$$
  V_X(x)=\|(H_x-e(x))v_x\|^2/Z(x),\qquad H_x=M^2/x+x\Lambda^2 .
$$
存在统一 $C<\infty$ 使每一实际切线满足
$$
        \boxed{\qquad
                  \sup_{2\le r\le4} V_X(rx)
                         \le C\mathcal D_X(x).
        \qquad}                                                     \tag{9}
$$
右端是当前一档的损失，左端是更短距离上的全振子方差。

取 $\delta=1$。先有 $\|\Psi(z)\|\le C(1+|z|)\sqrt{Z(x)}$，常数与切线和 $x$ 无关。事实上[前稿 (1)–(2)](anglestop.md)的 $e\ge0$ 和滑动上盖给 $R(2a)\le C Z(x)/x$。前稿 (3) 以 $2a,a$ 代入，$\tau$ 在该式中的值是 $x/4$，故
$$
   \int_0^\infty\|D_a(T)\|\,dT
                         \le C x^{-1/2}\sqrt{R(2a)}
                         \le C x^{-1}\sqrt{Z(x)} .
$$
第一项用指数乘子与 Cauchy，第二项用该稿 (3) 后的指数尾即可。这给上述统一上盖。

在 $z=r-1$ 周围取半径 $1/4$ 的圆盘。在其中 (5) 的权有统一正下界。外积 $\Psi\wedge\Psi'$ 全纯，平方范数为 $\|\Psi\|^2\|(1-\Pi_z)\Psi'\|^2$。由次平均与上盖，
$$
       \|\Psi(r-1)\wedge\Psi'(r-1)\|^2
                       \le C Z(x)^2\mathcal D_X(x).
$$
由 (2) 的下盖，$\|\Psi(r-1)\|\ge\sqrt{Z(x)}/4$。将 $\Psi'(r-1)$ 减去平行投影后再作用收缩 $e^{-\tau(r-1)\Lambda^2}$。由 (2) 及其导数，
$$
    e^{-\tau(r-1)\Lambda^2}\Psi'(r-1)
                 =\frac1{2r^2}(H_{rx}-2)v_{rx},
        \qquad e^{-\tau(r-1)\Lambda^2}\Psi(r-1)=r^{-1}v_{rx}.
$$
故 $(H_{rx}-2)v_{rx}$ 到直线 $\mathbb C v_{rx}$ 的距离平方至多 $C Z(x)\mathcal D_X(x)$。用 $Z(rx)\ge Z(x)$ 即得 (9)。

**推论。** 设 $\mathcal D_{X_i}(1)\to0$。则这列单位切线的任何磁二点极限都是纯幂。确实，取二点收敛的子列，以 $H_i(t)$ 记第 4 节的质量热积分。它和各阶导数在正紧段上一致趋于极限 $H$ 和相应导数，由质量的 Laplace 表示与滑动界。令
$$
          A_i(b)=2b\,e_{X_i}(1/(2b)),\qquad 1/8<b<1/4 .
$$
由 (1) 有共同上盖。按 (9)，第 4 节的双槽对称式现在给出
$$
  [A_i(b)-A_i(c)]H_i(b+c)
       +4(b^2-c^2)H_i'(b+c)=O(\sqrt{\mathcal D_{X_i}(1)}).
$$
固定一个内点 $c$，再取子列使 $A_i(c)$ 收敛。上式和 $H>0$ 决定整个区间的极限函数 $A$，且它为实解析。对所有 $b,c$ 传极限，第 4 节的割线论证给出 $H(t)=C t^{-\eta}$。这里不需要让任一 $H_x$ 算子随磁切线收敛。由此，在任一不含纯幂二点的紧切线集上，(5) 有共同严格正下界。没有由此断定二点已为纯幂的非固定分支也享有这样的统一下界。

