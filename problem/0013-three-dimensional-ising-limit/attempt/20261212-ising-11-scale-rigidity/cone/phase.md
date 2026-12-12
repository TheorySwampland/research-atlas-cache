# 从一个实窗和其导数的虚部恢复未滤波的单磁波

Lacia，ising-11。固定 [薄源 (1)–(5)](seam.md) 的模型、候选前提、$U_q,\rho=q^{-\sigma},N,G$，取 $X_q\to X$ 的任意实际切线列及 $q\to\infty$。$d=s^2/q^2$ 可在 $(1,\infty)$ 的任一固定紧段上变化。采用 [07 固定变换](../../20261211-ising-c4-07-radial-comparison/massless/fiber.md#强收敛下的固定变换) 的跨切线强收敛。以下不要求静止自旋上盖。

## 判据

任取一个固定 $t>0$。在 [薄源稿 (4)](seam.md) 的范围内选 $T$，并取 $1\le Y\le\rho^{-\lambda}$，其中 $0<\lambda<\alpha-1/2-\eta$。记
$$
       P_q=\Pi_{N\cup G},\qquad
       R_q=1-P_q,\qquad
       Z_q(h)=ib\,\widehat h(a,b,k)U_q .
$$
有一个固定实窗 $\psi_0(v,y)$，纵向支撑在 $(-B/8,-B/16)$。取 $\psi_1=-\partial_v\psi_0$，固定 $\varphi\in C^\infty_c((-1,1);\mathbb R)$ 积分一，置
$$
       F_{j,q}(u,v,y)=\rho^{-1}\varphi(u/\rho)\psi_j(v,y),
                          \qquad z_{j,q}=Z_q(F_{j,q}).
$$
下列两条件等价。

* 对每个固定实光滑紧支时空窗 $h$，$Z_q(h)$ 强预紧。
* 对 $j=0,1$，以下两列强预紧
    $$
         \boxed{\quad e^{-tD}R_q\,\operatorname{Im} z_{j,q} .\quad} \tag{1}
    $$

这里的 $R_q$ 是**整个已读区域的条件预测余项**，一般不能换成只读缺失区域的投影。判据没有给出 (1) 本身的证明。

## 实窗的选择

取实光滑紧支函数 $f$，积分一，令 $g=f*\check f$，$\check f(x)=f(-x)$。$\widehat g=|\widehat f|^2$，在实轴上至多有可数个零，零不在原点。取两个正倍率 $r_1,r_2$，比值避开所有两个非零实零点之比。则
$$
         W(x)=r_1^{-1}g(x/r_1)+r_2^{-1}g(x/r_2)
$$
在全部实频率处 Fourier 变换严格正。两倍率可同乘任意小正数。取 $\psi_0(v,y)=W(v-v_0)W(y)$，$v_0$ 在指定开区间内，倍率充分小，保证两窗都在其中。故 $\widehat\psi_0(b,k)$ 在全部实频率处非零。

## 恢复相位

在真实面表示中令 $C$ 为函数逐点共轭，$\operatorname{Im} z=(z-Cz)/(2i)$。虚时半群为实，故 $CDC=D$。实空间平移在面函数上保实，因 $C$ 反线性，空间动量在 $C$ 下变号。于是 $CbC=a$。正相位 Fourier 变换给 $z_{1,q}=ib z_{0,q}$，故
$$
  \boxed{\qquad
      2\big(\operatorname{Im}z_{1,q}+ia\operatorname{Im}z_{0,q}\big)
                   =(a+b)z_{0,q}=\sqrt2 D z_{0,q}.
    \qquad}                                                         \tag{2}
$$
确实第一项加倍为 $b z_{0,q}+a C z_{0,q}$，第二项加倍为 $a z_{0,q}-a C z_{0,q}$。此式只在整份物理空间使用，未对内部标架的共轭作用作假设。固定 $q$ 时这些波在所有固定阶正能量图中。下文只在固定紧能带上乘 $a$。

假设 (1) 成立。[薄源 (5)](seam.md) 给
$$
       e^{-tD}\operatorname{Im}z_{j,q}
                    =e^{-tD}R_q\operatorname{Im}z_{j,q}+o(1)
$$
于普通范数。对这两列同时抽强收敛子列。任取光滑能量窗 $\chi$ 紧支于正半轴。将 (2) 乘 $e^{-tD}$，再乘
$$
        \frac{\chi(D)e^{tD}}{\sqrt2D}
                      \frac{\widehat h(a,b,k)}{\widehat\psi_0(b,k)} .
$$
这是前向谱锥上的固定连续紧支乘子，乘 $a$ 后亦然。由固定变换稿，平移及其可积平均保跨切线强收敛，故这样的乘子也保持强收敛，可在紧带上光滑逼近并取 Fourier 反演。所得左侧强收敛，右侧为
$$
              \chi(D)\widehat\varphi(\rho a)\, Z_q(h).
$$
这里保留了 $\rho$ 依赖的因子。因 $\widehat\varphi(\rho a)$ 在固定带上一致趋一，且 $Z_q(h)$ 范数有共同上盖，故 $\chi(D) Z_q(h)$ 同样强收敛。

由质量上盖，$\| \mathbf1_{D\le c} Z_q(h)\|\le C_h c^{3/2}$，只要 $0<c\le1$。确实 $b\le\sqrt2 c,\ |k|\le c,\ M\le c$，外变量按 $b\,db\,dk$ 积分。高端 $\mathbf1_{D>L}$ 用 $\widehat h$ 迅降和质量多项式上盖求和，一致趋零。取趋向一的可数平滑能量窗，得到第一条件，且给定两列同时强收敛的子列可对每份固定 $h$ 使用。

## 反向

假设第一条件成立。固定 $r>0$ 后，$F_j^{(r)}=r^{-1}\varphi(u/r)\psi_j(v,y)$ 为固定紧支实窗。以 $F_j^{(r)}$ 替代 $F_{j,q}$，在作用 $e^{-tD}$ 后的普通范数误差至多 $C_t(r+\rho)$，因
$$
    |\widehat\varphi(ra)-\widehat\varphi(\rho a)|
                 \le C(r+\rho)a
$$
而 $D$ 的固定幂均由指数阻尼支付。只须对 $Z_q$ 本身作此替代，先不插入任何条件期望。$C$ 与 $e^{-tD}$ 对易，且逐点共轭保面柱函数强收敛。取 $r\downarrow0$ 的可数表对角抽取，即得 $e^{-tD}\operatorname{Im}z_{j,q}$ 两列强预紧。再用薄源 (5) 得 (1)。

**核验。** 固定变换稿 Git blob 为 7e492c815be3，其余版本见薄源稿。已核对反线性共轭的动量号、光向导数的 Fourier 号、低能尾及 $e^{-tD}$ 和 $R_q$ 的次序。只证明两列判据，未得到 Comparator C。

## 用固定纵推减到一窗

若再采用 [07 楔模算子的变化](../../20261211-ising-c4-07-radial-comparison/cone/flip.md#楔模算子的变化)、t16v [推进稿的实核](../../20261211-tangent-uniqueness/shell/ground/boost.md) 和 [t16w 适配标架](../../20261211-conformal-locality/light/pole.md#五份角频率)，则 (1) **只需 $j=0$ 的一列**。前两份输入仅供固定纵推保持跨切线强收敛及其实结构，第三份只需纵推对适配标架的作用，不使用五个角频率的结论。三个 Git blob 前缀依次为 5d9ed4ef0406、46dfd807ffb7、e8098534f9d7。

记 $V_s$ 为实快度 $s$ 的纵推，在保持 $b$ 所对零方向的适配标架中作用为
$$
          (V_s w)(a,b,k)=w(e^{-s}a,e^s b,k).
$$
因此 $V_s$ 不动内部列 $U_q$，只改变外变量，测度 $db\,dk/b$ 不变。面共轭满足 $V_s C=C V_{-s}$。例如 t16v 推进稿中，推进自伴生成元在严格分层正高度的欧氏磁窗乘积核上是实转角导数，保实，由该核为算子核即得。也可用坐标楔的模群，因为 $C$ 保真空和零时半面代数，保相应模算子，反线性使模群参数反号。

固定前向谱锥中一个紧集，满足 $a,b\ge c>0$。以下恒等式均先限到这个紧集，或左乘支在其中的光滑乘子。置 $z=z_{0,q}$，对每个固定 $s$ 及充分大 $q$ 有
$$
 \begin{aligned}
    V_s z&=A_{s,\rho}z,\qquad V_s C z=B_{s,\rho} Cz,\\
    A_{s,\rho}(a,b,k)
       &=e^s
         \frac{\widehat\psi_0(e^s b,k)}{\widehat\psi_0(b,k)}
         \frac{\widehat\varphi(e^{-s}\rho a)}{\widehat\varphi(\rho a)},
       \qquad
    B_{s,\rho}(a,b,k)=\overline{A_{-s,\rho}(b,a,-k)}.
 \end{aligned}                                                        \tag{3}
$$
第一式由适配标架直接读，第二式先在交换 $a,b$ 且反转 $k$ 后的紧集上对 $V_{-s}z$ 用第一式，再取 $C$。$\widehat\varphi$ 的两个自变量都在零附近，故无除零问题。无需先对 $Cz$ 选择内部标架。

先把 (3) 的 $\rho$ 置零。令 $s\to+\infty$，由 $b$ 有固定正下界及 $\widehat\psi_0$ 快降，有 $|A_{s,0}|=o(e^{-s})$ 一致。另一方面 $\widehat\psi_0(0,-k)$ 在所用紧集内无零，所以 $|B_{s,0}|\ge c' e^{-s}$。选一个充分大的**固定** $s$，再用 $\rho\to0$ 的一致收敛，$A_{s,\rho}-B_{s,\rho}$ 在此紧集保持离零。于是
$$
     \boxed{\quad
           z=2i\,\frac{V_s\operatorname{Im}z-
                          B_{s,\rho}\operatorname{Im}z}
                          {A_{s,\rho}-B_{s,\rho}} .
        \quad}                                                      \tag{4}
$$
选支在紧集内的光滑乘子 $\chi$。由一窗条件和薄源 (5)，抽列后 $\xi_q=e^{-tD}\operatorname{Im}z$ 强收敛，故固定 $V_s\xi_q$ 也强收敛。(4) 的第一项乘 $\chi$ 时，$V_s\operatorname{Im}z$ 可写成 $e^{t(e^{-s}a+e^sb)/\sqrt2}V_s\xi_q$，第二项用 $e^{tD}\xi_q$。指数在紧集上有界，(3) 中各比值一致趋于固定连续函数，故 $\chi z$ 强收敛。乘 $\widehat h/\widehat\psi_0$ 再解除 $\widehat\varphi(\rho a)$ 如上。

最后先限 $D\le L$，删去 $a<c$ 和 $b<c$ 的两端。前者满足 $|k|\le C_L\sqrt c$，故 $Z_q(h)$ 的平方范数损失至多 $C_{L,h}\sqrt c$。后者用 $b\,db$ 积分至多 $C_{L,h}c^2$。两者均用同一固定的 $M\le L$ 内部上盖。用平滑截断后先取 $c\downarrow0$，再撤普通高能尾即可。反向仍是 (1) 的反向证明。此改进不能把 (4) 直接用于 $R_q z$，只是在薄源 (5) 后恢复整份波，再作固定纵推。

## 一列的定量下界与剩余任务

令 $v_q=e^{-tD}R_q\operatorname{Im}z_{0,q}$。若取 [07 纪录 (6)](../../20261211-ising-c4-07-radial-comparison/pole/record.md) 的归一 $\|\mathbf1_{M\le L_0}U_q\|=1$，则
$$
                 0<c_*\le \liminf_q\|v_q\|
                       \le\limsup_q\|v_q\|\le C_* .                  \tag{5}
$$
确实用 $M\le L_0,\ 1\le b\le2,\ 1\le k\le2$，此时 $1/4\le a\le(L_0^2+4)/2$。取固定光滑 $\chi$ 在这段恒一，紧支于双正带。$\widehat\psi_0$ 的模在该段有严格正下界，$\widehat\varphi(\rho a)$ 接近一，故按 $db\,dk/b$ 积分即得 $\|\chi z\|\ge c>0$。用 (4) 及其后的指数换元得 $\|\chi z\|\le C\|\xi_q\|$，在该紧带所用的纵推是酉，常数与 $q$ 无关。[薄源 (5)](seam.md) 给 $v_q=\xi_q+o(1)$，故有下界。上界直接由 $e^{-tD}$ 和质量上盖得到。

用 $I_R$ 表给定零时面半宽 $R$ 的中心方片记录的条件投影。再采用 [07 两面核 (4)](../../20261211-ising-c4-07-radial-comparison/massless/kernel.md#跨切线使用)，Git blob f05eb7735150。则一窗判据等价于
$$
           \lim_{R\to\infty}\limsup_q\|(1-I_R)v_q\|=0 .             \tag{6}
$$
事实上 $w_q=e^{-tD/2}\operatorname{Im}z_{0,q}$ 一致有界，$v_q=e^{-tD/2}w_q+o(1)$。任取子列，可由可数面柱函数对角抽取使 $w_q$ 弱收敛，再用强逼近列减去弱极限。两面核 (4) 给每个固定 $R$ 的 $I_R v_q$ 强收敛。于是 (6) 给全列强预紧。反向若 (6) 不成立，用 $I_R$ 的嵌套性取一列 $R\to\infty$ 及相应违反列。抽到 $v_q$ 强收敛后，先在固定 $R_0$ 过极限再令 $R_0\to\infty$，由极限面记录的鞅收敛矛盾。这里 (5) 指出整份 $v_q$ 的范数在纪录上有下界，(6) 中去掉有界片记录后的尾才是紧性所需的小量。目前没有该尾估计。
