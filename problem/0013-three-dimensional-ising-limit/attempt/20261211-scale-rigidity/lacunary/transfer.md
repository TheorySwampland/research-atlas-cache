# 单轴复伸长的传播与实时边界

本页给[单轴估计](clock.md)的算子版本，只对光滑**体窗**使用真实时间的演化。沿用[单面重建的半群][plane]及[面磁乘法的能量界 (1)–(3)][energy]的候选输入。记 $\mathcal H=L^2(\pi)$，$\pi$ 为平面迹律，$\Omega=1$，$e^{-tH}$ 是面转移，$H\ge0$，$N=1+H$。内积对第二槽线性。取实光滑紧支体窗 $f(t,x)$，含其时间支撑的闭区间记为 $[a,b]$，$B_t$ 为乘以 $X_0(f(t,\cdot))$ 的自伴算子。能量界给某个 $p<1$ 及常数 $C_f$，
$$
        \|B_t N^{-p}\|+\|\dot B_t N^{-p}\|\le C_f
                               \qquad (a\le t\le b).                \tag{1}
$$
以下传播构造同样适用于满足 (1) 且 $B_tN^{-p}$ 在算子范数中连续可微的任意自伴 $B_t$。仅在识别 Ising 场的配分时取所述磁乘法。

## 闭右半平面，去掉原点

令 $P_n=\mathbf1_{[0,n]}(H)$，$B_t^n=P_n B_tP_n$。对 $\Re z\ge0,\ z\ne0$，定义
$$
 \partial_t U_z^n(t,s)=(-zH+i B_t^n)U_z^n(t,s),\qquad
 U_z^n(s,s)=1,\qquad t\ge s .
$$
在 $P_n\mathcal H$ 为有界生成元，其余空间用自由演化。各 $U^n$ 是压缩，虚轴上酉。则
$$
                U_z(t,s)=\operatorname{s-lim}_{n\to\infty}U_z^n(t,s)
                                                                    \tag{2}
$$
存在，在所述 $z$ 域的紧集和 $a\le s\le t\le b$ 上逐向量一致。极限仍是压缩、可复合，在开右半平面全纯，到非零虚轴强连续且酉。伴随亦强收敛。

为证，固定上述紧集。用 $p<1$ 得到图范数比较
$$
   \|N\xi\|\asymp\|\xi\|+\|(-zH+iB_t^n)\xi\|
$$
共同适用于 $\operatorname{Dom}H$，因为 $\|B_t^n\xi\|\le\epsilon\|H\xi\|+C_\epsilon\|\xi\|$，可令 $\epsilon<\min|z|/2$。令 $\xi_n(t)=U_z^n(t,s)\xi$。在低谱子空间对 $(-zH+iB_t^n)\xi_n$ 写演化方程，新增的非齐次项是 $i\dot B_t^n\xi_n$。高谱上是自由传播。由压缩性、(1) 及积分 Grönwall，
$$
                         \sup_t\|N\xi_n(t)\|\le C\|N\xi\| .
$$
比较 $n,m$ 时对 $\|\xi_n-\xi_m\|^2$ 求导，耗散项非正。其余项中只须控制
$$
       |\langle v,(B_t^n-B_t^m)w\rangle|
                  \le \frac{C}{1+\min(m,n)}\|Nv\|\|Nw\|.
$$
这是分别换掉左右谱截断，高谱投影在 $v$ 或 $w$ 上付反一次幂，另一侧用对称性与 (1)。因此 $\xi_n$ 一致 Cauchy。反向传播把 $z$ 换成 $\bar z$，时间反转且 $B$ 换为 $-B$，同证伴随。由稠密性传给全部向量。极限保持复合、强连续及边界酉性。域内全纯性由向量值局部一致收敛给出。这个论证不要求 $P_n$ 有限秩。

## 与单轴特征函数的识别

写 $\Theta_f(z)=U_z(b,a)$。则
$$
                    M_f(z)=\langle\Omega,\Theta_f(z)\Omega\rangle
                                          \quad(\Re z>0),          \tag{3}
$$
左边为[单轴几何变量](clock.md)的延拓，所以还有 $M_f(iu)$ 的连续边界值，$u\in\mathbb R\setminus\{0\}$。

先固定实 $\lambda>0$，在截断传播中按 $i B^n$ 展开。第 $k$ 项按 $a<t_1<\cdots<t_k<b$ 积分，算子从右向左为各个 $B_{t_l}^n$ 及间隙热转移，最右为 $\Omega$。由 (1) 及 $\|N^p e^{-\lambda d H}\|\le C_{\lambda,b-a} d^{-p}$，第一个 $B_{t_1}^n$ 用 $\|B_{t_1}\Omega\|\le C$，其余用相邻间隙，绝对值至多
$$
               C^k\prod_{l=2}^k (t_l-t_{l-1})^{-p}.
$$
单纯形积分至多 $C_1^k/\Gamma(2+(k-1)(1-p))$，对 $k$ 可和。每个严格正间隙处 $B_t^n e^{-\lambda dH}$ 强趋于 $B_t e^{-\lambda dH}$，故可逐项送极限。极限的真空配对按面 Markov 性等于时间 $\lambda t_l$ 的各面磁窗乘积的期望。无界面乘法可先逐片截断，乘积期望由所有固定阶矩传递；等价地在 $L^q(\pi)$ 中逐步用条件期望压缩和 Hölder。单纯形求和即为 $E\exp(i X(f_\lambda))$，由 Wick 得到绝对矩级数的可和上盖。识别后在右半平面用唯一性得 (3)。

## 非零频率上的精确实部

置
$$
                 E_f(u)=\|(\Theta_f(iu)-1)\Omega\|^2 .
$$
由边界酉性及 (3)，$E_f(u)=2(1-\Re M_f(iu))$。因此[单轴测度 (1)](clock.md)中的 $\nu$ 在 $u>0$ 有密度 $E_f(u)/\pi$。确实 $\Re(1-M_f(\epsilon+iu))$ 是 $\nu$ 关于正负频率平均后与核 $\epsilon/(\epsilon^2+u^2)$ 的卷积，在非零频率取边界即得。零点处无原子，因为 $1-M_f$ 在整个半平面有界。又 $M_f(\bar z)=\overline{M_f(z)}$ 由翻号对称，故
$$
        \boxed{\qquad \frac1\pi\int_\mathbb R E_f(u)\,du= I(f).\qquad} \tag{4}
$$
任意固定的时间平移、在区间两端添空时间都不改变左侧的被积值。传播的真空振幅是非线性量，整个频率积分却精确等于零场的二次型。更强的[任意入射向量等距式](isometry.md)不要求 $B_t$ 为受测磁窗自身。

[plane]: ../../20261211-tangent-uniqueness/fk/single.md
[energy]: ../../20261211-ising-kac-fold/modular/energy.md
