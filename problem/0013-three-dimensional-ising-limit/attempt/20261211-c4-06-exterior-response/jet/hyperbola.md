# 共同热截断的反向实位移分解

Lacia，ising-06。采用 t16w [共同纵坐标 (1)–(4)](../../20261211-conformal-locality/marginal/axis.md)（Git blob `106c8f76`，采用修正后的图阈值）、[移动双磁波 (1)](../../20261211-conformal-locality/shellflux/shift.md)（`3a106386`）、[内段单腿 (1)](../../20261211-conformal-locality/marginal/interior.md)（`4d801c8c`）及其候选上游。下文先隔离一条不依赖模型的积分恒等式，再将应用所需的双磁估计写成一份混合差。后续见[负转移](transfer.md)与[双楔拼合](product.md)。

## 两个非负参数

对于两个非负数 $p,q$，
$$
    \boxed{\qquad
       e^{-p-q}=\frac1\pi\int_{\mathbb R}
                       e^{i(px-q/x)}\frac{dx}{1+x^2}.
     \qquad}                                                        \tag{1}
$$
开上半平面有 $\Im z,\Im(-1/z)>0$，故分子有界。取大半圆，绕开原点的小半圆，两段误差都趋零。唯一留数在 $i$。对一对强对易的非负自伴算子，(1) 也给强积分公式。

以下使用 t16w 的度规 $2du\,dv-dy^2$，平移相位 $au+bv-ky$。在一枚实际切线上取相距正的有界横窗 $I<J$，两磁波 $\Psi=\Psi_\eta$ 在 $u=v=0$ 涂抹并去真空，$\eta\in C_c^\infty(I\times J)$。$E=1+a+b$，$\mathcal E_r$ 用 $E^r$ 作图范数，$\delta=\beta-1/2\in(0,1/4)$。另以 $\mathcal B_r$ 表 $(1+a)^r(1+b)^r$ 的图空间。按共同纵坐标稿修正版，$\Psi\in\mathcal B_{-r_0}$ 于每个 $r_0>\delta$。全空间普通能量图只使用 $\Psi\in\mathcal E_{-r_1}$，$2\delta<r_1<1/2$。用 $a$ 标架上的光面位移将两个横窗沿 $u$ 分别平移，生成元记作 $a_y,a_z$。它们强对易、非负、和为 $a$。例如 $a_y=H^{(a)}_\chi$，其中 $0\le\chi\le1$ 在左窗附近为一、右窗附近为零。把实位移作用在 $\Psi$ 上，就得到实际两点同时位移后的波。两者仍在 $v=0$，故仍类空。

