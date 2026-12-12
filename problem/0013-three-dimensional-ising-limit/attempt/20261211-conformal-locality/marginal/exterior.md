# 分离的外磁窗与远剖面的一阶法向作用

逐条实际切线。采用[磁点 (1)–(5)](../shellflux/point.md)、[热增益 (1)–(7)](../shellflux/gain.md)、[法向涂抹 (1)–(7)](../shellflux/normal.md)、[外窗近处 (1)–(3)](../shellflux/outside.md)、[负转移 (1)–(8)](negative.md)及其候选输入。$E=1+a+b$，$\mathcal E_s=\operatorname{Dom}E^s$，$\delta_\pm$ 如法向稿。内积对第二槽线性。

## 结论

令 $A_\epsilon^\sigma$ 为法向稿的复涂抹，内窗 $f(z)h(w)$，外窗 $C=T_l$ 采用外窗稿的实 $l(v,y)$。两个横向支撑相距正。要求 $g$ 在内窗横向支撑的邻域为零，在其他位置任取，特别可同时避开外窗。选另一个有界光滑剖面 $\chi$，各阶导数有界，$0\le\chi\le1$，在外窗横向支撑上为一，在内窗横向支撑的邻域为零。记
$$
                 L=H_\chi=bG_\chi,\qquad 0\le L\le b .
$$
给定 $0<c<R$，取
$$
       \mathbf1_{b\le R,\ L\ge c}\xi=\xi,\qquad
       \xi\in \mathcal E_r,\qquad \delta_+/2<r\le1/2.
