# 双磁端点的角窗传播与三分之二阶奇偶抵消

本端 ising-03，Lacia。2026-12-12 UTC。三维临界最近邻原题的一枚任意实际磁切线，沿用[奇偶稿 (1)–(4)](parity.md)及其候选前提。另用 02 [窄层稿 (3)–(4)](../../20261211-ising-c4-02-entropy/front/thin.md#低频圆盘中的指数衰减)与[固定稿 (5)–(6)](../../20261211-ising-c4-02-entropy/front/fixed.md#传播及-j-的正整数次幂)。三稿采用的本机 Git blob 依次为 73bba5fb、17dd4da5、8a81d2d2。下文把奇偶稿中 $\alpha<1/2$ 的限制改为 $\alpha<2/3$，并给出独立的双磁内段传播式。未消去无号读数。

## 结论

依旧记 $0<r_-\le r=z-y\le r_+$，$\ell=Y-y$，$M>0$，$J=MS$，且
$$
    D_R=(1+M^2/R^2)^{1/2},\qquad
    d_R=1-D_R^{-2},\qquad B_R=2J/(R^2+M^2),\qquad A=2S/M .
$$
取 $R\ge2$，$\delta=R^{-\alpha}$。$\eta$ 允许随 $R$ 变化，支在同一对正距横窗内，下文常数只收取其 $L^2$ 上盖。以下的 $O(R^{-\infty})$ 表示对每个 $N>0$ 是 $O_N(R^{-N})$。记 $b_{\eta,H}(0)$ 如奇偶稿，允许 $H=H_R(r,\ell)$。$V_R$ 满足该稿短长度条件。这里更一般地允许 $\|D_RV_R\|$ 为 $R$ 的固定幂上盖，仍要求对于任一 $\epsilon>0$ 可在该图以 $O(R^{-\infty})$ 的误差换成支于 $\Lambda\le R^{-1+\epsilon}$ 的向量。

先取
$$
             0<\alpha<2,\qquad 0\le\gamma<1-\alpha/2 .
$$
设 $p_R(b,d)$ 在整个实平面的每个固定紧集上光滑，且
$\|\partial^j p_R\|_\infty\le C_j R^{\gamma j}$，这里可只在一个共同足够大的矩形上检验导数，但要求全轴零阶一致有界。对 $H_R$ 假设联合可测、在 $\ell$ 上光滑，支在 $\delta\le\ell\le r-\delta$，并存在 $0\le\lambda<1$ 使每个固定 $j\ge0$ 有
$$
  \sup_{r,t}\left|
       \partial_t^j H_R\left(r,\frac{r+2\delta}{2}(1-\cos t)-\delta\right)
                       \right|\le C_j R^{\lambda j}.
$$
则
$$
 \boxed{\qquad
       \left\langle b_{\eta,H_R}(0),p_R(B_R,d_R)V_R\right\rangle
                         =O(R^{-\infty}).
       \qquad}                                                      \tag{1}
$$
例子是端点宽度 $\delta$ 的固定形状光滑过渡窗之积，再乘 $e^{iq\ell}$，$|q|\le R^\rho$，任意 $\rho<1$。在每个过渡段上 $|\sin t|\lesssim\sqrt\delta$，故可取 $\lambda=\max(\alpha/2,\rho)$。此处及下文对有限个参数有共同上盖时，结论一致。

再取 $0<\alpha<2/3$，$p_R$ 满足奇偶稿所给的紧支、正带及 $\gamma=\alpha$ 的导数条件。取任一固定光滑实紧窗 $\chi$ 支在 $(-1,1)$，零附近为一，写 $b_R^{\rm L}=b_{\eta,\chi(\,\cdot\,/\delta)}(0)$。有
$$
 \boxed{\begin{aligned}
 A\le r-4\delta\quad &\Longrightarrow\quad
    \left\langle(-1)^S b_R^{\rm L},p_R(B_R,d_R)V_R\right\rangle
                                    =O(R^{-\infty}),\\
 A\ge r+4\delta\quad &\Longrightarrow\quad
    \|D_R^{-1}\bar p_R(B_R,d_R)b_R^{\rm L}\|=O(R^{-\infty}).
 \end{aligned}}                                                     \tag{2}
$$
不等式要求对测试支撑上的每个 $r$、乘子支撑上的每个 $A=b/d$ 同时成立。这里不要求 $\chi$ 的 Gevrey 性。上行中的奇偶号仍然必要于现有证明。若把乘子支撑换到固定的负 $A$ 紧段而仍要求 $d_R\ge c>0$，第二行右侧也成立，因反射后的位移把测试送过线段右端。

## 端点处指数小的多项式

为证 (1)，取
$$
  \gamma<\nu<1-\alpha/2,\qquad
       n=\lfloor R^\nu\rfloor,\qquad m=\lceil n\log^2(2+R)\rceil .
$$
在区间 $I_r=[-\delta,r+\delta]$ 上按 $\ell=(r+2\delta)(1-\cos t)/2-\delta$ 作余弦展开。先把 $H_R$ 逼近为次数 $\le R^{\lambda'}$ 的 $\ell$ 多项式 $P_0$，任取 $\lambda<\lambda'<1$。任意固定阶的 $\ell$ 导数误差为 $O(R^{-\infty})$。确实第 $k$ 个系数上盖为 $C_L(R^\lambda/k)^L$，而余弦对应的 Chebyshev 多项式在该区间的 $j$ 阶导数至多 $C_j(1+k)^{2j}$，由 Markov 多项式不等式逐次应用即可。

另有实多项式 $P_1$，次数 $O(m/\sqrt\delta)$，在 $I_r$ 的值在 $[0,1]$ 内，且
$$
   |P_1|\le C e^{-c m}\quad(\ell\le\delta/4
                       \ \text{或}\ r-\ell\le\delta/4),\qquad
   |1-P_1|\le C e^{-c m}\quad(\delta\le\ell\le r-\delta).             \tag{3}
$$
在 $t$ 圆上取 $\delta/2\le\ell\le r-\delta/2$ 的指示函数，与积分归一的
$$
              \left(\frac{\sin(Kt/2)}{K\sin(t/2)}\right)^{2m},
                     \qquad K=\lceil C_0/\sqrt\delta\rceil
$$
作卷积。结果是次数 $\le m(K-1)$ 的实偶三角多项式。两种读数段与相应跳点的圆距离至少 $c_0\sqrt\delta$。选 $C_0$ 足够大，超过此距离时括号的绝对值至多 $1/2$，而未归一化核的积分至少为 $c/(K\sqrt m)$，从 $|t|\le1/(K\sqrt m)$ 的 Taylor 界即可看出。这就给 (3)。

令 $P=P_0 P_1$，次数 $L=o(R)$，因 $\nu+\alpha/2<1$。上确界在 $I_r$ 一致有界。由 Markov 不等式分别在 (3) 的各段上使用，$P-H_R$ 在整个 $I_r$ 的每一固定阶 $\ell$ 导数均为 $O(R^{-\infty})$。具体在中段写成 $(P_0-H_R)P_1+H_R(P_1-1)$，其余段 $H_R=0$，直接用第一项。取固定二阶 Gevrey 窗 $\omega$，在 $[-1/16,1/16]$ 为一、支在 $(-1/8,1/8)$。写
$$
    E(r,\ell)=P(r,\ell)\big(\omega(\ell/\delta)+\omega((r-\ell)/\delta)\big),
                 \qquad H_*=P-E .
$$
对 $0\le k\le 2n+10$，在 $E$ 的两个支撑段分别用 (3) 的小量和 Markov 不等式，再用 Leibniz 公式，有
$$
                 \|\partial_\ell^k E\|_\infty
                               \le C e^{-cm+C(k+1)\log R}.         \tag{4}
$$
每次导数付出的 $L^2/\delta$ 以及 Gevrey 因子在此次数范围只增加所写指数。$H_*$ 在 $[0,r]$ 的两端均精确消失于宽度 $\delta/16$ 的邻域。

对一份 $\ell$ 紧支窗作 Fourier 展开，系数可以依赖 $r$，吸入 $\eta$。由奇偶稿 (3) 后的实频上盖，两次以上固定阶分部足以把上述逼近传到 $D_R^{-1}$ 图。具体对 $P,H_*$ 或差乘以在 $[0,r]$ 的邻域为一、限制至 $I_r$ 内的光滑窗，其固定阶导数费用至多为 $R$ 的固定幂。由磁波线段支撑没有改变读取。于是
$$
       \|D_R^{-1}b_{\eta,H_*}(0)\|\le CR^{C_1},\qquad
       \|D_R^{-1}(b_{\eta,H_*}(0)-b_{\eta,H_R}(0))\|
                                            =O(R^{-\infty}).        \tag{5}
$$
$E$ 本身可视为实轴紧支窗。每份联合窗在固定 $R$ 时均可先对 $\ell$ 作 Fourier 展开，此时各阶导数上盖对 $r$ 一致。对 $\eta$ 乘入相应系数后的 $L^2$ 输入，可按实频上盖由光滑输入逼近。故线段支撑以及光滑的读数乘子替换沿用光滑测试的版本。把高角谱估计留到逼近之后，是为了使 (4) 能支付增长阶数的代价。

## 高角谱上盖

记 $u=b_{\eta,H_*}(0)$。取足够大的固定 $D>0$。对 $0\le j\le n$，
$$
  \left\|D_R^{-1}\mathbf1_{\{|B_R|>D\}}\, B_R^j u\right\|
                 \le C e^{-c R}+C e^{-cm+C(n+1)\log R} .           \tag{6}
$$
先看 $P$。在 $I_r$ 上由余弦系数及 Chebyshev 递推，按 $\ell$ 的幂系数绝对和不超过 $e^{C(L+1)}$，对 $r$ 一致。对 $T\ge R$，$a\ge C_2 T$ 的整数 $a$，在 $\{M\le T,|S|\ge a\}$ 上按窄层稿 (4)，原波 $b_\eta(z)$ 在半径 $c_2 a$ 圆盘内范数不超过 $C e^{-c_3a}\|\eta\|_2$。对每一幂次 $\ell^k$，将相应系数吸入输入 $\eta$ 再取 $k$ 次导数，Cauchy 额外代价至多 $k!/(c_2 a)^k$。因 $k\le L=o(R)$，求和后仍有 $C e^{-c_3a/2}$ 的上盖。对 $M\le R$ 用 $T=R$，对 $T/2<M\le T$ 用 $T=2^lR,\ l\ge1$。$|B_R|\le4|S|/T$，故在 $|B_R|>D$ 上可从 $a\gtrsim DT$ 起按二倍自旋段求和，指数吸收 $(8a/T)^j$。这给 (6) 的第一项。

对于 $E$，先用实频原波的一般上盖
$$
   \|D_R^{-1}B_R^j b_\eta(q)\|
       \le C^{j+1}(R+|q|)^\theta(1+|q|/R)^j\|\eta\|_2
                           \qquad (0\le j\le n).                    \tag{7}
$$
确实在 $|B_R|\le C_4(1+|q|/R)$ 上直接用原波范数。其余带仍逐 $T$ 用上述二倍自旋段，此时 $a\gtrsim C_4 T(1+|q|/R)$，故 $q$ 在小圆盘内，仍有指数尾。对 $E$ 的 Fourier 系数使用 (4)，以 $j+3$ 次分部得绝对上盖
$$
          C(1+|q|)^{-j-3}e^{-cm+C(j+1)\log R}.
$$
与 (7) 合用即得 (6) 的第二项。对每个固定 $R$，$u$ 经任意偶 Schwartz 质量截断后在 $J$ 的全部幂域。对 $P$ 已由指数尾可见，对 $E$ 用 (7) 证明中的同一分段，任取固定 $j$ 再多取若干次分部即可。这里 $J=B_R(R^2+M^2)/2$。

## 有限传播

将 $\bar p_R$ 在 $[-D,D]\times[0,1]$ 上作每变量次数 $\le n$ 的余弦多项式逼近。固定阶分部给误差 $O(R^{-\infty})$，因为 $\gamma<\nu$。按幂展开的系数绝对和至多 $e^{C(n+1)}$。由 (5)–(6)，此逼近作用在 $u$ 上时于 $D_R^{-1}$ 图仍有任意逆幂精度。这里 $m\gtrsim n\log^2 R$ 正好足以吸收 (6) 的增长项。

按 02 固定稿 (5)，$X_0=G(a^2)\le\kappa$ 的剖面在双磁核上等于 $\ell(r-\ell)$，其中 $a(x)=x$ 于所需紧段、全轴上 $|a(x)|\le|x|$，且 $a$ 光滑紧支。于是 $u$ 在负阶图中支于 $\sqrt{X_0}\ge c\sqrt\delta$，即乘一枚支撑在所述区的光滑 $X_0$ 窗不变。因 $H_*$ 在端点有精确的零邻域，按线段乘子式即可。先将 $V_R$ 换为短长度向量，取 $\epsilon<1-\alpha/2$，该替换只用于原有界乘子。对每项 $B_R^j d_R^k$ 展开 $d_R^k=(1-D_R^{-2})^k$，得到
$$
                    (2J/R^2)^j D_R^{-2(j+i)}
                               \qquad (0\le i\le k\le n) .
$$
在 $j+i>0$ 时按 02 固定稿 (6) 将质量乘子的余弦时间截在 $|t|\le c' R\sqrt\delta$，质量自变量为 $M/R$。由 (5)–(6) 给出的 $\|D_R^{-1}B_R^j u\|\le R^{C_1}e^{C(n+1)}$，所有截断误差连同展开系数的总和至多
$$
                 C R^{C_5}\exp[-c'' R\sqrt\delta+C(n+1)\log(2+n)] ,
$$
是任意逆幂小。截短部分及 $j=i=0$ 项与短长度配对均为零。具体在时间侧先作任意小偶卷积磨光，用 $X_0$ 的平方根有限传播及 $J$ 的整数次保持支撑，再由谱支配收敛解限。所需固定阶域在 (7) 后已经核验。这就证明 (1)。

## 反射的位移

现在取 $\alpha<2/3$ 及
$$
                  \alpha<\rho<\min(2/3,1-\alpha/2).
$$
按奇偶稿 (3)–(4) 积 $\chi$ 的 Fourier 权，将 $|q|>R^\rho$ 部分去掉。光滑紧窗的迅降已经足够。其余部分 $M\gtrsim R$ 且 $3\rho<2$，故以 $e^{iqA}$ 乘任意长的 Taylor 展开替代相位，在每个有限项中把 $q$ 积分恢复到全轴。自变量仍为 $r-A-\ell$。因此在 $A\ge r+4\delta$ 或固定负 $A$ 紧段情形，用线段支撑立即得到上述图上盖。

在 $c\le A\le r-4\delta$ 情形，每个有限项均支在 $3\delta\le\ell\le r-c/2$。如奇偶稿所证，可在 $b_{e^{-iqr}\eta}(-q)$ 上插一枚两端宽度 $\delta$ 的光滑过渡窗，在 $2\delta\le\ell\le r-2\delta$ 为一、支在 $\delta\le\ell\le r-\delta$。插窗后再将 $|q|>R^\rho$ 部分删去，代价由 Fourier 乘子上盖支付。对每个余下 $q$ 应用 (1)，把 $e^{iq\ell}$ 吸入 $H_R$，把 $e^{iqA}$ 和固定谱幂吸入 $\bar p_R$。具体多出的幂为 $A^a M^{-2i}$，在此谱带上写成 $(b/d)^a R^{-2i}((1-d)/d)^i$。这只需要 (1) 中的 $\gamma=\rho$，而 $q$ 的固定幂在积分中至多付多项式。故得 (2)。

此处的三分之二同时受两项余量限制。小角 Taylor 需要 $|q|^3/M^2\to0$，截断质量传播需要多项式次数小于 $R\sqrt\delta$ 的幂次。两项在所用证明中于 $\delta=R^{-2/3}$ 同时到达边界。没有断言该尺度内的实际读数有极限或消失。
