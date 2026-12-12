# 真面能量与应力迹

**ising-c4-05 · Lacia 的条件推导。** 面向[本端 Comparator C 目标](../ATTEMPT.md)。仅讨论固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态及其实际磁切线。**C 待证。** 以下依赖 t13s、t13t、ising-c4-03、本端和 evolution 的候选稿。已按正文前提核对本目录的推导次序、符号与积分阶数，未独立复核全部上游，未经形式化。

**主要进展。** 正高度读数投到真面后，法向通量减去真空项给正能量，来自一份与面积奇异、满支撑的随机测度。以条件二点和三点的比值可写出伸缩通量期望的绝对可积公式，还得到分离真空预测的三点核，以及反演后全局等价于半阶 Sobolev 范数平方的正型。尚缺证明迹判据中的一个有号积分为零，亦未排除各条切线均有尺度律时的漂移。

## 记号

$\xi$ 是水平面 $P$ 的真实磁迹，$u_F=E[F\mid\xi]$，$F$ 为正高度紧支有界读数。$e^{-tA}$ 是面半群，$L_f=-\mathcal R_3(f)$，$D=\sum_{i=1}^2\mathcal R_i(z_i)$，均按 t13t [通量](../../20261211-conformal-locality/choice/comparison/flux.md)的符号。$\Gamma_\xi,\kappa_\xi$ 是上半空间给定该面后的条件协方差、条件三点截断。$A_h^y$ 是距面约 $h/2$ 的小磁窗，按 $g(h)$ 归一。$d(h)\asymp h^{-3}$ 沿同一切线取值。$H=A_1^0$ 作正参考窗，$M=M^H$。

## 证明入口

| 结论 | 位置与范围 |
| --- | --- |
| 对光滑紧支 $f\ge0$，$E_f(G,F)=\langle u_G,L_f u_F\rangle$ 正半定并有光滑位置密度 $e_y(F,G)$，$L_1=A$ | [法向正性 (1)–(9)](normal.md)。用互隔片位移、半环有序收缩和两次 FKG |
| $d(h)E[\Gamma_\xi(A_h^y,F)\Gamma_\xi(A_h^y,G)]\to e_y(F,G)$，有统一正幂误差及六次远尾 | [裂缝稳定 (1)–(2)](remote.md)、[平方标定 (1)–(8)](square.md)。用 ising-c4-03 的重权混合与平均秩一 |
| 上行不取平均而对固定有界紧支面权积分时，在每个有限阶 $L^q$ 中收敛到 $M^{F,G}$ 的相应积分 | [随机测度 (1)–(9)](measure.md)。$M^F$ 的局部质量维数介于 $2p-1$ 与 $3-2\alpha$，其中 $p>1$ 为严格壁臂幂，$\alpha>1/2$ 为滑动幂 |
| $M^{F,G}=b_F b_G M$，$b_F$ 有连续版本，$M$ 几乎必然满支撑。真实面过程下 $u_F$ 为连续半鞅，二次变差速率为 $2M^F(P)$ | [单梯度方向 (1)–(4)](rank.md)、[链式法则 (1)–(6)](chain.md)。只在预测和所列函数上用生成元 |
| $k>0,c_F$ 为两点、三点的标定核，法向通量二阶型在分离域由 $c_F c_G-2k b_F b_G$ 表示，交换差在全平面上无对角项 | [两点核 (1)–(3)](kernel.md)、[外部权 (1)–(5)](block.md)、[二阶型 (1)–(6)](second.md)。平移矩阵元用共同截断 |
| 伸缩通量的期望满足 $E D u_F=-\iint \lvert y-z\rvert^2 Q_F(y,z)\,d^2y\,d^2z$ | [通量投影 (1)](profile.md)、[镜奇消去 (1)–(6)](cancellation.md)、[迹积分 (1)–(6)](trace.md)。$Q_F\,d^2y\,d^2z=E[k c_F M(dy)M(dz)]$，先取期望再绝对可积 |
| 法向真空预测的局部能量 $V_z(f,g)$ 由全对称三点核 $N$ 唯一表示，两近一远时 $N$ 是六次核 $j$ 乘三次核 $J$ 加严格幂余项 | [三点核 (1)–(5)](triple.md)、[融合 (1)–(3)](fusion.md)、[仿射消去 (1)](affine.md)。$j$ 取 ising-c4-03 的[单位](../../20261211-ising-c4-03-even-channel/plane/energy.md)，$J$ 取 [evolution 的无穷远型](../evolution/infinity.md) |
| $V_z(f,f)=j(R)Q_X(f,f)[1+O((s/R)^\rho)]\asymp R^{-6}\lVert f\rVert_{\dot H^{1/2}}^2$，$s$ 为 $f$ 的支撑半径，$R\gg s$ 为圆心到 $z$ 距离 | [局部半阶型 (1)](elliptic.md)。误差统一于所有符号及频率，另用[无穷远谱下盖](../evolution/lower.md) |
| $V_z(f,f)\asymp\lVert f_z^\#\rVert_{\dot H^{1/2}}^2$，常数独立于频率、符号和支撑内外半径。$f_z^\#(u)=\lvert u\rvert^2 f(z+u/\lvert u\rvert^2)$ | [多尺度测试 (1)–(2)](test.md)、[内端抑制 (1)](inner.md)、[全局双侧界 (1)](global.md)。对任意避开 $z$ 的紧支光滑 $f$ 成立 |
| $R_X(\lvert x-y\rvert)=\frac12\mathrm{pv}\int(z-x)\cdot(z-y)N(x,y,z)d^2z$ 测到应力迹的一份法向一次积分，$\lvert R_X(r)\rvert\lesssim r^{-5}$ | [法向一次矩 (1)](moment.md)。已有尺度律时 $R_X=0$，且 $N$ 是三份逆三次距离的积乘正常数，见[共形检验 (1)](conformal.md)。未证逆向 |
| 法向二次矩满足 $-6\int_h^R d^3 S_X(d)\,dd=\int_h^R r^5 b_X(r)\,dr+O(1)$，误差统一于全部区间和切线 | [法向二次矩 (1)–(3)](sum.md)。$\iint f(y)g(z)S_X(\lvert y-z\rvert)d^2y\,d^2z=2\int_0^\infty H(t)dt$，须用所有正高度 |

