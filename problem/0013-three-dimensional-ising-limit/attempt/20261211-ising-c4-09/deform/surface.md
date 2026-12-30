# 扣除体积项后的低阶零点读数

沿用[体积项](volume.md)及[平台指数抵消](plateau.md)的原格和候选输入。这里取有限个互不交半开轴平行盒的并 $A$，边长和位置固定。允许接面。$A_R=\{j:j/R\in A\}$，$u_R$ 仍取同一固定非负非零光滑探针的方差一磁单位。记
$$
   U_R(A)=u_R R^{-3}\sum_{j\in A_R}\sigma_j,\quad
   D_R(A,t)=|A_R|\pi(tu_R/R^3)-\log E e^{tU_R(A)},
$$
其中 $\pi$ 为真实格上的单位体积齐次对数配分差。使用未对每个盒各自再作方差归一的零点 $y_n(A)$，即 $E\exp(\mathrm i y_n U_R(A))=0$。令 $q_-=3/[2(3-\alpha)]$。

## 结论

对每个 $1/2<q<q_-$ 有
$$
 \boxed{\quad
   \frac2{A_q}|A_R|\left(\frac{u_R}{R^3}\right)^{2q}
               \int_0^\infty\pi(h)h^{-1-2q}\,dh
               -\sum_n y_n(A)^{-2q}
    =\frac2{A_q}\int_0^\infty D_R(A,t)t^{-1-2q}\,dt .\quad}          \tag{1}
$$
$A_q=\int_0^\infty\log(1+x)x^{-1-q}dx$。右边一致有界，在任一磁切线列上有极限。两大项分别在 $R\to\infty$ 时发散。若对所有上述盒并及某个开区间内的所有 $q\in(1/2,q_-)$，差值在全部实宽度上收敛，则有 Comparator C。反向也成立。这里的实际格距收敛仍待证明。

## 两端的可积界

设 $H=t u_R/R^3$，$h>0$ 小时用 $s(h)=(h m(h))^{-1/3}$，$m(h)$ 为全格齐次磁化。记 $\gamma=3/(3-\alpha)$，$\rho=2/(3-\beta)<1$。有
$$
        0\le D_R(A,t)\le C_A
                \begin{cases}t^\gamma&0<t\le1,\\
                               t^\rho&t\ge1 .
                \end{cases}                                        \tag{2}
$$
事实上 $\pi(H)=\int_0^H m(h)\,dh$，可在自由盒积分各站磁化后取极限，齐次场下离壁距离趋无穷的自由盒磁化由中心小盒和全格夹逼。由 FKG，$D_R$ 是逐站齐次磁化减仅在 $A_R$ 加同一场的磁化之差对 $0<h<H$ 的积分。小 $t$ 用 $H\asymp t/(R^3g_R)$，$m(H)\asymp g_{s(H)}$，故 $R^3 H m(H)\asymp (R/s(H))^3\lesssim t^\gamma$。最后一步在 $s\ge R$ 用滑动幂，在 $s<R$ 且 $t\le1$ 时两尺度可比。

固定一个小 $h$，按站点在所属单盒内离壁的深度 $r$ 分层。每层至多 $C_A R^2$ 站。$r<Cs(h)$ 时每站差至多 $m(h)$。$r\ge Cs(h)$ 时由[平台稿的正场环带估计](plateau.md#平台中央的两个远端误差)至多 $C m(h)e^{-cr/s(h)}$，只需在内壁读磁化。于是总差至多 $C_A R^2s(h)m(h)$。积分时 $h s(h)m(h)=s(h)^{-2}$。对 $h\le H$ 有 $s(h)^{-2}\lesssim s(H)^{-2}(h/H)^{2/(3-\alpha)}$，故
$$
             D_R(A,t)\le C_A(R/s(H))^2\lesssim C_A t^\rho
                    \qquad(t\ge1,\ H\text{ 小}).                   \tag{3}
$$
这里最后一步在 $s(H)\le R$ 用 $t\gtrsim(R/s(H))^{3-\beta}$。若 $H$ 已超过固定小常数 $H_0$，对所有 $h\ge H_0$ 用固定尺度环带估计，差至多 $C e^{-cr}$。另一方面给定邻居时单点有效场至少 $h-6\beta_c$，也有差至多 $C e^{-2h}$。两界取几何平均后可积可和，剩余总费用 $O_A(R^2)$。因 $t\gtrsim R^{3-\beta}$，仍得 (2)。

## 切线与恢复

(1) 由[熵稿 (5)](entropy.md)的正积分换元直接得到。体积项按 $u_R\gtrsim R^\alpha$ 发散，余项由 (2) 一致可积。沿磁切线 $X$，盒窗读数收敛到 $X(\mathbf1_A)$，近边界的格胞误差可由二点行和与 Wick 估计传递。固定 $t>0$，还有
$$
       R^3\pi(tu_R/R^3)\longrightarrow
          \pi_X(t):=\lim_{L\to\infty} L^{-3}
                       \log E e^{tX(\mathbf1_{[0,L)^3})}.          \tag{4}
$$
取单个边长 $L\ge1$ 的盒，在 (3) 分层时每层站数至多 $C L^2R^2$，故体积平均误差至多 $C_t/L$，对每个固定 $t$ 及充分大 $R$ 有效。$R^3\pi(tu_R/R^3)$ 对固定 $t$ 有界，沿给定磁切线列的任意两聚点之差至多 $2C_t/L$。送 $L$ 至无穷即得 (4)。由 (2) 支配收敛，(1) 右端极限就是用 $D_X(A,t)=|A|\pi_X(t)-\log E e^{tX(\mathbf1_A)}$ 替代的积分。

若各差值收敛，对任意两枚切线 $X,Y$，$D_X-D_Y$ 的 Mellin 变换在相应的实开区间为零。(2) 给该变换在 $\rho<2\Re q<\gamma$ 全纯。由恒等定理，再在一条竖线上用 $\log t$ 坐标的 Fourier 唯一性，得 $D_X(A,t)=D_Y(A,t)$ 对每个 $t>0$ 成立。取边长 $\epsilon$ 的小盒，$0\le\log E e^{tX(\mathbf1_A)}\lesssim_t \epsilon^{6-2\beta}$，由二点界与 Wick 估计。除以体积再送 $\epsilon\downarrow0$，得 $\pi_X(t)=\pi_Y(t)$。故所有盒并的指示磁窗同律。

给定非负光滑紧支窗 $0\le f\le1$，在细分小盒中用相同体积分数的一片子盒替代 $f$，得到指标函数 $f_l$。它们在共同紧盒内弱收敛到 $f$，且两份切线下 $X(f_l-f)$、$Y(f_l-f)$ 均趋于均方零。确实二点核在对角距离小于 $\delta$ 的费用至多 $C\delta^{3-2\beta}$，余下用连续核逼近或有限个乘积函数逼近。由此任一非负试验窗同律。对有限组非负窗取正线性组合，再由指数矩解析性得联合律及全部混合矩。任意紧支有号窗可写成两个非负光滑窗之差。最后用[紧性、矩与换单位](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)完成条件推导。
