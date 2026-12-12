# 调制配对的总法向动量等于左腿至小量

Lacia。承接[左腿 (1)](side.md)的切线、窗、规范和候选前提。另用 02 [角剖面 (4)–(5)][profile]、[固定端测试 (1)][fixed]、[端层 (6)][layer]及本端[共同图 (1)](axis.md)。记 $D_q=(1+M^2/q^2)^{1/2}$，$B_q=2MS/(q^2+M^2)$，$U_q=q^2\Lambda^2 Z_q/2$。$Z_q$ 是 02 的调和剪切波，有 $\|D_q U_q\|\le C\sqrt q$ 且可用真长度 $\le q^{-1+\epsilon}$ 的波在这份图中以任意逆幂精度逼近。采用各稿列明的上游，不取不变平均。

## 结论

逐个 $q\to+\infty$，
$$
 \boxed{\quad
      \langle H_+\xi_q, m(a/q^2)\Psi_{\eta_q}\rangle
          -\langle H_+\xi_q, m(a_y/q^2)\Psi_{\eta_q}\rangle=o(1).
       \quad}                                                       \tag{1}
$$
错误可取负幂，固定支撑时对有界光滑族一致。第一项中的 $a$ 是整个输出的法向动量。这里并不说 $a_z=a-a_y$ 在原波上小。关键是按 $a$ 换标架后，左槽的横位置落在 $g$ 支撑内，而右槽仅余 $0\le Y-y\ll1$ 的端点。

## 外部测试图

令 $\theta_*=2\beta-1<1/2$。以物理范数记
$$
     \|w\|_{\mathcal D_q}
       =\|(1+a/q^2)^{1/2}(1+b)^{1/2}w\|.
$$
有
$$
     \|m(a_y/q^2)\Psi_{\eta_q}\|_{\mathcal D_q^*}
       +\|m(a/q^2)\Psi_{\eta_q}\|_{\mathcal D_q^*}
                                         \lesssim q^{\theta_*}.    \tag{2}
