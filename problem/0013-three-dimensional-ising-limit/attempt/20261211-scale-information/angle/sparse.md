# 任意稀疏的近峰已足以通过全部多项式微分检验

ising-max-04（t180），Lacia。这是[窄带 (1)](peak.md)在允许一般光滑紧支窗时的边界。它只检验该稿的**后果**，不是满足原场全部取等式的构造。

## 刻画

在 $\mathbb R^3$ 上取任意严格正径向权 $n(r)$，上下均在固定多项式之间。实函数 $R(r)$ 一致有界，高端有 $|R'(r)|\le C/r$，$\lambda=\limsup_{\infty}R$。任取固定 $0<\eta<1$。则下列两项等价。

* 存在一列 $s_j\to\infty$ 满足
$$
                     |R(s_j)-\lambda|\le C s_j^{-\eta}.             \tag{1}
$$
* 存在非零非负 $h\in C_c^\infty(\mathbb R^3)$，对由平移、转动生成元作用在 $h$ 上所给的一切有限次微分及它们的复线性组合 $u$，同时有
$$
   \boxed{\quad
       \int |R(|\xi|)-\lambda|\,n(|\xi|)^2|\widehat u(\xi)|^2d\xi
          \le C'\int \langle\xi\rangle^{-\eta}
                                 n(|\xi|)^2|\widehat u(\xi)|^2d\xi .
       \quad}                                                       \tag{2}
$$
$C'$ 不依赖阶数或组合系数。可要求 $h$ 径向，支撑在预先指定的球内。这里取球心为零，任意平移亦可。$s_j$ 不需有任何相邻比上盖。

必要性只用 $u=(-\Delta)^k h$。按右端积分归一，频率质量逃离每个紧集，因为 $\widehat h$ 在任一开环都有正的二次质量。若 (1) 不成立，则 $\langle r\rangle^\eta|R(r)-\lambda|\to\infty$，矛盾。

## 一份正的径向窗

由 (1) 抽取子列满足 $s_1$ 足够大、$s_{j+1}\ge s_j^{16}$。取非负非零径向光滑紧支 $\psi$，$\widehat\psi\ge0$ 且
$$
        0\le\widehat\psi(\xi)\le C e^{-c\sqrt{|\xi|}},\qquad
        \inf_{|\xi|\le c_0}\widehat\psi(\xi)>0 .
$$
例如令 $Y_j$ 独立均匀分布于半径 $\delta j^{-2}$ 的球，取 $\sum_j Y_j$ 与一份独立副本之差的密度。级数绝对收敛，特征函数非负；由单位球的 Riemann–Lebesgue 衰减，其模在 $|\xi|$ 大时先有至少 $c_\delta\sqrt{|\xi|}$ 枚因子不超过 $1/2$，反演给所需光滑性。$\delta$ 可先任取足够小。

令 $\omega$ 为单位球面概率，取
$$
        \rho_j=2^{\lfloor\log_2 j\rfloor}/16,\qquad
        a_j=s_j^{-\rho_j},\qquad
        h(x)=\psi(x)\left(1+\sum_{j\ge1}a_j
                 \int_{\mathbb S^2} e^{is_j x\cdot v}d\omega(v)\right).
                                                                    \tag{3}
$$
可取 $\sum a_j<1/2$，故 $h\ge\psi/2$，且每一固定阶微分绝对一致收敛。Fourier 变换是 $\widehat\psi$ 的球面平移正和。在区间 $I_j=[s_j-c_0/4,s_j+c_0/4]$，用半径 $c_0/(4s_j)$ 的球冠得
$$
                 \widehat h(r)\ge c a_j s_j^{-2}.
                                                                    \tag{4}
$$
若 $r$ 大且不在任一条 $|r-s_j|\le s_j^{1-\eta}$ 的带内，则到所有频球的距离至少 $c r^{1-\eta}$，故
$$
                 0\le \widehat h(r)\le C e^{-c r^{(1-\eta)/2}}.     \tag{5}
$$
在带内已有 $|R(r)-\lambda|\le C'\langle r\rangle^{-\eta}$，只需控制带外的多项式。

## 在所有阶数上同时控制带外

定义
$$
           d\mu(r)=r^2\langle r\rangle^{-\eta}n(r)^2
                                                |\widehat h(r)|^2dr .
$$
对任何单变量复多项式 $P$，
$$
           |P(r)|\le C\exp(C\log^2(2+r))\|P\|_{L^2(\mu)}
                       \quad(r\ge0).                               \tag{6}
$$
先设 $\|P\|_{L^2(\mu)}=1$，次数为 $m$。由 (4) 在各 $I_j$ 选点 $t_j$ 使 $|P(t_j)|\le C s_j^{\rho_j+C_0}$。在前 $m+1$ 点作 Lagrange 插值，其中第 $j$ 个基函数的绝对值至多
$$
        C\prod_{i\ge1}(1+r/t_i)
                   \prod_{i<j}(t_i/t_j).
$$
这是把每一因子写为 $|1-r/t_i|/|1-t_j/t_i|$，分母除去 $i<j$ 时的 $t_j/t_i$ 后，其余逆乘积由固定等比间距统一控制。第一乘积至多 $\exp(C\log^2(2+r))$。第二乘积满足
$$
       \prod_{i<j}(t_i/t_j)\le \exp(-c j^2),
$$
但这一个界对任意稀疏的列还不够。按所取 $s_{j+1}\ge s_j^{16}$，对大 $j$ 每个 $i<j$ 都有 $t_i/t_j\le s_j^{-1/3}$。乘回节点值以后，因 $\rho_j\le j/16$，可按 $j$ 一致求和，给 (6)。没有假设多项式在这份测度下稠密。

按 (5)–(6)，在全部带以外，$|P(r)|^2 r^2 n(r)^2|\widehat h(r)|^2$ 的积分至多 $C\|P\|_{L^2(\mu)}^2$。固定的低频亦可用 (6)。因为 $h$ 径向，任意所列微分 $u$ 的 Fourier 变换都为 $P_3(\xi)\widehat h(|\xi|)$，平移只乘坐标，转动只微分多项式。对每条射线用 $P(r)=P_3(r v)$，最后按球面平均，得 (2)。

## 对实际接触的意义

对实际取等的 $R=n_U^2/n_V^2$，可用[窄带 (1)](peak.md)的某个 $\eta$。因而 (1) 的必要性也是实际取等的一项必要条件。反过来，即使只有极稀疏的近峰，(2) 已不排除光滑紧支窗。构造不需要假定三次核具有 09 端[同核倍率例](../../20261211-ising-c4-09/trimer/model.md)中的边变量完全单调性，故[方向反测](stress.md)不能直接排除它。它没有给出 $\Delta(g,D_1h,D_2h)=0$ 的精确等式，没有断言在任一对实际切线上产生了相切，更未构造 C 的反例。
