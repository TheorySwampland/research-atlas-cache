# 放大样本上的混合型与一次变分

采用[任意多次读数](multiple.md)、[转动链式法则](../commutator/power.md)、[二次角矩](second.md)和 [06 的位置投影](../../20261211-c4-06-exterior-response/scalar/projection.md)及其候选输入。仍取伸缩不变概率。$E=\mathbb R^\times$，取[多次读数 (4)](multiple.md#一个共同的正测度)中任意一条共同子列，$\Pi$ 为非零样本 $\eta$ 的控制测度。置
$$
       c=3D/4,\qquad \beta_1=c\,dx/x^4,\qquad
                 \delta=\beta_1-\int\eta\,d\Pi .
$$
$\delta$ 是非负测度。下文限于实测试。取任意有限组 $g_j\in C_c^\infty(E)$，以及实光滑函数 $\Phi$，$\Phi(0)=0$，每一固定阶导数至多多项式增长。写
$$
    P(\eta)=\Phi(\eta(g_1),\ldots,\eta(g_k)),\qquad
    U_P(\eta,x)=\sum_j\Phi_j(\eta(g_1),\ldots,\eta(g_k))g_j(x),
       \qquad \partial P=U'_P,
$$
撇号对 $x$ 微分。允许在 $\eta=0$ 取值。凡涉及 $\eta$ 和一枚位置 $x$ 的积分均采用
$$
       d\omega(\eta,x)=d\Pi(\eta)\eta(dx)
                            +\delta_{\eta=0}\,\delta(dx).
$$
写 $\|\cdot\|_\omega$ 为相应二次范数。

## 混合上盖

任取 $f\in C_c^\infty(E)$。定义
$$
      b(f,V)=x f' V' - f' V-f V',\qquad
      H_f(x)=xf'(x)-4 x^4\int_x^{\operatorname{sgn}(x)\infty}
                                      f(t)t^{-5}dt .
$$
则
$$
 \boxed{\quad
  \left|\int b(f,U_P)d\omega\right|^2
              \le \|X B_f\|_{\mathcal P}^2\,
                                     \|\partial P\|_\omega^2 .
       \quad}                                                       \tag{1}
$$
若 $\Phi$ 在零附近为零，就不需 $\omega$ 的第二项。记 $\mathcal L$ 为 $L^2(\omega)$ 中只依赖 $x$ 的函数构成的子空间，$\Pi_{\mathcal L}$ 为其投影。还可严格扣除线性部分，
$$
 \boxed{\quad
 \left|\int \big(b(f,U_P)-H_f\,\partial P\big)d\omega\right|^2
   \le \Big(\|X B_f\|_{\mathcal P}^2-\|H_f\|^2_{L^2(\beta_1)}\Big)
                  \|(1-\Pi_{\mathcal L})\partial P\|_\omega^2 .
       \quad}                                                       \tag{2}
$$
第一因子就是 [06 位置投影 (5)](../../20261211-c4-06-exterior-response/scalar/projection.md#余项形式的二阶位置核)的剩余范数平方。式 (2) 不把非线性剖面全部认作线性剖面。它把按样本改变的导数与一次位置变分联系起来。

## 从有限频率取极限

记 $\eta_v=v^2\rho|_E$，$P_v=P(\eta_v)$，$F_v=\eta_v(f)$，$D_v=(1+M^2/v^2)^{1/2}$。由[多次稿 (3)](multiple.md#型等式)有
$$
        \|D_v P_v Z_v\|^2\longrightarrow\|\partial P\|_\omega^2 .
$$
对一般光滑 $\Phi$ 可先在固定 $v$ 的联合谱盒上作 $C^3$ 多项式逼近，保持零常数项；再按[多次稿 (7)](multiple.md#有限质量比例的代价) 的加权弱收敛读取极限。近 $\eta=0$ 先把 $\Phi$ 的线性项拆出，其余函数为二次小、导数为一次小，故只有两份线性项互配时要加 $\delta$。

同样有
$$
   \lim_v\frac2{v^2}\Re\langle J F_v Z_v,P_v Z_v\rangle
                      =\int b(f,U_P)d\omega .                      \tag{3}
$$
详细地，在固定 $v$ 处只需先核对单项式。按[测度多项式 (4) 的核验](pressure.md#单个常数控制所有测度多项式)，将 $n$ 个实因子中的第 $j$ 个写在第一槽。该段三次以上的循环恒等式在固定 $v$ 对**实部**仍严格成立，因为 $2iv$ 乘相同位置乘积的配对为纯虚。故
$$
  \frac2{v^2}\Re\langle J F_v Z_v,P_v Z_v\rangle
    =\mathbb E_v\sum_j\Phi_j
       \left[\eta_v(b(f,g_j))+
        v^{-2}\big(\eta_v(f')\eta_v(g_j)+\eta_v(g_j')\eta_v(f)\big)\right].
$$
二次时是[转动传递 (1)](transfer.md#结果)。按[幂稿的光滑逼近](../commutator/power.md)传至 $\Phi$。含 $v^{-2}$ 的项用多次矩上盖趋于零，其余项用前述弱收敛。故得 (3)。左侧作 Cauchy，使用
$$
  \|(2/v^2)D_v^{-1}J F_v Z_v\|^2
      \longrightarrow\|X B_f\|_{\mathcal P}^2
$$
即得 (1)。此处可用[二次角矩 (1)](second.md)，或 [02 二次矩 (2)](../../20261211-ising-c4-02-entropy/audit/square.md)的实测试版。

## 去线性投影

由 (1)，左侧泛函只依赖 $L^2(\omega)$ 中的 $\partial P$。在所有这些导数的闭张成空间有 Riesz 向量 $V_f$，范数不超过 $\|X B_f\|_{\mathcal P}$。线性 $P=\eta(g)$ 给 $g'$。全部 $g'$ 张成 $\mathcal L$，因为若 $h\in L^2(\beta_1)$ 与它们正交，则 $h/x^4$ 在各开半轴各为常数，按无穷端可积必须为零。对该线性项
$$
     \int b(f,g)d\beta_1
       =\int \left(x f'g'-4 fg/x\right)d\beta_1
       =\int H_f g'd\beta_1 .
$$
末式将 $g(x)=\int_0^x g'(t)dt$ 换序，两半轴的方向均保留。$H_f$ 确实平方可积，因在原点附近为分侧的常数乘 $x^4$。所以 $\Pi_\mathcal L V_f=H_f$。正交补上的 Cauchy 给 (2)。

## 平顶区间中的质量

设 $h\in C_c^\infty(E)$ 非负，考虑 $\Pi$ 下的样本质量 $\eta(h)$ 在
$$
             0<\eta(h)<\infty,\qquad
                      \eta(h'^2)=0,\qquad \eta(h^2)>0
$$
上的分布。它对 Lebesgue 测度绝对连续。为证，取 $f\in C_c^\infty(E)$ 使 $f'=1$ 于 $\operatorname{supp}h$。取固定远离零的紧正区间内的 Lebesgue 零集 $N$。可取实光滑函数 $\chi_n$ 支在稍大的紧正区间，$0\le\chi_n\le1$，一次范数趋零，且在 $\eta(h)$ 的推前测度下几乎处处趋于 $\mathbf1_N$。这是由该区间上有限正测度与 Lebesgue 测度的和作正则逼近，再取子列。令 $a_n(t)=\int_0^t\chi_n(r)dr$。在 (1) 中用
$$
              P=a_n(\eta(h))\,\psi(\eta(h'^2)/\epsilon),
$$
其中 $\psi$ 光滑紧支、在零附近取一。先固定 $\epsilon>0$，送 $n\to\infty$。所有乘 $\psi'$ 的项因 $a_n$ 一致趋零而消失。其余用有界收敛，因位置变量支在固定紧带，$\omega$ 在该带总量有限。再送 $\epsilon\to0$，所得梯度为零，故
$$
    0=\int_{\{\eta(h)\in N,\ \eta(h'^2)=0\}}\int
                  b(f,h)\eta(dx)d\Pi
      =-\int_{\{\eta(h)\in N,\ \eta(h'^2)=0\}}\eta(h)d\Pi .
$$
由非负性及紧区间穷尽即证。特别地，任意一枚与其余位置有空隙的孤立原子，其质量边际在正半轴绝对连续，用可数个有理间隙及平顶窗即可。这个结论不排除无孤立点的样本，也没有将其用于原位置概率的归一参数。