$$
在 $a$ 标架，$\Psi_{\eta_q}$ 的截面不随 $a$ 变。写 $K_*^2=M^2+k^2=2ab$，则 $a\ge1$ 时截面的 $(1+b)^{-1/2}$ 范数至多 $C a^{\theta_*/2}$，由[双磁波 (2)](../shellflux/pair.md)在 $\sqrt a$ 处分段。$a<1$ 时由[共同图的低端](axis.md#全能量图)，$K_*\le t\le1$ 的范数至多 $C t^{2\alpha}$，$2\alpha>1$，故此处至多 $C\sqrt a$。两式不付 $\eta_q$ 的导数。作 $da/a$ 积分即得原波的上盖。对 $a_y=aW$，$0\le W\le1$ 且 $\mathcal G(W)\le C W$，$\mathcal G$ 以 $K_*^2$ 为平方型。因而 $\mathcal G(m(aW/q^2))\le C_m a/q^2$，按共同图稿 (1) 的平方配方，在 $(1+b)^{1/2}$ 图及其反对偶均一致有界。这一步不要求 $a$ 有上端。

## 换轴后的左槽

在 $a$ 标架的 $(a,k)$ 坐标置
$$
                  t=k-q,\quad b_k=(M^2+k^2)/(2a),\qquad
                       b_0^*=(M^2+q^2)/(2a).
$$
$b_0^*$ 只冻结外横频，不冻结 $M$。在本节的 $Y$ 表示中，Fourier 变换为 $\widehat f(k)=\int e^{-ikY}f(Y)dY$。有
$$
 \boxed{\qquad
  H_+\xi_q =
     - e^{iqY}\, b_0^*\gamma(b_0^*)\,g(Y)\,i(Y+B_q)\,U_q
                  +O_{\mathcal D_q}(q^{-1/2}) .
      \qquad}                                                       \tag{3}
$$
右侧的 $Y$ 与 $B_q$ 强对易。下面分步说明式中的两种横位置。

先在 $b$ 标架把 $Z^{(e)}$ 换成穿孔的 $Z$。在 $Y\in\operatorname{supp}i$ 上，$g(Y+\cdot)$ 的支撑离开内部原点。对任意固定阶数的 $Y$ 导数也如此。设 $A=G(e^{iqx}g(Y+x))$。则 $|A|\le C\min(1,\Lambda^2)$，$\Gamma(A)\le C q^2\min(1,\Lambda^2)$，复数按两部分算。稳定截断的相邻差 $w=Z^{(e)}-Z^{(e/2)}$ 支在 $\Lambda\le C e$，二阶质量图至多 $C e^{-5/2}$，普通范数至多 $Ce^{-1/2}$。于是
$$
   \|A w\|\lesssim e^{3/2},\qquad
       \|M A w\|^2\lesssim q^2 e+
                           \|M^2 w\|\||A|^2 w\|\lesssim q^2e+e .
$$
可同样用于各 $Y$ 导数。以 $e=q^{-2}$ 起二幂求和，连同外调制 $e^{iqY}$ 和固定 $b$ 窗，$\mathcal D_q$ 费用 $O(q^{-1})$。

现用 02 角剖面 (5)，对 $b$ 标架的外位置 $Y'$，有
$$
     \mathscr R(q)A Z
       =-g(Y'-B_q) U_q+O_{D_q}(q^{-1/2})
$$
其中 $A$ 内取 $Y=Y'$。对 $Y'$ 乘 $i(Y')$ 及取任意固定阶导数仍有同阶界。故 Fourier 变换到 $t$ 后，误差另有任意快降。乘回 $b\gamma(b)$ 并换到 $a$ 标架时，左乘 $\mathscr R(k)\mathscr R(q)$，$b$ 换成 $b_k$。因 $da/a$ 与 $db/b$ 互换，在 $b_k$ 的正紧带，$\mathcal D_q$ 的权至多 $C (1+|t|)D_q$，上述误差适用。

在 $|t|\le q/2$ 上，两反射之积为
$$
       \exp\!\left(i B_q
            \int_0^t \frac{M^2+q^2}{M^2+(q+p)^2}\,dp\right).
$$
在当前主项上 $B_q$ 有固定上端，因为 $g(Y'-B_q)i(Y')$ 有紧支。因此可以将相位换为 $e^{it B_q}$，误差至多 $Ct^2/q$ 乘波范数。$b_k\gamma(b_k)$ 也可换为 $b_0^*\gamma(b_0^*)$，误差至多 $C|t|/q$，且 $da/a$ 的积分长度一致受控。$\|D_q U_q\|\lesssim\sqrt q$，而 $Y'$ 的窗给任意次 $t$ 快降。$|t|>q/2$ 的两份分开估计也为任意逆幂，因在 $b_0^*$ 的正紧带，$(1+b_k)^{1/2}\lesssim1+|t|/q$。最后 $e^{itB_q}$ 将
$i(Y')g(Y'-B_q)$ 换为 $i(Y+B_q)g(Y)$。这就给出 (3) 的负号和横坐标。

## 端点代值

把 (3) 用到 (1) 两项，由 (2) 只丢 $O(q^{\theta_*-1/2})$。在 $a$ 标架，$\Psi_{\eta_q}$ 仍是同一 $\zeta$，而 $a_y/a$ 在这份负阶波上按[端点剖面](../shellflux/shift.md)取值 $1-\ell/r$。将 $m(a_y/q^2)$ 与 $m(a/q^2)$ 分别写成 $m(\zeta_0 a/q^2)$，其中 $\zeta_0=1-\ell/r$ 或 $1$。主项为
$$
 -\int\frac{\gamma(b)\,db}{4\pi}\!
   \int e^{-iq\ell}\eta(y,z)\,
    \left\langle
       m\!\left(\frac{\zeta_0(1+M^2/q^2)}{2b}\right)
           g(y+\ell)i(y+\ell+B_q)U_q,\,
                           \zeta_{y,z}(Y)\right\rangle dY\,dy\,dz .
                                                                    \tag{4}
$$
此式取实 $m,\gamma,g,i$。注意 $g$ 支在 $I$，故 $y+\ell$ 所到的区域与 $J$ 隔开，$\zeta_0$ 有共同正下端。先在 $a$ 的紧段作剖面代值，用 $a/q^2$ 的紧截断。代值后因 $g$ 与 $m$ 的支撑，$a/q^2$ 本身已限在正紧段，可以撤截断。于是可在联合谱上以 $b=b_0^*$ 换元，给出 (4)。这里的 $b$ 是积分变量，不是把真实 $b_k$ 在乘子作用前同 $a_y$ 交换。所有含内部变量的式子均按有界光滑窗的张量分解和正负阶配对使用。

在 (4) 中可将光滑系数里的 $\ell$ 全换为零，$e^{-iq\ell}$ 暂时保留。具体在 $\ell$ 的有效紧段另插一枚固定光滑窗，支在 $r-\ell\ge c>0$，小盒分割后可令此余量对 $y,z$ 一致。对光滑系数在 $y,z,\ell,b$ 及 $M/q,B_q$ 所在各固定紧盒作 Fourier 分解，质量变量偶延拓并以固定偶 Schwartz 窗收尾，角变量也有紧支。因 $m$ 紧支，各项都可应用 02 端层 (6)，取
$$
           V_q=m_1(M/q)U_q,\qquad h(B_q)=h_1(B_q)
$$
其中 $m_1,h_1$ 是分解后的因子。所需每个固定阶代价对 Fourier 指标至多多项式，见该稿的时间截断和定阶光滑逼近，或在固定支撑的 Fréchet 测试空间上用一致有界原理。$\ell$ 离零固定距离的部分任意逆幂小。在 $\ell\sim d\ge q^{-2}$ 上，系数差另付 $C d$，故对任意固定大 $N$，每片差至多
$$
              C_N d\,q^{\theta_*+1/2}(1+q\sqrt d)^{-N}.
$$
中央层用 02 端层 (1) 与差的 $q^{-2}$ 上盖。求和即得 $O(q^{\theta_*-3/2})$。于是两种 $\zeta_0$ 给同一主项，证 (1)。

若继续用 02 固定测试 (1) 去掉 $e^{-iq\ell}$，对任意 $2\delta_+<\tau<1/2$，两份配对都为
$$
   -\int\frac{\gamma(b)\,db}{4\pi}\int dy\,dz\,
       \eta(y,z)g(y)
      \left\langle
       i(y+B_q)m\!\left(\frac{1+M^2/q^2}{2b}\right) U_q,\,
          \int\chi(Y-y)\zeta_{y,z}(Y)\,dY
       \right\rangle +O(q^{\tau-1/2}).                              \tag{5}
$$
$\chi$ 在零附近恒一，支在左端小段。式中的 $i$ 是横质心窗，不是虚单位。负阶核仍须用 $\eta$ 等光滑窗测试。

[profile]: ../../20261211-ising-c4-02-entropy/front/profile.md
[fixed]: ../../20261211-ising-c4-02-entropy/front/fixed.md
[layer]: ../../20261211-ising-c4-02-entropy/ray/layer.md
