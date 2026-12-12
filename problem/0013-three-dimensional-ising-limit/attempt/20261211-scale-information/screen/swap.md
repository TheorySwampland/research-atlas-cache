# 临界精度下格边报告与白噪声报告的替换

ising-c4-04，Lacia。沿用 [格边下界](lower.md) 的全部条件，包括零场先验的相对混合、条件梯度和自由半空间接线臂。另外用 [任意图样奇投影 (1)–(2)](../../20261211-tangent-uniqueness/higher/signed.md) 和 [格边三阶磁荷平方和](../vertex.md)。这些同题输入按候选稿使用。本稿在同一原格先验下证明两种试验对固定宏观预测的均方误差渐近相同。

## 替换定理

取 $R\to\infty$，固定 $0<L<\infty$，$D_R=Q_{\lfloor LR\rfloor}$ 是最大范数立方。令 $\mathcal E_R$ 为至少有一端在 $D_R$ 的所有格边，按正坐标向定向。以 [格边稿](../edge.md) 的归一化
$$
   A_R^2=\operatorname{Var}\sum_x\psi(x/R)\sigma_x,\qquad
   \ell_R=A_R^2/R^3\asymp\chi_R,\qquad
   X_R(f)=A_R^{-1}\sum_x f(x/R)\sigma_x,\qquad \psi(u)=e^{-|u|^2}.
$$
取 $s=s_R>0$，$s_R^3\ell_R\to\lambda^3\in(0,\infty)$，$\lambda$ 可为任意固定正数。对每条边 $i=(x,y)$ 记 $X_i=\sigma_x-\sigma_y$。两份试验分别为
$$
    U_i=X_i+s^{-1/2}\xi_i\quad(i\in\mathcal E_R),\qquad
    V_x=\sigma_x+(I_3 s^3)^{-1/2}\eta_x\quad(x\in D_R).