这里 (1) 可以按负阶使用。确实光面位移 $U_y(t)=e^{it a_y}$ 在 $\mathcal E_{\pm r}$ 有 $C_r(1+|t|)^{2r}$ 的算子上盖，$0\le r\le1/2$。在半阶由[点型的保图计算](../../20261211-conformal-locality/shellflux/point.md#剖面保持的域)将两个方向互换得到，保留普通能量即可，负阶取对偶，中间插值。$U_z$ 同理，且
$$
             U_y(s)U_z(t)=e^{ita}U_y(s-t).
$$
上盖只花 $1+|s-t|$ 的 $2r$ 次幂。因此先取 $r=r_1$ 时实轴在两端可积，先在普通空间验式再取 $\mathcal E_{-r_1}$ 图极限。相同证明适用于两轴上单独的波。

## 对数平滑

固定实 Gaussian 概率密度 $q_0(w)$，中心、宽度任取。置
$$
       F(p)=\int q_0(w)e^{-e^w p}dw,\qquad
       \Delta(s,t)=(U_y(s)-1)(U_z(t)-1)\Psi .
$$
对 $\epsilon>0$ 取两次实位移的模长 $s,t>0$，令
$$
 \begin{gathered}
      w=\tfrac12\log(st/\epsilon^2),\qquad
      v=\tfrac12\log(s/t),\\
      k_\epsilon(s,t)=\frac{q_0(w)}{4\pi\cosh v}.
 \end{gathered}
$$
于是
$$
 \boxed{\begin{split}
   &\big(F(\epsilon a)-F(\epsilon a_y)-F(\epsilon a_z)+1\big)\Psi\\
   &\qquad=\sum_{\sigma=\pm1}
      \int_0^\infty\!\!\int_0^\infty
          k_\epsilon(s,t)\Delta(\sigma s,-\sigma t)
                                      \frac{ds}{s}\frac{dt}{t}.
 \end{split}}                                                       \tag{2}
$$
由 (1) 用 $x=\sigma e^v$，$s=\epsilon e^{w+v},t=\epsilon e^{w-v}$，Jacobian 给 $2dw\,dv=d\log s\,d\log t$。$q_0$ 可换为 Gaussian 乘多项式，常数项随总质量改变。保留 $\Delta$ 的两次差是为了能在实轴一端很长、另一端很短时仍取得严格一阶余量。

## 两端时间的去除

取 $\delta<r_0<r<1/2$。存在 $c>0$ 与 $\gamma>0$，使在 (2) 中可以再将核乘
$$
       B_\epsilon(s)B_\epsilon(t),\qquad
       B_\epsilon(s)=\int_{-(1-2c)L}^{(1-2c)L}
                q_1(\log(s/\epsilon)-v)\,dv,\quad
       L=\log(1/\epsilon),
$$
费用为 $O(\epsilon^{1+\gamma})$ 于 $\mathcal B_{-r}$，$0<\epsilon<1/2$。$q_1$ 是固定中心为零的 Gaussian 概率。保留的窗可在任一固定宽的对数复带内使用，离 $\epsilon^{2-c}\le s\le\epsilon^c$ 的部分有任意高阶的 $\epsilon$ 小量，即使再乘 $s+s^{-1}$ 的任一固定次幂并对 $d\log s$ 积分。

给出估计。按 $s,t$ 的对数作单位大小的光滑分割，单格中两个尺度中心的较大值记作 $S$，较小值记作 $T$。对固定光滑核 $\omega$ 支在 $(e^{-2},e^2)^2$，在任一格中有
$$
   \left\|\iint\omega(x,y)\Delta(\sigma Sx,-\sigma Ty)\,dx\,dy
                                             \right\|_{\mathcal B_{-r}}
    \le C_\omega (1+S)^{2r}\min(1,T)^{r-r_0}
                                     \|\Psi\|_{\mathcal B_{-r_0}}.   \tag{3}
$$
允许两个尺度对调。常数只用有限阶半范数。这里先对时间平滑，未要求每一个移位群在较强的双权图上有一致界。

事实上在 $a$ 标架设 $a_y=aW,\ a_z=a(1-W)$，$0\le W\le1$。上式积分即光滑乘子 $m(SaW,Ta(1-W))$，其中
$$
     m(p,q)=\iint\omega(x,y)(e^{i\sigma xp}-1)
                               (e^{-i\sigma yq}-1)\,dx\,dy .
$$
有 $|m|\le C_\omega\min(1,|q|)$、$|\partial_p m|\le C_\omega/(1+|p|)$ 及交换变量的导数界。由[共同纵坐标稿修正版 (3)](../../20261211-conformal-locality/marginal/axis.md#全能量图)所用的[乘子型 (3)–(4)](../../20261211-conformal-locality/midpoint/arc.md#乘子的图估计)，$\mathcal G(W)\le C\min(W,1-W)$。把实虚部各自归一到模小于一，得到
$$
   \mathcal G(m)\le C_\omega
     \left(\frac{(Sa)^2 W}{1+(SaW)^2}
        +\frac{(Ta)^2 (1-W)}{1+(Ta(1-W))^2}\right)
                          \le C_\omega(S+T)a .
$$
此处 $\mathcal G(m)$ 指两部分之和。在每个正 $a$ 纤维做该稿的平方分割，给 $\|\sqrt b\,m u\|\le C_\omega(\|\sqrt b\,u\|+\sqrt S\|u\|)$。在 $a=0$ 处乘子为零。因此按 $a$ 积分并插值对偶，算子在 $\mathcal B_{-r}$ 上有 $C_\omega(1+S)^r$ 上盖。从普通空间到 $\mathcal B_{-r}$ 还有 $C_\omega\min(1,T)^r$ 上盖，因为 $(1+a)^{-r}$ 可吸收 $\min(1,Ta)$。插值得 (3)，放宽了 $1+S$ 的幂。这里先在普通空间验证谱式，后在双权和普通负阶中由共同能带逼近，所得分布相同。

每个对数小格还须乘核及截断，其所需半范数至多为 $C e^{-c_1 w^2-|v|}$，这里 $w,v$ 取格中心，$c_1>0$ 可略减。尾部求和等同于下面的积分上盖，$q_0$ 可换稍宽的 Gaussian。在 $|w|>cL/2$ 的部分用粗群上盖及 Gaussian，费用任意幂小。其余部分若 $|v|<(1-4c)L$，两个窗各与一相差任意幂小。尾部用 $(\cosh v)^{-1}\le2 e^{-|v|}$ 和 (3)。记 $\lambda=r-r_0>0$，积分至多
$$
   C\iint_{|v|\ge(1-4c)L}
        q_0(w)e^{-|v|}(1+\epsilon e^{w+|v|})^{2r}
                           (\epsilon e^{w-|v|})^\lambda\,dv\,dw
                 \le C\epsilon^{1+2\lambda-4c(1+\lambda)}
$$
因为 $1+\lambda-2r>0$。取 $c$ 充分小。对数复带的尾界由 Gaussian 的模直接得到。

## 横质心在内段

在 $b$ 标架，$Y=i\partial_k$。固定 $K\Subset(\sup I,\inf J)$，$0<b_0<R$，令 $\xi$ 支在 $b_0\le b\le R,\ Y\in K$。取实光滑紧支 $g$，支撑避开两枚端点窗，$H_g=bG_g$。该算子在所取 $b$ 带保持 $\mathcal E_r$，成本与 $\epsilon$ 无关。由[一次端点消去 (1)](../../20261211-conformal-locality/marginal/interior.md#结论)，$D_y g=D_z g=0$，有
$$
      |\langle H_g\xi,(F(\epsilon a_i)-1)\Psi\rangle|
          \le C\epsilon^{1+\eta}\|\xi\|_r ,
         \qquad i=y,z,\quad
         0<\eta<\min(r-\delta,(3-4\beta)/10).                       \tag{4}
$$
常数项为零，实热时大于一的尾由群的 Poisson 平均与 Gaussian 支付。故 $\langle H_g\xi,F(\epsilon a)\Psi\rangle$ 剩下的只是真实反向位移上的混合差。此分解不要求先知道 $H_g$ 与任一 $a_i$ 对易。
