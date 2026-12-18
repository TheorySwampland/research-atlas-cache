# 同一份格边数据的总量与单站量

用[原格总磁化率](edge.md)的记号及其前提。另用 04 的[单站非线性估计 (1)–(2)][single]、[环带替换 (7)][ring]和相应候选输入。全格观测的精度为 $u$，即误差方差为 $u^{-1}$。写
$$
           m_u(x)=E[\sigma_x\mid U],\qquad
           l_u(x)=\operatorname{proj}_{\overline{\rm span}(U)}\sigma_x,
      \qquad V(u)=E[(m_u(0)-l_u(0))^2].
$$

## 原格总量还有全阶矩

在[原格稿 (2)](edge.md)的任意收敛列上，左边测度 $\mu_N$ 有
$$
            \sup_{N\text{ 充分大}}\int
                           e^{c|x|^\alpha}\,d\mu_N(x)<\infty        \tag{1}
$$
对某个 $c,\alpha>0$。因而所有固定次矩同时传递，弱收敛可以读到任意多次 Fourier 导数。这比[逐圈修正](repair.md)多用了全边后验的屏蔽，证明也更短。

确实，[环带替换 (7)][ring]给直径 $N$ 的两盒相距 $kN$ 时，给定全部边报告后的联合律距边际积的平均总变差 $O(\exp(-c k^\alpha))$。用磁窗 $F=f(\cdot/N)$ 和 $G=f(\cdot/N-j)$，各自除以 $A_N$，$f$ 为原格稿的固定分割窗，$k\asymp |j|$。对带数据的联合律与给定数据后独立重抽两端的律用 Cauchy，四阶矩由 Wick 一致有界，故其平均条件协方差亦有同样的上盖，可缩小 $c$。每项均非负。固定 $z$ 的权重
$$
         N^{-3}\sum_x f(x/N)f((x+z)/N-j)
$$
只在 $|j-z/N|\le C$ 非零，且按 $j$ 求和恰为一。对 $j$ 加权求和即得 (1)。

## 单站量保留全部未决振幅

改用单位距规范 $Q$，令
$$
        g_N^2=G(Ne_1),\qquad \mathcal C_N=N^3g_N^2,\qquad
        p=3-2\Delta,\qquad \rho=6\Delta/p .
$$
对任意趋零的 $u$ 选首个 $u^3\mathcal C_N\ge1$ 的整数 $N=N(u)$，则 $u^3\mathcal C_N\to1$。这由相邻比趋一及 $\mathcal C_N\to\infty$ 给出。置
$$
        c_* = E\left[E[Q(0)\mid\sqrt{I_3}Q+W^{\rm cont}]^2\right]
                 \in(0,\infty) .
$$
内均值取均方连续的点版本。取[单站稿][single]里的 $c_1,c_2$。沿用 C 候选，则
$$
 \boxed{\begin{aligned}
       u^3\chi_{\nabla}(u)&\ \longrightarrow\ b_*/I_3 ,\\
       u^{-\rho} V(u)&\ \sim\ c_*\, (N^\Delta g_N)^{6/p},\\
       2[I(\sigma_0;U)-c_1u-c_2u^2]&\ \sim\ V(u) .
 \end{aligned}}                                                      \tag{2}
$$
事实上[单站稿 (1)–(2)][single]按轴距换算给 $V(u)\sim c_*g_N^2$ 和第三行。其原单位为 $A_N/N^3$，与 $g_N$ 的比值趋于高斯窗在 $Q$ 下的二次范数，白报告中精度常数正好相消。再用 $u^{-3}\sim N^3g_N^2$ 便有第二行，特别 $1.5<\rho<3$。没有将 $u^2$ 一律略去。

由[扩充振幅极限 (1)](limit.md)的额外条件，$u^{-\rho}V(u)$ 在扩充非负轴上有极限，任一任意稀疏列上有正常下界与有限上界就给磁场纯幂。若该极限是 $a\in(0,\infty)$，则
$$
        \lim_{R\to\infty}R^\Delta Z_R(f)
                     =(a/c_*)^{p/6}\,\|Q(f)\|_2 .                 \tag{3}
$$
因此第一行的纯幂并未付清第二行的未知因子。式 (1) 也给出一个只用**剩余核本身**的长度读法。以 $\mu_N$ 的归一二阶矩定义 $d_*^2=\int |x|^2 B^w_{Q,I_3}(dx)/\int B^w_{Q,I_3}$，则
$$
      \left(\sum_z |z|^2 B_u(z)\big/\chi_\nabla(u)\right)^{1/2}
                             \sim d_* N(u).
$$
$d_*>0$，因为平均白报告剩余核有可积密度、非负且总量严格正。以上两条实际模型的读法均未排除零和无穷。

[single]: ../../20261211-scale-information/screen/entropy.md
[ring]: ../../20261211-scale-information/annulus.md