$$
以 $\widetilde A_\epsilon^\sigma$ 表在 $A_\epsilon^\sigma$ 的法向变量 $u$ 上乘实光滑紧支窗 $\chi_0$，在零附近恒一，支撑足够小以满足[外窗稿 (3)](../shellflux/outside.md#法向近处)的两项类空条件。则有
$$
 \boxed{\begin{aligned}
   \langle C\xi,A_\epsilon^\sigma\Omega\rangle&=o(1),\\
   \langle(\widetilde A_\epsilon^\sigma)^*\xi,C\Omega\rangle&=o(1),\\
   \langle(A_\epsilon^\sigma)^*\xi,C\Omega\rangle&=o(1)
                                            &&(r=1/2).
 \end{aligned}}                                                     \tag{1}
$$
各式所需配对及 $r<1/2$ 时次行的连续延拓见下文。若 $\int h=0$，可将所有 $o(1)$ 换为
$$
           O\big(\epsilon^\eta\|E^r\xi\|\big),
                \qquad 0<\eta<(3-4\beta)/10.                         \tag{2}
$$
未要求 $\xi$ 属于 $a$ 的紧能带。因 $\delta_+/2<(1-\beta)/2$，前两行可取 $r$ 严格小于 $(1-\beta)/2$。一般 $h$ 时这里只给固定 $\xi$ 的收敛。

## 真空波的普通范数

令 $\Xi$ 为内磁窗在真空上的波，$V_g=e^{iH_g}$，设
$$
          U(u)=u^{-1}(V_g-1)e^{-ua}\Xi,\qquad u>0 .
$$
由于 $g$ 在内窗上为零，按[法向稿 (1)](../shellflux/normal.md)有
$$
           A_\epsilon^\sigma\Omega
                  =-6i\int_0^\infty \frac{t\,U(\epsilon t)}{(1+t)^4}dt .
                                                                    \tag{3}
$$
在 $b$ 纤维置 $\tau=u/(2b)$，则该式所用的波按 $Y$ 坐标写为
$$
      U(u)(b,Y)=
          \widehat h_+(b)\,\frac{e^{ibG_g(Y)}-1}{2b\tau}
                        (e^{\tau\partial_Y^2}f)(Y)\, j_\tau .
$$
$\widehat h_+(b)=\int e^{ibw}h(w)\,dw$，$j_\tau=J_X[e^{-\tau N^2}]$。在 $L^2(dY;\mathcal K_X)$ 的范数满足
$$
         \|U(u)(b)\|
        \le C|\widehat h_+(b)|
          \begin{cases}
              \tau^\eta,&0<\tau\le1,\\
              \tau^{-1-\delta_-/2},&\tau\ge1 .
          \end{cases}                                               \tag{4}
$$
确实有 $|e^{ibG_g}-1|\le b|G_g|$。在内窗的固定小邻域，$g=g''=0$，故[热增益 (2)](../shellflux/gain.md)给 $\|G_g(Y) j_\tau\|\le C\tau^{1+\eta}$。其余位置由横向 Gaussian 的任意次快降及 $\|j_\tau\|\le C\tau^{-\delta_+/2}$ 处理。大 $\tau$ 的上盖直接用 $\|j_\tau\|\le C\tau^{-\delta_-/2}$。

按 $db/b$ 积分即知 $\|U(u)\|\le C$。在每个 $b\ge b_0>0$ 上限制后范数为 $O_{b_0}(u^\eta)$，若 $\widehat h_+(0)=0$ 则全范数已有此上盖。因真空分量为零且真空以外无 $b=0$ 谱，(3) 在普通 Hilbert 空间弱趋零，零均值时强范数至多 $C\epsilon^\eta$。全部估计只用 $g$ 的内窗消失和 $b$ 向的一维测度。

## $L$ 的正下限部分

取 $\rho\in C_c^\infty((-c/2,c/2))$，在零附近恒一。对每个 $0\le s<1/2$，
$$
         \|E^s(1-\rho(L))A_\epsilon^\sigma\Omega\|
                                        \le C_s \epsilon^2 .         \tag{5}
$$
在 $0<u\le1$ 时，先证 $\|(1-\rho(L))U(u)\|=O_n(u^n)$，任意 $n$ 可取。由于 $L\le b$，只需 $b$ 有固定正下限。$L$ 和 $V_g$ 强对易。在内窗的固定小邻域，$\chi=\chi'=0$，故由内部零质心及二阶矩
$$
           0\le G_\chi(Y)\le C\Lambda^2,\qquad
              \|L^m j_\tau\|\le C_m b^m \tau^{m-\delta_+/2}
                    \quad(\tau\le1).
$$
末式用[热增益稿末节](../shellflux/gain.md#全部横向环带)的长度估计。此处 $L$ 固定 $b,Y$。用 $|1-\rho(L)|\le C_m L^m$ 且 $b\tau=u/2$。离开邻域后用横向 Gaussian 的任意次快降。除以 $u$ 仍能选 $m$ 支付任意幂，$b$ 上的多项式由 $\widehat h_+$ 支付。$\tau\ge1$ 与 $b$ 的固定正下限并存时 $u$ 已有固定正下限。

由点型稿的保图估计，$V_g$ 和 $\rho(L)$ 保持 $\mathcal E_{1/2}$，后者对 $e^{itL}$ 用傅里叶积分，其图界随 $t$ 至多线性。由同一纤维式，$e^{-ua}\Xi$ 的 $\mathcal E_{1/2}$ 范数在 $u\downarrow0$ 时只有多项式费用。具体 $a^{1/2}$ 先用半个阻尼付 $C u^{-1/2}$，剩余普通范数按 $\|j_{\tau/2}\|$ 的两端幂积分，$b\downarrow0$ 用 $\delta_->0$。对于 $u\ge1$ 可固定取 $u=1$ 的上盖。插值后得
$$
        \|E^s(1-\rho(L))U(u)\|
                  \le C_{s,n}\min(u^n,u^{-1}) .
$$
在 (3) 中取 $n>2$ 代入即得 (5)。

## 插入负转移

在 (5) 中取 $s<1/2$ 充分大，使 $s>\delta_+/2,\ r+s>\beta/2$。按[不同带 (8)](negative.md#任意转移的不同法向带)，$C\xi$ 是 $\mathcal E_{-s}$ 中的向量，故 (1) 首行的配对有定义，且 (5) 的部分费用至多 $C\epsilon^2\|E^r\xi\|$。剩余部分取负频磁窗 $C_-=T_{l_-}$，令
$$
    \widehat l_{-,+}(p,y)=\vartheta(p)\widehat l_+(p,y),\qquad
      \vartheta\in C_c^\infty((-\infty,0))
         \ \text{在}\ [-R,-c/2]\ \text{的邻域恒一}.
$$
则
$$
          \langle C\xi,\rho(L) A_\epsilon^\sigma\Omega\rangle
                   =\langle C_-\xi,\rho(L) A_\epsilon^\sigma\Omega\rangle .
                                                                    \tag{6}
$$
事实上由[磁点共轭 (1)](../shellflux/point.md)，$e^{itL} C e^{-itL}$ 恰将 $v$ 加 $t$，因为 $\chi$ 在整个外窗上为一。因此对其用 $\vartheta$ 的 Fourier 核作卷积等于 $C_-$，也等于在 $L$ 的转移上乘 $\vartheta$。输出 $L\in[0,c/2]$，输入 $L\in[c,R]$，所以没有改变矩阵元。核验支撑时可先取 $r=1/2$，两端的 $b$ 先截为有界带。$L$ 在此带是有界生成元，也在 $\mathcal E_{1/2}$ 有界，因为 $e^{itL}$ 在该图上为多项式增长群，且在 Hilbert 空间的频率限于紧集。具体在群参数上用频窗于紧集附近为一的 Schwartz 核卷积，所得等式由 Hilbert 空间传入图空间，可逐次微分。输入和输出在 $L$ 上各自的群轨道作为图值分布仍有同一频率支撑，因测试后为零可由 Hilbert 空间读出。两条轨道通过连续型配对，频率支撑在两紧集之差中，故可使用上述卷积。去掉第二槽的 $b$ 截断用 (8) 及 $\rho(L)$ 保图。最后用在 $[c,R]$ 邻域恒一的光滑 $L$ 窗乘紧 $a$ 逼近，可在稍大的频段内由 $r=1/2$ 传至任意所述 $r$。取稍大的段时仍在 $\vartheta$ 的平台内。

由[负转移 (5)](negative.md#共同频带的加强)，$C_-\xi$ 为普通 Hilbert 向量且范数至多 $C\|E^r\xi\|$。因此 (3)–(4) 的弱收敛或零均值时的强上盖恰给 (1) 首行及其 (2)。

## 放回外磁窗

当 $r=1/2$ 时，$b$ 有界保证 $\xi$ 在[外窗稿](../shellflux/outside.md)的 $\mathcal X$ 中，该稿 (1) 及其近处证明直接给 (1) 余下两行。对较低 $r$，仅在近处使用精确交换，
$$
             \langle(\widetilde A_\epsilon^\sigma)^*\xi,C\Omega\rangle
                   =\langle C\xi,\widetilde A_\epsilon^\sigma\Omega\rangle .
$$
先对 $r=1/2$ 使用。按外窗稿 (2) 后的真空图上盖，$\widetilde A_\epsilon^\sigma\Omega-A_\epsilon^\sigma\Omega$ 在 $\mathcal E_{1/2}$ 范数为 $O(\epsilon^2)$。故右端由 (8) 连续延至 $\mathcal E_r$ 的 $b$ 带，且只付 $O(\epsilon^2\|E^r\xi\|)$ 的差。此式给 (1) 次行中所说的连续延拓。没有将一般 $r<1/2$ 的 $\xi$ 直接送入 $(A_\epsilon^\sigma)^*$ 的算子域，也未将 $L\ge c$ 条件删去。
