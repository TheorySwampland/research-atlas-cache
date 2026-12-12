# 逐级扩窗与超过定宽的角剪切

Lacia。条件同[变宽横窗 (1)](aperture.md)，另取 05 [长零线窗 (2)][null]、[慢纵窗 (1)–(2)](slow.md)及其候选输入。横坐标按实验室系读，纵坐标为 $\xi=v/N$。$D$ 为横窗宽度，$1\le D\le N$，$\eta=D/N$，$U=D^2/N$，$\omega=N^{-1/2}+\eta$。以下只在固定普通时间能量带 $E\le B$ 的两槽间陈述有限尺度误差。

## 结论

记 $N_i\to\infty$，$D_i\to\infty$，$D_i/N_i\to0$。在能量紧序列空间用 $b$ 有界带，$\rho_0(d\xi,dy)$ 为[慢纵窗](slow.md)在有限两坐标上的正算子值测度。$H_g$ 是原轴整光线荷，$g_D(y)=g(y/D)$。几何零旋转取 $R_\theta n=n+\theta e+\theta^2 d/2$，$R_\theta e=e+\theta d$，固定 $d$。沿所用超滤让 $t_i\to t$，$t_i$ 有界。则在横位置紧的部分
$$
     \mathcal C=\ker\left(b-
               \mathrm{s}\!-\!\lim_{L\to\infty}H_{\gamma_L}\right)
$$
上，对每个非负 $g\in C_0(\mathbb R)$ 有压缩后的算子序
$$
 \boxed{\quad
    \left[\operatorname{Ad}U(R_{\eta_i t_i}) H_{g_{D_i}}\right]
          \ \ge\ \int_{\mathbb R^2}g(-t\xi)\,\rho_0(d\xi,dy) .
       \quad}                                                       \tag{1}
$$
$\gamma$ 是取值在 $[0,1]$ 的偶光滑紧支窗，零邻域恒一，在正半轴非增。方括号指原列算子在能量紧空间的传递。若再限于 $\rho_0(\mathbb R^2)=b$ 的部分，(1) 为等式，在该部分可取有界连续的任意 $g$。对 $\rho_0$ 逃至纵向两端的份额，(1) 未给出其倾转后的横向分布。

特别在[内部表示 (1)](../disk/order.md)的普通外波和真实长度紧向量上，右边就是 $b\rho(g(-t\zeta/b))$，只计有限 $\zeta$。即使 $D_i^2/N_i$ 发散，亦无需对转角取平均或控制 $MS/N_i$ 的尾。这里没有将 $\rho$ 取作投影值测度。

## 代替零面的时空测试

沿用前页 $t_{ij}$ 的记号。取非负 $\varphi\in C_c^\infty(\mathbb R)$，积分为一，记
$$
       A_{N,D}(F)=t_{nn}(\varphi(r)F(\xi,z)).
$$
由前页 (1)，改变 $\varphi$ 为任一同积分光滑紧支窗，带间误差为 $O(\omega^\nu)$，$\nu>0$ 固定。事实上二者之差有紧支光滑原函数。对依赖 $(\xi,z)$ 的法向测试也成立，只需差对 $r$ 的积分逐点为零。所有窗先取光滑紧支，常数可对共同紧支的有界光滑族一致。

若 $1\le c\le2$，下列两式在新参数仍属所取范围时成立
$$
 \begin{aligned}
       A_{cN,D}(F)&=A_{N,D}(F(\xi/c,z))+O(\omega^\nu),\\
       A_{N,cD}(F)&=A_{N,D}(F(\xi,z/c))+O(\omega^\nu).
 \end{aligned}                                                       \tag{2}
$$
右侧以括号内的函数作测试。确实 $A_{N,D}$ 的物理配对是
$$
  \iiint T_{vv}(u,v,y)\,U^{-1}\varphi(u/U)
                         F(v/N,y/D)\,du\,dv\,dy .
$$
改动的法向窗都是有界倍率变化。对任一有界 $s$，还有
$$
 \boxed{\quad
    \operatorname{Ad}U(R_{\eta s}) A_{N,D}(F)
               = A_{N,D}(F(\xi,z-s\xi))+O(\omega^\nu).
       \quad}                                                       \tag{3}
$$
因为 $S_\eta^{-1}R_{\eta s}S_\eta=R_s$，共轭后的物理窗在新坐标就是
$\varphi(r-sz+s^2\xi/2) F(\xi,z-s\xi)$，张量方向变为 $R_s n$。除 $nn$ 以外的分量全由前页 (1) 控制，剩余法向窗按上段换回。所需共轭前后的能带可以共同放大一固定倍率。

## 逐级扩大纵窗

记 $H_{g_D}$ 也表示其在所取能带的压缩。若 $g\ge0$、$0\le h\le1$，均光滑紧支，则
$$
    \boxed{\quad
     -C\omega^\nu I\le A_{N,D}(h(\xi)g(z))
                          \le H_{g_D}+C\omega^\nu I .
          \quad}                                                    \tag{4}
