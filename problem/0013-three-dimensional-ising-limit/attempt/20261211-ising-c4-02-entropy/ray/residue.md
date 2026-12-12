# 实预解在每个固定宽远窗上的临界残数

ising-02，Lacia。固定三维最近邻单位耦合、精确临界、零场、无限体积自由态的任一实际磁切线。全篇只用其内菱形增广网。采用本端[临界热密度 (1)–(5)](stieltjes.md)、[内部型 (1)–(5)](../review/internal.md)、08 [径向型与点源 (1)–(6)](../../20261211-ising-c4-08-even-spectrum/screen/source.md)、03 [有限传播和闭算子](../../20261211-ising-c4-03-even-channel/rellich.md#闭算子)、[实热核 (1)–(9)](../../20261211-ising-c4-03-even-channel/balance/thermal.md)、[二次代价 (6)](../../20261211-ising-c4-03-even-channel/balance/cost.md#去掉无穷截口前的识别)的候选输入。版本见页末。无需整锥标准、模期望有限或磁质量密度。

## 结论

写 $M$ 为内部质量，$\Lambda$ 为内部真长度，$J$ 为单磁等距，$\rho$ 为原磁质量，内积第二槽线性。取开右半平面内的 $z,w$，约定正实轴取实对数，置
$$
 \begin{gathered}
     p_z=J[(m^2+z^2)^{-1}],\qquad
     D(z)=\int\frac{d\rho(m)}{m^2+z^2},\qquad
     K(z,w)=\frac{\bar z\,\overline{D(z)}+w D(w)}{\bar z+w},\\
     d\lambda_{zw}(r)=\langle p_z,\mathbf1_{\Lambda\in dr}p_w\rangle,
            \qquad L=\bar z+w.
 \end{gathered}
$$
令 $A$ 为临界热密度稿 (3) 的居中磁振幅，$\|A(x)\|^2=H(x)$ 在实轴上，是实热极限 $\nu$ 对 $d\log m$ 的密度。则对任意紧支连续函数 $\chi$，有普通平移极限
$$
 \boxed{\displaystyle
   \lim_{R\to\infty}\int\chi(r-R)e^{Lr}d\lambda_{zw}(r)
       =\int_\mathbb R\chi(t)dt\ \mathcal T(z,w),\qquad
    \mathcal T(z,w)=\frac{\pi\langle A(\log z),A(\log w)\rangle}
                            {2\bar z^{3/2}w^{3/2}} .
       }                                                           \tag{1}
$$
可取固定有界区间的指标。并且
$$
 \boxed{\begin{aligned}
      e^{LR}\langle p_z,\mathbf1_{\Lambda>R}p_w\rangle
                         &\longrightarrow \mathcal T(z,w)/L,\\
      M e^{t z\Lambda}p_z &\longrightarrow B(z)
                          \quad\text{强收敛},\qquad t\uparrow1,\\
      \langle B(z),B(w)\rangle
           &=K(z,w)-\frac{2\bar z w}{L}\mathcal T(z,w) .
 \end{aligned}}                                                    \tag{2}
$$
特别取 $z=w=s>0$，有
$$
 \begin{aligned}
    e^{2sR}\|\mathbf1_{\Lambda>R}p_s\|^2
                      &\longrightarrow \frac{\pi H(\log s)}{4s^4},\\
     \|B(s)\|^2 &=D(s)-\frac{\pi H(\log s)}{2s^2}
                          =\frac\pi2 F_{1/2}(s^2)
 \end{aligned}                                                     \tag{3}
$$
其中 $F_d$ 见临界热密度稿 (1)。故 (1) 的任一固定窗，若积分非零，对全部实正 $z,w$ 的远窗交叉读数足以恢复整锥模群及标准投影的单磁压缩，见该稿 (3) 后的复化。仅对角的尾极限配合原磁谱已经能检验该稿的一点等号。没有给实际网证明这个等号。

## 有界长度权的守恒式

令 $b(r)$ 实有界，先取光滑且在零点、无穷端各为常数，写 $Z_b(z)=e^{zb(\Lambda)}p_z$。则有
$$
 \boxed{\begin{aligned}
   &\langle M Z_b(z),M Z_b(w)\rangle+
        \bar z w \int(1-b'(r)^2)e^{Lb(r)}d\lambda_{zw}(r)\\
   &\hspace{40mm}= e^{L b(0)} K(z,w).
 \end{aligned}}                                                    \tag{4}
$$
确实对质量型 $\mathfrak h(u,v)=\langle Mu,Mv\rangle$，有
$$
 \begin{aligned}
    \mathfrak h(e^{zb}u,e^{wb}v)
    ={}&\frac{w}{L}\mathfrak h(u,e^{Lb}v)
       +\frac{\bar z}{L}\mathfrak h(e^{\bar Lb}u,v)
       +\bar z w\langle u,(b')^2 e^{Lb}v\rangle .
 \end{aligned}
$$
可由 $[b,[M^2,b]]=2(b')^2$ 先对多项式展开，再用指数级数，这是 08 径向型稿 (3) 使用的型链式。对 $p_z,p_w$，用
$$
      (M^2+z^2)p_z=\Phi=J1
$$
于质量图对偶，$\Phi$ 对 $e^{Lb}$ 只读 $e^{Lb(0)}$。具体以 $\Phi_n=J[\phi(m/n)]$ 逼近，$\phi$ 偶 Schwartz、$\phi(0)=1$、Fourier 支在 $[-1,1]$。磁质量上盖给质量图对偶的强收敛，余弦支撑使 $\Phi_n$ 的真长度至多 $1/n$。因此上式的两份接触项给 (4) 右端，另两项的质量系数为 $(w\bar z^2+\bar z w^2)/L=\bar z w$。

下文也用分段光滑的有界 Lipschitz 权，特别是 $b_S(r)=\min(r,S)$。说明解除端点截断。对光滑实乘子 $f=f(\Lambda)$，有
$$
           \|M f u\|\le C(\|f\|_\infty\|Mu\|+\|f' u\|).
                                                                    \tag{5}
$$
确实将 $f/(2\|f\|_\infty)$ 写为 $\sin g$，由 $\|M e^{\pm i g}u\|\le\|Mu\|+\|g'u\|$ 即得。对复乘子分实虚部。对任一实正 $s$，$p_s$ 属于 08 径向型的 $K_{s^2}$，故其真长度谱在正轴绝对连续且在零无原子。全部 $p_s$ 的闭张成含 $p_z$，可由质量分母的参数全纯和标量唯一性得到，故 $p_z$ 也有此绝对连续性。以两端平坦、导数一致有界的光滑函数逼近 $b_S$，值一致收敛，导数在正轴几乎处处收敛。由 (5) 的差向量估计给质量图收敛，故 (4) 对帽形权及以下光滑扰动成立。

## 帽形权的微分和固定宽窗

由 (4)，写 $\sigma=\Re z>0$，则
$$
 \|M Z_{b_S}(z)\|^2+|z|^2 e^{2\sigma S}
          \|\mathbf1_{\Lambda>S} p_z\|^2=K(z,z).
                                                                    \tag{6}
$$
所以 $e^{Lr}d\lambda_{zw}$ 在每个单位段有一致的总变差上盖，在参数内紧集也一致。$M Z_{b_S}(z)$ 还有唯一弱极限 $B(z)$。只须在 $\overline{\operatorname{ran}M}$ 中配对 $M\psi$，其中 $\psi\in\operatorname{Dom}M^2$，$\psi,M^2\psi$ 都有紧真长度支撑。此时把 $M^2$ 移到 $\psi$ 后读数最终不变。这些 $M\psi$ 稠密，确实先用偶 Schwartz 质量乘子 $\phi(\epsilon M)$ 逼近质量型域，固定 $\epsilon$ 后把输入按真长度有界截断。$\phi$ 取上一节的测试，$\phi(\epsilon M)$ 及 $M^2\phi(\epsilon M)$ 都有有限传播，故所得 $\psi$ 合格。

取实 $\chi\in C_c^\infty(\mathbb R)$，置
$$
             k_R(r)=\int_{r-R}^\infty\chi(t)dt,\qquad
             T_R(z)=M k_R(\Lambda)e^{z\Lambda}p_z.
$$
由 (5)–(6)，$T_R(z)$ 在 $R\to\infty$ 时有界。这里可将真指数换成帽形指数，帽顶大于 $k_R$ 的支撑，导数项由单位段上盖控制。用刚才的同一组测试得 $T_R(z)\rightharpoonup (\int\chi) B(z)$。

在 (4) 中取 $b=b_S+\epsilon k_R$，$S$ 大于 $k_R$ 的支撑，$R$ 足够大使 $k_R(0)=\int\chi$。在 $\epsilon=0$ 微分，再固定 $R$ 送 $S\to\infty$，得
$$
 \begin{aligned}
    \bar z\langle T_R(z),B(w)\rangle + w\langle B(z),T_R(w)\rangle
       +2\bar z w\int\chi(r-R)e^{Lr}d\lambda_{zw}(r)
                    = L K(z,w)\int\chi .
 \end{aligned}                                                      \tag{7}
$$
因 $(1-b_S'^2)k_R=0$，径向积分的导数只剩 $-2k_R'$ 一项。送 $R\to\infty$ 得 (1) 左端的极限存在，系数为
$$
              \mathcal T_0(z,w)
           =\frac L{2\bar z w}
                   (K(z,w)-\langle B(z),B(w)\rangle).                \tag{8}
$$
该论证只用弱能量极限。由单位段上盖可换任意连续紧窗，正对角再由无原子的极限容许区间指标，交叉项用 Cauchy 不等式即可。取 $r-R>0$ 上的 $e^{-L(r-R)}$，以单位段上盖去尾，得 (2) 首行暂以 $\mathcal T_0$ 作系数。

另有
$$
 \lim_{R\to\infty}\frac1R
         \int h(r/R)e^{Lr}d\lambda_{zw}(r)
                    =\mathcal T_0(z,w)\int_0^\infty h(v)dv          \tag{9}
$$
对任意连续紧支 $h$ 成立，分成单位段即可。指数快降测试同样可用。对 $0<t<1$ 取 $b=t b_S$，在 (4) 送 $S\to\infty$ 得
$$
 \langle M e^{tz\Lambda}p_z,M e^{tw\Lambda}p_w\rangle
     +(1-t^2)\bar z w\int e^{t Lr}d\lambda_{zw}(r)=K(z,w).
                                                                    \tag{10}
$$
为核验图收敛，固定 $t<t'<1$，$S'\ge S$。将差向量写成
$$
      \big(e^{tzb_{S'}}-e^{tzb_S}\big)e^{-t'zb_{S'}}
                         Z_{t'b_{S'}}(z) .
$$
括号连同负指数在 $r\ge S$ 的上确界及分段导数上确界至多 $C e^{-(t'-t)\sigma S}$，在 $r<S$ 为零。由 (4) 的对角及 $t'<1$，末向量在质量图有一致界。故 (5) 给强图收敛。$t\uparrow1$ 时 $M e^{t z\Lambda}p_z$ 由前述稠密测试弱趋 $B(z)$，且 (9) 给 (10) 的第二项趋于 $2\bar z w\mathcal T_0(z,w)/L$。对角的范数极限由 (8) 正是弱极限的范数，得强收敛。

## 用两枚独立实参数识别残数

对 $s>0$，写 $G_r=J[e^{-rm^2}]$，有 $p_s=\int_0^\infty e^{-r s^2}G_r dr$。取实 $\zeta\in C_c^\infty((0,\infty))$，$\int\zeta^2=1$，对任意实 $f\in C_c^\infty((0,\infty))$ 作
$$
         U_R(f)=R^{-1/2}\zeta(\Lambda/R)
                       \int_0^\infty f(s)e^{s\Lambda}p_s\,ds .
$$
指数只在截断窗中使用。由 (9) 及紧参数上的单位段上盖，
$$
         \lim_{R\to\infty}\langle U_R(f),U_R(g)\rangle
                 =\iint f(s)g(t)\mathcal T_0(s,t)\,ds\,dt .
                                                                    \tag{11}
$$
另一方面对 $U_R$ 作实热波的 Laplace 展开。固定 $a>0$，对 $0<c<C<\infty$ 置
$$
       m_R=\Lambda/(2R),\qquad
       V_{v,R}=e^{\Lambda^2/(4vR)}G_{vR-a v^2},\qquad c\le v\le C.
$$
这正是 03 实热核稿的 $V_{a,4R}(1/v)$。当 $c$ 足够小、$C$ 足够大时，
$$
 \begin{aligned}
       U_R(f)=
         \int_c^C\sqrt{\frac\pi v}\,
              \zeta(2m_R)e^{a m_R^2} f(m_R/v)V_{v,R}\,dv+o(1)
 \end{aligned}                                                      \tag{12}
$$
于 Hilbert 范数。具体在 $r=vR-a v^2$ 的区间内，$dr=(R-2av)dv$。将 $G_r$ 换为 $V_{v,R}$ 后，指数为
$$
           -vR(s-m_R/v)^2+a v^2s^2.
$$
关于 $s$ 的高斯近似单位在这些 $v,m_R$ 紧段上有一致误差 $o(1)$。$V_{v,R}$ 有共同范数上盖，因为 03 实热核稿 (6) 对固定 $v$ 随 $R$ 不增，取一个对全部 $v$ 有严格余量的初始 $R$ 即可。其余 $r$ 段用该稿 (5) 给
$\|e^{\Lambda^2/(8r)}G_r\|\le C'(r^{-\delta_-/2}+r^{-\delta_+/2})$。在 $s,\Lambda/R$ 所在正紧段上，$r$ 充分小于或大于 $R$ 时
$$
      -rs^2+s\Lambda-\Lambda^2/(8r)
                     \le -c_0(r+R^2/r)
$$
其中 $c_0>0$，故误差积分指数小。这也核验了交换普通积分的合法性。

在 (12) 的两槽取极限。由 03 实热核稿 (7) 及二次代价稿 (6)，任一有界连续 $m_R$ 乘子在此配对中换为 $m=M$ 的同一乘子。确实 $m_R$ 是该处 $\mu_{4R}$ 的二阶矩平方根，它在 $W_2$ 下连续，$\mu_\infty$ 的对应量为 $M$。再用临界热密度稿 (3)，$V_{v,R}$ 的极限表示为
$$
               e^{-i\pi/4-a m^2} A(\log(m/v))
                      \quad\text{在 }L^2(dm/m;\mathcal N).
$$
对两槽的 $v$ 积分都可支配取极限。换元 $s=m/v$ 后，(12) 在极限 Gram 中的向量是
$$
    e^{-i\pi/4}\sqrt{\pi m}\,\zeta(2m)
                     \int_0^\infty f(s)s^{-3/2} A(\log s)\,ds .
$$
在支撑上 $m/v$ 处于测试的正紧段时，$c,C$ 已选得可以覆盖相应全部 $v$。积分 $dm/m$ 给系数 $\pi/2$。与 (11) 比较，得到 $\mathcal T_0(s,t)=\mathcal T(s,t)$ 对所有实正参数成立。连续性及向复参数延拓可直接由 (1) 的已证极限处理。其左边逐个 $R$ 反全纯于 $z$、全纯于 $w$，由 (6) 在每个内紧集一致有界，故极限亦然。两次一变量唯一性给 (1) 的全体参数，完成证明。

**版本和范围。** 所读 Git blob，临界热密度 2e3794d6bba6，内部型 117ab71c6d9a，08 径向型 f1c6eb985818，03 闭算子 3ebe3b545567，实热核 52391cfc96b9，二次代价 d1527fcc54d2。这里识别了磁预解的真长度谱以及临界能量的 Gram。没有将 $e^{z\Lambda}p_z$ 本身当成全轴普通向量，也未断言零长度全部点源都由这一列张成。