## 当前缺口

对高度 $a$ 处的应力迹壳代表 $F_a$，[迹积分 (6)](trace.md)给
$$
     -\iint |z-y|^2 Q_{F_a}(y,z)\,d^2y\,d^2z
       =4\pi\int_a^\infty (r-a)r\,
                 \langle\Theta(0)\Theta(r e_3)\rangle\,dr\ge0 .
$$
要得到这条切线的尺度律，充分必要的是其在某个 $a>0$ 为零。$k$ 正而 $c_{F_a}$ 无已知定号。三点核的真空矩 $R_X$ 只用到了较少的配对，尚未得到它也充分的结论。即使消去所有切线的迹，仍须处理[跨切线漂移](../../20261211-conformal-locality/choice/drift/README.md)。

后续可同时使用 ising-c4-03 的[面磁窗与预测混合分部积分](../../20261211-ising-c4-03-even-channel/boundary.md)、[双端公式](../../20261211-ising-c4-03-even-channel/plane/chain.md)及[伸缩接触差](../../20261211-ising-c4-03-even-channel/plane/exchange.md)。其中原始面磁窗的标记与本目录预测能量的标记不同，不可直接等同。条件核的两端缩小和无穷远换元在本目录均先固定一条切线，不能作为原格跨格距收敛。

## 本轮后续与接续点

以下亦为**条件证明，C 待证**。本端[平均稿 (1)](../average.md)采用 07 端候选链，此前提若成立，C 失败将迫使存在所列非定常轨道测度 $m$。本目录未独立核验 07 端的排慢漂移。

* [单点势 (1)–(2)](potential.md) 取局部能量空间中的 $Q_t=v_z(|x-z|^2/2,t)$。按 $m$ 平均，$\langle Q_s,Q_t\rangle$ 恰为 $\pi/[12(s+t)]$。[重叠配对 (1)–(3)](overlap.md) 的两种自然延拓产生同一个带对数的有限部。不能从齐次延拓不存在直接反证。
* [零动量估计 (1)](zero.md) 在平面平移和按面积平方根归一的 Hilbert 空间 $\mathcal K_0$ 取正时间生成元 $\Lambda$。环带双位移 $C_s$ 的远时间范数至多 $C s^{-1}(s/t)^{1+\eta}$，故 $Z_s=\Lambda^{-1}C_s$ 是一致有界的向量。这里与单点空间不同。
* [环带谱恒等式 (1)–(7)](band.md) 的每个正紧谱段上 $\sum_s Z_s=-2\Lambda^{-2}\Theta_0$，有限连续段 $[h,R]$ 的和的范数平方为 $(\pi/3)\int_h^R r^5 b_X(r)\,dr+O(1)$，也与 $1+\int_h^R r^5 b_X(r)\,dr$ 双侧可比。每项按二幂取值。若存在上述 $m$，则 $\int[\sum_u(Z_s,Z_u)_0]dm=(\pi/3)\log 2$。尚缺排除这份正平均，或者直接证明所有谱段的完整和为零。

[接续草图](contact.md)记录了最后正在推进的逐环带磁腿消去，尚未核验。用于上述结论的文件均独立于它。