$$
下盖直接由前页 (1)。上盖先以 $\gamma$ 代 $h$，由 (2) 与 $\gamma(\xi/2)-\gamma(\xi)\ge0$，从 $N$ 到 $2N$ 的降量至多 $C\omega^\nu$。固定 $D$，往上逐二幂求和，因
$$
   \sum_{j\ge0} \left((2^jN)^{-1/2}+D/(2^jN)\right)^\nu
                             \le C_\nu\omega^\nu,
$$
只须知道在每一枚原网内 $N'\to\infty$ 时的弱极限。此时 $D$ 固定，$U'=D^2/N'\to0$，用[慢纵窗 (1)](slow.md)将 $A_{N',D}(\gamma g)$ 的法向平均换为零面的 $R_{N'}(\gamma(\xi)g_D(y))$，误差为 $O_{B,D}(U')$。确实两边压在能量带，沿法向平移的两槽范数差至多 $C_B|u|$，零面带间上盖对该固定横窗一致。05 长零线窗 (2) 给所需极限 $H_{g_D}$。故 $\gamma$ 的上盖成立。对一般 $h$ 取支撑上等于一的 $\gamma$，用 $\gamma-h$ 的下盖即得。

## 逐级扩大横窗

若 $0\le h\le1$，$1\le D_0\le D\le N$，则存在固定 $\nu'>0$ 使
$$
 \boxed{\begin{aligned}
     -C\omega^{\nu'} I
       &\le A_{N,D}(h\gamma)-A_{N,D_0}(h\gamma)\\
       &\le H_{\gamma_D}-H_{\gamma_{D_0}}+C\omega^{\nu'} I .
 \end{aligned}}                                                     \tag{5}
$$
先从 $D'$ 到 $cD'$，$1\le c\le2$。由 (2)，差为
$$
       A_{N,D'}\big(h(\xi)(\gamma(z/c)-\gamma(z))\big)
                         +O\left((N^{-1/2}+D'/N)^\nu\right).
$$
括号内横窗非负，按 (4) 得两侧。由 $D_0$ 开始逐二幂相加，最后一步取至 $D$ 所需的倍率。误差至多
$C((1+\log N)N^{-\nu/2}+(D/N)^\nu)$，可取 $\nu'=\nu/2$。这一步的上盖保留了两个真实横荷的差，纵向有无逃逸均适用。

先将 $D_0$ 固定，取所给列的极限。$A_{N_i,D_0}(h\gamma)$ 如上段证明等于零面慢窗加消失项，极限为 $\rho_0(h(\xi)\gamma_{D_0}(y))$。对 $\mathcal C$ 中的向量，$H_{\gamma_{D_i}}$ 的读数趋于 $b$，由单调性与固定横窗即可。再送 $D_0\to\infty$，(5) 证明在 $\mathcal C$ 的压缩上
$$
       \lim_i A_{N_i,D_i}(h\gamma)=\rho_0(h(\xi)) .
$$
此处及下文，$A$ 的极限均为共同能带的矩阵元极限。实际上对任意光滑紧支 $F$，
$$
       \boxed{\quad
       \lim_i A_{N_i,D_i}(F)=\rho_0(F(\xi,0)) .
       \quad}                                                       \tag{6}
$$
确实各向量的极限为正分布，因而为正测度。取任意缩放的 $\gamma$，上述结果不变，故该测度的全部横向质量集中于 $z=0$，纵边际在有限 $\xi$ 上由上式确定。这里若原向量只在能量紧空间，先用共同能带做上述比较。也可用共同能量带的代表逼近，(4)–(5) 极限两边由 $b$ 带和固定测试上界控制，令逼近误差趋零，$\mathcal C$ 无需对每枚能量截断不变。

## 角剪切

将 (4) 上盖在原列以 $R_{\eta_i t_i}$ 共轭，由 (3)、(6) 得到 (1) 的右边多乘 $h(\xi)$ 的版本。$t_i$ 可换为 $t$，因有界参数下的测试在固定紧支内连续。送 $h\uparrow1$ 即得 (1)。左边的原列作用保持能量紧性，可由横荷的法向半阶图上盖及 $g_{D_i}$ 的一致一阶导数界得出，共轭转动在共同带上只改变能量固定倍率。亦可只在共同带之间取配对，再由
$$
     0\le\operatorname{Ad}U(R_{\eta_i t_i})H_{g_{D_i}}
         \le\|g\|_\infty
                     (b+\eta_i^2 t_i^2 a/2-\eta_i t_i k)
$$
延拓为序列空间的有界 $b$ 带压缩。该式与正性给出对 $C_0$ 的延拓。若有限两坐标的总质量为 $b$，则任一向量上，两份正测度的总质量分别至多 $b$ 和等于 $b$ 的对角元，由 (1) 必相等。此时尾紧，普通有界连续测试用紧窗截断即可。

**边界。** (1) 与 (6) 控制的是横坐标的有界连续测试，不能直接对 $y/D$ 或其平方读矩。极小权重的远端补偿仍可使真实方差在倾转后发散。

[null]: ../../20261211-ising-c4-05/action/null.md