$$
$\xi,\eta$ 为独立标准白噪声，与自旋独立。$I_3$ 为 [格边稿 (4)](../edge.md#最优精度) 中的正数。设 $\mathcal Z$ 为平凡资料或 $\sigma_{D_R^c}$，后一种在原先验下取真实外图样并作联合平均。对
$$
     F=F_R=\varphi\big(X_R(f_1),\ldots,X_R(f_m)\big),\qquad
     f_j\in C_c^\infty((-L,L)^3),
$$
其中 $\varphi$ 有界且 Lipschitz，有
$$
 \boxed{\quad
      E\operatorname{Var}(F\mid U,\mathcal Z)
          - E\operatorname{Var}(F\mid V,\mathcal Z)
                            \longrightarrow 0 .
       \quad}                                                       \tag{1}
$$
也可取固定的多项式 $\varphi$，由 Wick 上界及截断。由于条件方差对线性组合可极化，(1) 也给任意两枚上述目标的平均条件协方差比较。没有假定 $X_R$ 已经有全极限。

同时读取格边精度 $t s$ 和站精度 $(1-t^3)I_3s^3$ 的报告，$0\le t\le1$，精度为零时不读。记 $M$ 为当前报告与 $\mathcal Z$ 下的条件期望，$C_M$ 为条件协方差，写
$$
        P_i=C_M(F,X_i),\qquad Q_x=C_M(F,\sigma_x).
$$
由 [观测增量 (11)](lower.md#观测增量与空间正交) 对任一坐标的精度作偏导，
$$
      \frac{d}{dt} E M(F)^2
               = s\sum_{i\in\mathcal E_R}E P_i^2
                      -3 I_3 t^2 s^3\sum_{x\in D_R} E Q_x^2 .       \tag{2}
$$
各偏导在非负精度表上连续，有限格上由有限个自旋的归一化似然和高斯耦合即可看到。用链式法则不需要在同一过滤中删除资料。我们证明 (2) 的右端在整个闭区间上一致趋零。

## 增加站报告的局部估计

以下引 [下界稿](lower.md) 的公式时在式号前加 L。保留 (L3) 的 $1/2<a\le b<3/4$，$(g_r,\chi_r)$ 仍为先验的格上量。为免与 $\lambda$ 混淆，把 (L8) 的壁上指数改记为 $\gamma$，$1<\gamma<\min(\lambda_0,1/2+a)$。下界稿中按当前 $p$ 使用的 $A_r$ 在本节改记为 $D_r^*$，以区别磁场定标 $A_R$。令 $h=\sqrt{ps}$，记
$$
 \begin{split}
      D_r^*&=g_r/r+K_1 h g_r^2+K_2 h^2g_r,\qquad
      W_r(w)=(v/r)^\gamma D_v^*,\quad v=w\wedge r,\\
      \Delta_r&=h r^\theta+h^2 r^{3/2}g_r^2+h^3r^{3/2}g_r .
 \end{split}                                                        \tag{3}
$$
将 (L7) 的 $H_{D,i,r}$ 定义扩展到同时给出盒内站报告，以 $H^\sigma_{D,x,r}$ 表示将目标 $X_i$ 换成首端自旋 $\sigma_x$ 的同一差。无报告、全格时的后者为 $m_{x,r}^0=E[\sigma_x\mid\sigma_{Q_r(x)^c}]$。

**局部推论。** (L9) 和 (L10) 在每站另读任意确定精度 $\le I_3 s^3$ 的独立站报告时仍成立，常数允许改变。还可同时要求
$$
 \begin{split}
      \|H^\sigma_{D,x,r}\|_p&\le C_\sigma g_r ,\\
      \|H^\sigma_{\mathbb Z^3,x,r}-m_{x,r}^0\|_p
                &\le C g_r\Delta_r .
 \end{split}                                                        \tag{4}
$$
用 (L9)–(L10) 相同的 $s\le c\chi_N^{-1/3}$、$r\le N$、$p_0\le p\le p_r$。$p_0$ 可选至少 32，故在以下固定阶估计中可直接取至多 32 的范数。全格第二行也适用于把 $Q_r(x)$ 换成包含 $Q_{r/2}(x)$ 且含在 $Q_{2r}(x)$ 的轴向长方体，取 $N\ge 2r$ 并使用固定 $p=p_0$。此时局部报告和 $m^0$ 都按该长方体取。

**证明。** 在 (L11) 中把站变量写成 $X'_j=\sqrt{I_3}\,s\,\sigma_j$，仍只用精度至多 $s$。新增的观测似然在每站局部，(L13) 的条件正交及 (L17) 不变。将 (4) 第一行和 (L9)–(L10) 同时归纳。假如小半径的 (4) 第一行成立，站腿的 $4p$ 范数至多 $C C_\sigma s g_d$，可计入 $K_2 h^2g_d$，要求 $K_2\ge C C_\sigma$。在长方体中站腿只需按统一 $C C_\sigma s g_d$ 求平方和，故 (L15) 中给 $J_t$ 加的费用已由最后一项支付。全格远环 (L21) 的奇偶分解对站腿直接把整个 $H_j$ 计入 $E_j$，即没有纯梯度部分。这样下界稿的格边证明全部保留。

还需估计目标为 $\sigma_x$ 的中心腿。在全格，初始条件磁化按正边界单臂或 (L5) 至多 $C g_r$。处理尺度 $u$ 的环时，用小尺度 (4) 第一行，中心腿花 $C C_\sigma g_u$，外侧腿依 (L15) 合计花 $C K_W J_u$，包括新增站腿。远环按 (L20)，近环按 (L18)，取 $c$ 充分小，整环增量的 $p$ 范数至多
$$
        C C_\sigma K_W\, (g_r/g_u)\, h\, g_u J_u .
$$
只用了 (L5) 的一次界。按二幂层求和，用 (L15) 的 $1-\gamma<0$、(L3) 的 $3/2-2b>0$，有
$$
                 \sum_{u\le r} h J_u
                      \le C( h+K_1h^2 r^{3/2}g_r^2
                                      +K_2h^3 r^{3/2}g_r ).
$$
这即第二行，固定 $K_W,K_1,K_2$ 后缩小 $c$ 可使总增量至多 $g_r$。在长方体中，(L24) 同样把远离已冻结壁时的初始费用控制到 $C g_r$，只需刚得的全格上盖。若 $w$ 小，先读半径 $\rho=\lfloor w/(2B)\rfloor$ 的报告，初始费用改为 $C g_w\min(1,(w/r)^{\lambda_0})\le C g_r$。后续环的增量上盖把前式的 $g_r/g_u$ 换成 $(u/r)^{\lambda_0}$，仍可求和，因为 $\lambda_0>b$。故可先选 $C_\sigma$ 超过这几种初始上盖常数的两倍，再选下界稿的 $K_W,K_1,K_2$，最后选 $c$。格边小尺度先用站小尺度估计，站当前尺度只用小尺度和无报告初值，长方体远壁只用同尺度已完成的全格结论。不存在同尺度循环。

长方体移心的补充断言可直接重做全格的逐环比较。按目标点 $x$ 扩大报告球与长方体取交，已知外自旋在半径 $r/2$ 以远，故各远环仍有 (L5)。近环单独在已知和未知外自旋两先验中用 (L17)，已知时是长方体，(L15) 适用。目标点距壁至少 $r/2$。扩张到 $2r$ 即已读完，没有新增任何不受控的尺度。证毕。

后文令 $d=\lfloor\epsilon R\rfloor$，只在足够小而固定的 $\epsilon>0$ 下用 (3)–(4) 和 (L9)–(L10)，取 $N=2d$。由 $s^3\chi_R\asymp1$ 和 (L3)，无论 $\lambda>0$ 取何值，均可满足 $s\le c\chi_{2d}^{-1/3}$。对固定这样的 $\epsilon$，
$$
 \begin{gathered}
      g_d/\sqrt s\to0,\qquad 1/(sd)\to0,\qquad
      \sqrt{s}\,d^\theta+s d^{3/2}g_d^2\to0,\\
      \limsup_R\Delta_d\le C\epsilon^{3/2-b},\qquad
                     g_d/g_R\le C\epsilon^{-b}.
 \end{gathered}                                                     \tag{5}
$$
这里和下文的常数可依赖 $\lambda,L,\varphi,f_j$，不依赖 $t,\epsilon$，除非另有说明。首行分别用 $g_d\lesssim d^{-a}$、$s^{-1}=O(R^{2/3})$ 和 (L16)。

## 局部格边响应的二阶项

在全格，令 $i$ 首端为 $x$。考虑 $Q_d(x)$ 外真自旋对 $X_i$ 的局部响应 $H_i=H_{\mathbb Z^3,i,d}$ 和对 $\sigma_x$ 的 $H_x^\sigma=H^\sigma_{\mathbb Z^3,x,d}$。盒内所有边和站的精度用 (2) 的表。令 $\mathcal J_{i,K}$ 为触及 $Q_K(x)$ 的格边，$K$ 为固定大二幂。用 $A(i,j,k)$ 表示 [三阶磁荷](../vertex.md) 的平移写法。取
$$
      T_{i,K}(\zeta)=\tfrac12\sum_{j,k\in\mathcal J_{i,K}}
                         A(i,j,k)(\zeta_j\zeta_k-\mathbf1_{j=k}).
$$
令 $\zeta_j=\xi_j+\sqrt{ts}\,X_j$ 是当前噪声标准差为一的格边报告，$t=0$ 时 $tT$ 直接取零。对每个固定有限 $p\le 8$，
$$
   \limsup_R\ \sup_{0\le t\le1}
    \frac{\|H_i-t s\, T_{i,K}(\zeta) H_x^\sigma\|_p}{s g_d}
       \le C\big(K^{-\eta}+\epsilon^{3/2-b}\big)                    \tag{6}
$$
对某个固定 $\eta>0$ 成立。$C$ 不依赖 $K$。

**远于 $K$ 的环。** 按下界稿的全格环比较，从 $Q_K(x)$ 的报告继续揭示到 $Q_d(x)$，前后都保持同一真外边界在 $d$。将 (L21) 以后的表仅对 $u>K$ 求和，以 $s g_d$ 除之。首项至多 $C g_d/\sqrt{s}$。其余各项中，来自 $\delta_u(A_u^0)^2$ 首项和 $A_u^0 B_u$ 首项的和至多
$$
          C\sum_{u>K,\ {\rm dyadic}}
                   (u^{\theta-1/2}g_u+u^{1/2}g_u^2)
                            \le C K^{-\eta}.
$$
带额外 $h$ 且按 (L3) 可和的项均为 $O(\sqrt{s})$，最后一项至多 $C s^{3/2}\sqrt{\chi_d}$。近环的 (L23) 第一行除后逐项给
$$
    C\left(d^{-\gamma}/\sqrt{s}
                   +d^{1/2}g_d^2+\sqrt{s}\,d^{1/2}g_d\right)=o(1).
$$
第二行给 $C\Delta_d(1+g_d/\sqrt{s})$。由 (5) 得 (6) 的误差上盖。这个估计也包括站报告，新增站腿在 (L21) 中只计入 $B_u$。

**半径 $K$ 内。** 固定外图样 $\omega$，记 $P^\omega$ 为全格先验给定 $Q_d(x)^c$ 后的律。在 $Q_{K+1}(x)$ 上它对原先验的密度差一致为 $O_K(g_d)$，偶部差为 $O_K(g_d^2)$。以下所有展开都是两份归一化条件均值之差。记 $v=ts$，$z_j=\sqrt v\,\zeta_j$。格边似然指数为
$$
          \sum_{j\in\mathcal J_{i,K}} z_j X_j
                     -\tfrac v2\sum_{j\in\mathcal J_{i,K}}X_j^2.
$$
先忽略站报告，因其场强在固定有限组坐标的 $L^q$ 中为 $O_{K,q}(s^{3/2})$，两份预测之差受它影响至多 $O_{K,p}(s^{3/2}g_d)$。确实，任意共同实指数倾斜后两份先验的归一化密度比仍与一相差 $O_K(g_d)$，故所有固定阶导数之差也有同一上盖，所用自旋函数有界。这也给下面 Taylor 余量一个 $g_d$ 因子。

用 $\Delta_\omega$ 记 $P^\omega$ 下的量减去原先验量。保留 $z$ 的二次、$v$ 的一次，得
$$
 \begin{split}
   &E^\omega X_i
      +\sum_j z_j\Delta_\omega\operatorname{Cov}(X_i,X_j)
      +\tfrac12\sum_{j,k}z_jz_k\Delta_\omega\kappa(X_i,X_j,X_k)\\
   &\hspace{10mm}
      -\tfrac v2\sum_j\Delta_\omega\operatorname{Cov}(X_i,X_j^2)
                   +O_{L^p,K}(s^{3/2}g_d).
 \end{split}                                                        \tag{7}
$$
第一项由 (L4) 为 $O_K(g_d/d)$。协方差差为 $O_K(g_d^2)$，这里用偶部上盖和各边均值的 (L4)。三阶累积量中的均值修正以及最后一项从三点矩改写为协方差的修正，各为 $O_K(g_d/d)$。原先验的奇矩为零。由 [任意图样奇投影 (2)](../../20261211-tangent-uniqueness/higher/signed.md)，以 $\omega$ 为外图样，
$$
       E^\omega X_i X_j X_k
                 = A(i,j,k)m_{x,d}^0 + O_K(g_d d^{-\eta'}).
$$
这里是对真外图样的条件均值，$\eta'>0$。因此 (7) 等于 $v T_{i,K}(\zeta)m_{x,d}^0+o_{L^p,K}(s g_d)$。误差对 $t\in[0,1]$ 一致，由 (5) 可逐项判断。

最后把 $m_{x,d}^0$ 换成 $H_x^\sigma$。固定 $K$ 时 $\|T_{i,K}(\zeta)-T_{i,K}(\xi)\|_{2p}=O_{K,p}(\sqrt s)$。$T_{i,K}(\xi)$ 的每个固定阶范数对 $K$ 一致有界，因为正交对角化后是独立中心 $\chi_1^2$ 的线性组合，系数平方和由 [三阶平方和 (1)](../vertex.md) 上盖。也可直接对偶次矩用 Wick 配对和 Cauchy。由 (4)–(5)，换回的相对费用至多 $C\epsilon^{3/2-b}$。合并两部分得 (6)。这里先固定 $\epsilon,K$ 取 $R\to\infty$，不要求 Taylor 余量对 $K$ 一致。

## 改为宏观目标的后验协方差

先不区分是否给出真外图样，两种情形的范数均使用原先验和独立噪声。若格盒 $B\subset D_R$，任意自旋函数 $F'$ 只读 $B^c$，$i$ 的两端或站 $x$ 在 $B$ 内，则
$$
        C_M(F',X_i)=C_M(F',H_{i,B}),\qquad
        C_M(F',\sigma_x)=C_M(F',H^\sigma_{x,B}).                     \tag{8}
$$
$H_{i,B}$ 是用 $B$ 代 $Q_d(x)$ 的全格 (L7)，只把与 $B$ 相交的边报告和 $B$ 内站报告作为局部报告。条件到 $B^c$ 和全体报告后，局部核只读这些局部报告和真外图样。减去的基线可任取局部报告函数，因此即使给出了 $\mathcal Z=\sigma_{D_R^c}$，也可用全格基线。此时 $H_{i,B}$ 在未条件化的联合律下仍满足 (6)。没有在 (6) 中要求每份已冻结图样下的局部报告具有全格边际。

设 $F'$ 为在 $F$ 的所有线性窗中删除 $Q_d(x)$ 后所得函数，也允许删去包含 $Q_{d/2}(x)$ 且含于 $Q_{2d}(x)$ 的长方体。先假定 $Q_{2d+2}(x)\subset D_R$。依次把所删的自旋从外到内按二幂环加回，在半径 $u$ 的一环上所得目标增量 $F_u$ 满足，对每个固定有限 $q$，
$$
                    \|F_u\|_q\le C_q\, u^3g_u/A_R .
$$
这是 Lipschitz 性、全宽二点比较及 Wick。环增量不读 $Q_{\lfloor u/4\rfloor}(x)$ 的内部，故 (8) 可在这一小盒上用于 $F_u$。有界个最内半径直接以 $|X_i|\le2$、$|\sigma_x|\le1$ 估计。由条件 Hölder 和 (L9)、(4)，对 $1\le q\le8$，
$$
 \begin{split}
       \|C_M(F-F',X_i)\|_q
           &\le \frac C{A_R}\sum_{u\lesssim d}
                    \chi_u(1/u+\sqrt s\,g_u+s)
                \le \frac{C\chi_d}{A_R}(1/d+\sqrt s\,g_d+s),\\
       \|C_M(F-F',\sigma_x)\|_q
           &\le C\chi_d/A_R .
 \end{split}                                                        \tag{9}
$$
三项按二幂求和分别利用 $2-2b>0$、$3-3b>0$、$3-2b>0$。对以 $x$ 为中心的环存在固定倍径偏移时，取 $N$ 为 $2d$ 的固定大倍并相应缩小允许的 $\epsilon$ 即可。以 $s g_R$ 及 $g_R$ 分别除两行，因 $A_R g_R\asymp\chi_R$，由 (5) 得上极限均至多 $C\epsilon^{3-2b}$。

特别是当 $x/R$ 离 $(-L,L)^3$ 的边界有固定正距离时，用某个固定小 $\epsilon$，结合 (8)–(9) 与 (3)–(4) 得
$$
                 \|P_i\|_q\le C s g_R,\qquad \|Q_x\|_q\le C g_R ,
                     \qquad 1\le q\le8 .                            \tag{10}
$$
常数可依赖上述距离。若 $i$ 临近观测边界而没有给出真外自旋，则因 $F$ 支撑远，直接用以 $x$ 为心的小盒 (8)，取局部报告掩膜为实际观测区域，仍得 (10)。该用法容许 $x$ 位于 $D_R$ 外一格，因为此时没有真外自旋。给出了真外自旋时，边界估计见末节。

现在固定一枚紧内立方 $D^\circ\Subset(-L,L)^3$，仅考虑 $x/R\in D^\circ$。取 $d=\lfloor\epsilon R\rfloor$，$\epsilon$ 小于其内边距的固定小倍数。由 (8) 和 (6)，$tT_{i,K}(\zeta)$ 由报告可知，故
$$
 \begin{split}
 \limsup_R\sup_{t,x,i}\,
 \frac{\|P_i-ts\,T_{i,K}(\xi) Q_x\|_2}{s g_R}
     \le C\left[
        \epsilon^{-b}K^{-\eta}+\epsilon^{3/2-2b}
                                      +\epsilon^{3-2b}\right].
 \end{split}                                                        \tag{11}
$$
具体地，对 $F'$ 用 (8)，以 $2\|F'\|_\infty$ 乘 (6) 支付替换费用。对两项分别加回 $F-F'$ 用 (9)，第二项用 Hölder 和 $T_{i,K}$ 的四次范数。最后用 (10) 及固定 $K$ 时 $\zeta$ 换成 $\xi$ 的误差。只有到这一步才换成仪器真噪声，因为 $\xi$ 一般不能从报告中读出。由 $b<3/4$，先令 $K$ 大再令 $\epsilon$ 小，(11) 右边可任意小。

## 站响应的格点连续性

同一 $D^\circ$ 上，对每个固定 $m<\infty$，
$$
       \lim_{R\to\infty}\ \sup_{t,x,y:\ |x-y|_\infty\le m}
                    \frac{\|Q_x-Q_y\|_4}{g_R}=0 ,
                       \qquad x/R,y/R\in D^\circ .                  \tag{12}
$$
仍取 $Q_d(x)$，从目标删去该盒。由 (8) 和 (4) 的移心版本，两点在同一外图样下的响应可分别换成无报告条件磁化，误差至多 $C g_d\Delta_d$。后者之差在上确界范数中至多 $C m g_d/d$，沿格路逐步应用 (L4) 后再条件到该盒的外部。加回目标用 (9)，于是左边的上极限至多
$$
                 C(\epsilon^{3/2-2b}+\epsilon^{3-2b}).
$$
令 $\epsilon\downarrow0$ 得 (12)。在此只需固定格距差的一致连续性。

## 去掉随机二次系数

令 $a=1,2,3$ 在本节表示格边方向，$i=(x,x+e_a)$。对固定 $K$ 记
$$
   c_{a,K}=E T_{i,K}(\xi)^2
                  =\tfrac12\sum_{j,k\in\mathcal J_{i,K}} A(i,j,k)^2 .
$$
由三阶磁荷平方和，$\sum_{a=1}^3 c_{a,K}\to 3I_3$。虽然 $Q_x$ 通过报告依赖 $\xi$，仍有
$$
  \lim_R\sup_t
   \frac{\left|\sum_{x/R\in D^\circ}
              E\left[(T_{i,K}(\xi)^2-c_{a,K}) Q_x^2\right]\right|}
                {R^3g_R^2}=0 .                                     \tag{13}
$$
将内立方分成边长 $m$ 的格块，$m$ 先固定。未整除的余带由 (10) 和四阶矩界忽略。块内各 $Q_x^2$ 可用同一角点的 $Q_y^2$ 代替，因 (10)–(12) 给 $L^2$ 误差 $o(g_R^2)$。居中的二次系数平方仅用半径 $K+1$ 内独立噪声，故块平均的 $L^2$ 范数至多 $C_K m^{-3/2}$。以 Cauchy 与 $\|Q_y^2\|_2\le Cg_R^2$ 配合，再令 $m\to\infty$ 即得 (13)。

(10)–(11) 和 Cauchy 给出内区第一项的平方替换，因 $s^3 R^3 g_R^2\asymp1$，误差至多 (11) 右边的固定倍加 $o_R(1)$。对固定 $K$ 用 (13)，再先令 $K\to\infty$、后令 $\epsilon\to0$。于是
$$
 \lim_R\sup_t
 \left|s\!\!\sum_{\substack{i=(x,x+e_a)\\x/R\in D^\circ}}\!\! E P_i^2
               -3 I_3 t^2 s^3 \sum_{x/R\in D^\circ} E Q_x^2\right|=0.
                                                                         \tag{14}
$$
第一项对三个方向都求和。这一极限在两种 $\mathcal Z$ 下均成立。

## 距壁层与全盒结论

取 $D^\circ=(-L+\delta,L-\delta)^3$，$\delta>0$ 充分小，使余层到全部目标窗支撑的距离有固定正下界。取固定小 $\epsilon_0>0$，使 $d_0=\lfloor\epsilon_0 R\rfloor$ 处可用局部估计，且余层的 $d_0$ 邻域不碰目标窗。下设 $\delta<\epsilon_0/4$。站响应由 (4)、(8) 给 $\|Q_x\|_2\le C g_{d_0}$，有冻结时用 $D_R$ 的局部响应，先按每个真外图样估计再平均。故 (2) 的第二项在余层上至多 $C\delta+o_R(1)$。无冻结时，第一项同理用 (10)。

有冻结时对边取在 $D_R$ 的一端为首端，必要时反号。距壁 $w=\operatorname{dist}_\infty(x,D_R^c)\lesssim\delta R+1$。在 $D_R$ 中用 $d_0$ 尺度的 (L10) 和 (8) 的相同条件化得
$$
             \|P_i\|_2\le C(w/d_0)^\gamma
                        g_w(1/w+\sqrt{s}\,g_w+s).
$$
每个二幂 $v\le w<2v$ 的边数至多 $C R^2v$。因此第一项在余层上的总上盖为
$$
     C s R^{2-2\gamma}
        \sum_{v\lesssim\delta R+1}
           v^{1+2\gamma}g_v^2\left(v^{-2}+s g_v^2+s^2\right).
$$
括号中第一项的总费用至多 $C s R^{2-2\gamma}$，因 $2\gamma-1-2a<0$，此处 $a$ 回到 (L3) 的指数。第二项扩大到 $v\lesssim R$ 后至多 $C s^2 R^3g_R^4=o(1)$，用 $1+2\gamma>4b$ 及 $\chi_R\lesssim R^2$。第三项按 (L3) 至多
$$
              C s^3 R^3g_R^2(\delta+1/R)^{1+2\gamma-2b}.
$$
故余层在 $R\to\infty$ 后再令 $\delta\downarrow0$ 时消失。合并 (14) 得 (2) 的右边一致趋零。积分并用全方差公式即为 (1)。

## 有限组后验均值

上述证明还给一个不依赖子列的联合比较。令 $F$ 为有限组有界 Lipschitz 柱目标组成的向量，$M_U F$ 和 $M_V F$ 表示两套报告下的条件均值，两者均附带 $\mathcal Z$。对任一二阶连续可微函数 $\Psi$，
$$
      E\left| E[\Psi(M_U F)\mid\mathcal Z]
              -E[\Psi(M_V F)\mid\mathcal Z]\right|\longrightarrow0 . \tag{15}
$$
事实上 (13) 的绝对值可移入期望、保留在整个空间和之外。分块后每块对绝对值用 Cauchy 仍给同一估计。(14) 中也可先对随机和作差再取绝对值和期望，平方替换由 (11) 的 $L^2$ 误差支付，余层仍按非负平方和控制。极化后这一结论逐项适用于把 $P_i^2,Q_x^2$ 改成向量的外积。给定 $\mathcal Z$ 后对 $E[\Psi(MF)\mid\mathcal Z]$ 作 (2) 的求导，按 (L11) 和 Itô 公式，导数是该随机矩阵差与 $\tfrac12\nabla^2\Psi(MF)$ 的配对再取条件期望。Hessian 在固定紧集上一致有界。积分即得 (15)，还可一致逼近至连续 $\Psi$。将任一目标分量与后验均值的连续函数相乘后取期望，可先把该目标换成它的条件均值。

整个论证选择了小局部半径，无需把 $s^3\ell_R$ 本身限制在小区间。上述比较没有断言两套原格报告在总变差或任意微观决策中等价。
