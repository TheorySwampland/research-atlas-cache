# 在分离横窗撤去同频调和输入的高能截断

固定一枚实际切线，使用[双代表与调和波 (1)–(7)](../shellflux/packet.md)、[端点剖面](../shellflux/profile.md)、[半圆 (1)–(4)](../midpoint/arc.md)、02 的[内部有限传播](../../20261211-ising-c4-02-entropy/loss/threshold.md#热核给内部测试)、07 的[三列长度支撑](../../20261211-ising-c4-07-radial-comparison/orbit/fiber.md)及各自所列候选上游。其中特别需要 $\Lambda^2=\mu(x^2)$ 及实际的内部质量对真长度 $\Lambda$ 的速度一。单条切线上的有限传播由 02 [几何热核](../../20261211-ising-c4-02-entropy/heat.md)和同页所引的半边包含给出。

## 读数

取 $2du\,dv-dy^2$，$\zeta=\zeta_\eta$ 是两个相隔横窗 $I<J$ 上的中心化双磁波去掉 $b$ 后的截面。先取 $\eta$ 为一个实光滑张量积。频率侧外测度为 $db/(4\pi b)$ 乘 $dk/(2\pi)$。置
$$
    L=k^2+M^2,\qquad
    Z_k=J_t[M^2/(M^2+k^2)]+J_w[kM/(M^2+k^2)] .
$$
取 $g,\varphi$ 为实或复的光滑紧支横窗，各自与 $I\cup J$ 有正距，两者之间不必分离。$\widehat\varphi(k)=\int e^{-ikY}\varphi(Y)dY$。取任意固定的 $q(b)=q_d(\log b-x_0)$，$d>0$，$q_d$ 同调和波稿。定义
$$
          W_e(b,k)=q(b)\widehat\varphi(k) H(e^2 L) Z_k,\qquad
                        0<e\le1,
$$
其中 $H$ 为该稿 (1) 中在零全阶平坦于一的函数。$Z_k$ 上乘 $H$ 按各列质量作用。下式内积在整个物理真空正交补上取，$Z(b)=\zeta$。对每个 $0<\epsilon\le1$ 有
$$
        \mathcal J_\epsilon
            =\lim_{e\downarrow0}\langle W_e,H_g e^{-\epsilon a}Z\rangle ,
                \qquad a=L/(2b),\quad H_g=bG_g .                     \tag{1}
$$
更强地，截断尾在 $\epsilon\downarrow0$ 时是局部的。存在有限整数 $j_*$ 和 $\gamma>0$，若
$$
          \int Y^j\varphi(Y)\,dY=0,\qquad 0\le j\le j_*,
$$
则
$$
              \boxed{\quad |\mathcal J_\epsilon|
                          \le C\epsilon^{1+\gamma} .\quad}          \tag{2}
$$
此处撤掉的是输入的 $e$，未将 $e^{-\epsilon a}Z$ 的能量图范数当作有界。若把 $W_e$ 改成任意紧支光滑乘子 $H_0(e^2L)$ 截断同一波，$H_0$ 在零附近为一，仍得到同一 (1)。式 (2) 给一种检验远离端点的 $\varphi$ 的有限阶导数的办法。没有从 (2) 去掉消矩条件。

## 局部化

记 $\mathcal H_*^s$ 的图权为 $(1+L)^{s/2}$，取 $2\beta-1<s<1/2$。有
$$
                  \|\zeta\|_{\mathcal H_*^{-s}}<\infty .
$$
令 $\Xi_e$ 为把 $W_e-W_{e/2}$ 去掉 $q$ 的截面。以下常数在将 $1/2$ 换成 $[1/2,1]$ 中的数时一致。置 $H_1(x)=H(x)-H(x/4)$，则 $H_1(x)/x$ 在正半轴至零是 Schwartz 函数且在零全阶平坦。两行的系数是
$$
     \widehat\varphi(k) F_j(e k,eM),\quad
     F_t(u,m)=m^2\,\frac{H_1(u^2+m^2)}{u^2+m^2},\qquad
     F_w(u,m)=um\,\frac{H_1(u^2+m^2)}{u^2+m^2} .
$$
它们对 $(u,m)$ 为 Schwartz，$F_t$ 关于 $m$ 偶且在 $m=0$ 取零，$F_w$ 为奇。由质量上盖 $\rho_j([0,R])\le C R$，
$$
         \|\Xi_e\|\le C e^{-1/2},\qquad
         \|\Xi_e\|_{\mathcal H_*^{-1}}\le C e^{1/2}.               \tag{3}
$$
例如第二式在 $L>0$ 时把 $L^{-1/2}$ 换为 $e/\sqrt{u^2+m^2}$，在零仍有平坦性。对任意固定 $\lambda_0,\delta>0$ 以及任意 $n$，
$$
 \|\mathbf1_{\{\Lambda>\lambda_0\}}\Xi_e\|
   +\|\mathbf1_{\{\operatorname{dist}(Y,\operatorname{supp}\varphi)>\delta\}}
                                                   \Xi_e\|
                                  \le C_{n,\lambda_0,\delta}e^n .    \tag{4}
$$
第二项用 $F_j$ 的第一变量 Fourier 变换。其逆核在横距大于 $\delta$ 时取样频率至少 $\delta/e$，以 $m$ 的任意阶共同衰减支付质量积分，再用卷积不等式。

第一项在 $m$ 变量变换。$w$ 行取奇 Fourier 核，$t$ 行先写成 $m^2$ 乘偶 Schwartz 核的变换，缩回质量坐标后为 $M^2$ 乘相应偶窗。将原像在长度 $\lambda_0/2$ 处作光滑截断，保留部分按 07 长度支撑在 $\Lambda\le\lambda_0$。这里 $t$ 行乘 $M^2$ 对应在长度上求两次导数，余弦积分为零，故三半阶支撑适用。丢掉的尾在缩放前的 Fourier 变量大于 $\lambda_0/(2e)$，其固定各阶半范数有任意次快降。用真实质量上盖及 $\widehat\varphi(k)$ 的快降得 (4)。

$G_g$ 在普通范数有界，且保持 $\mathcal H_*^1$，故在对偶图 $\mathcal H_*^{-1}$ 有界。它与 $\Lambda,Y$ 强对易。因此 (3)–(4) 可原样用于 $G_g\Xi_e$。

## 双磁波的离带热传播

在 $Y$ 上取 $\chi$ 为 $\operatorname{supp}\varphi$ 的固定小邻域截断，在该支撑的较小邻域为一。其支撑仍与两个横窗分离。取 $\lambda_0$ 充分小，使在 $\operatorname{supp}\chi$ 上的半圆关系 $\Lambda^2=(Y-y)(z-Y)$ 只允许 $\Lambda>5\lambda_0$，或者该几何完全不在 $[y,z]$ 上。于是有
$$
   \|\chi(Y)\mathbf1_{\Lambda\le\lambda_0} e^{-tL}\zeta\|
                       \le C_n t^n,\qquad 0<t\le1,\quad n\ge1.      \tag{5}
$$
说明负阶波如何使用有限传播。取更大一点的 $Y$ 窗，其支撑仍有半圆关系的正余量；再乘 $\Lambda$ 的光滑低带截断，等于一至 $2\lambda_0$，支在 $3\lambda_0$ 以内。两者的乘积 $R$ 在 $\mathcal H_*^{\pm1}$ 有界，由半圆替换 $R\zeta=0$。故只需把底空间中支于原低带、原横窗的单位测试 $v$ 演化，再估 $(1-R)e^{-tL}v$ 的 $\mathcal H_*^s$ 范数。因 $-\partial_Y^2$ 与 $M^2$ 强对易，两个热因子各自在自己的坐标中有相隔固定距离时的 $O(e^{-c/t})$ 尾。前者用普通热核，后者用有限传播和实 Gaussian 积分。于是零阶有指数小量，一阶由保图及热因子得 $O(t^{-1/2})$，插值即证 (5)。没有在负阶空间使用不连续的真长度投影。

用 (4)–(5) 在 $G_g\Xi_e$ 和热波间插入两份低带及其补，配合全空间的热图上盖，得到
$$
 \begin{aligned}
   |\langle G_g\Xi_e,e^{-tL}\zeta\rangle|
           &\le C_n\big(e^n t^{-s/2}+e^{-1/2}t^n\big),\\
   |\langle G_g\Xi_e,e^{-tL}\zeta\rangle|
           &\le C e^{1/2}t^{-(1+s)/2}
                       \qquad (0<t\le1).
 \end{aligned}                                                      \tag{6}
$$
第二行由 (3)。对 $t\ge1$，第二行改为 $C e^{1/2}$。取第一行的四分之一幂乘第二行的四分之三幂，再增大 $n$。以 $t=\epsilon/(2b)$ 代入，积分 $b$ 时用 $q$ 的全部幂矩。在 $b\le\epsilon/2$ 可用 $q$ 在零处的任意次幂。按 $e$ 逐次减半求和，得 (1)，并有
$$
    |\mathcal J_\epsilon-\langle W_e,H_g e^{-\epsilon a}Z\rangle|
               \le C_n(e^n\epsilon^{-1}+ e^{1/4}\epsilon^n).
                                                                    \tag{7}
$$
取任意 $0<e\le1$ 为起点的二幂段均可，(3)–(6) 对同一段内两点的差亦可用，故为完整极限。两种高端截断的差在零全阶平坦，完全同一估计给无关性。复 $g$ 时移动乘子要取共轭，所有上盖相同。

## 低能截断

对 $W_e$ 再乘 $1-H(L/\tau)$。按[调和波稿 (3)、(7) 后](../shellflux/packet.md)，此时左侧配对至多
$$
              C (e\tau)^{-m}\epsilon^{1+\gamma_0}
$$
其中 $m$ 固定且 $\gamma_0>0$。漏掉部分用 $W_e$ 的 $E^2$ 图及 $H_g$ 的保图估计。在 $L/\tau$ 有界时 $|k|\lesssim\sqrt \tau$，若消矩至 $j_*$，则有 $|\widehat\varphi(k)|\le C |k|^{j_*+1}$，对全部实 $k$ 成立。按 $k$ 和两行质量测度的线性上盖，改用变量 $k/\sqrt\tau,M/\sqrt\tau$，再用 $q$ 的幂矩，漏项图代价至多 $C \tau^{(j_*+2)/2}$。$H(L/\tau)$ 的快速衰减允许包含全部 $L$，此估计对 $e\le1$ 一致。取 $e=\tau=\epsilon^\sigma$，$\sigma>0$ 小至 $2m\sigma<\gamma_0/2$，再取 $j_*,n$ 足够大，代入 (7) 即得 (2)。

**后续范围**　该极限只用同频 $Z_k$。不能直接在 (2) 中以 $\varphi(Y)J_t1$ 或以与 $k$ 无关的 $Z_p$ 替换，也没有给第二槽再乘任意自旋投影。
