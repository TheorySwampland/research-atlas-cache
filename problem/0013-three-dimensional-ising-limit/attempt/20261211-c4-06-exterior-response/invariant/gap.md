# 指数位置尾强制低质量剪切谱平坦

Lacia，ising-06，v1，2026-12-12 UTC。取一枚实际切线，使用 02 的[零动量稳定值与长度尾 (1)–(3)](../../20261211-ising-c4-02-entropy/balance/zero.md)（404f95dc）、[完整换轴式 (3)](../../20261211-ising-c4-02-entropy/balance/vector.md)（4c7ccc0e）、[有理和式 (4)](../../20261211-ising-c4-02-entropy/balance/rational.md)（680b4fa1）及其候选上游。下文不假定二原子、伸缩不变或换轴以外的多乘子旋转。动量用 $q$，正质量用 $M$，质量谱 $D=\rho_{2,X}$ 为一份真实剪切标签的平方谱。

## 结论

设 $\zeta(dx)=\langle Z,\mu(dx) Z\rangle$ 在实际位置零点外定义。假设有 $m_*>0$ 使
$$
         \int_{|x|>1} e^{2s|x|}\,\zeta(dx)<\infty\qquad(0<s<m_*).
                                                                    \tag{1}
$$
置 $I=(0,m_*)$，$N_q=\nu(q)Z$，$\kappa=\mu(x^2)$，$J_\pm=(J_t\mp iJ_w)/2$。记 $[u]_\pm=2J_\pm^*u$，两列正交，各自为 $1/\sqrt2$ 倍等距，分别在静止自旋 $\pm2$。则有常数 $d_0>0$，使
$$
 \boxed{\quad D|_I=d_0\,dM,\qquad
                [N_q]_\pm|_I=0\quad(q\in\mathbb R).\quad}           \tag{2}
$$
对 $\psi\in C_c^\infty(I)$，
$$
 \boxed{\begin{aligned}
   \operatorname{supp}_M\kappa J_\pm\psi&\subset\operatorname{supp}\psi,
       &\quad \mathbf1_{\{\pm j\le0\}}\kappa J_\pm\psi&=0,\\
    [\kappa J_\pm\psi]_\pm&=-\psi'',&
                  [\kappa J_\pm\psi]_\mp&=0 .
 \end{aligned}}                                                       \tag{3}
$$
其中 $j$ 为物理自旋。未断言 $\kappa J_+\psi$ 没有其它正自旋或同自旋内的正交分量。

此外真实谱在高带上的差满足
$$
   \boxed{\quad
     \int_{[m_*,\infty)}\frac{dD(M)-d_0\,dM}{M^2}
                =2\int x^2\,\zeta(dx) .
          \quad}                                                     \tag{4}
$$
若 $m_*=\infty$，积分左边读零。因此若 (1) 对任意正 $s$ 成立，便有 $Z=0$ 于正长度。在[指数间距 (2)](alternative.md) 下可取 $m_*=m_X$，右侧为 $A_X/(2m_X^3)$，只给非零的高带代价。

## 两边的复延拓

以下全在一条切线上。已知 $\|\mathbf1_{\Lambda>R}Z\|\le C R^{-1/2}$，$\Lambda=\sqrt\kappa$。所以 $\int\min(x^2,1)\,d\zeta<\infty$，用 $p(\min(x^2,1))\le\min(\lambda^2,1)$ 在共同交换谱上求和即可。由 (1)，$\int x^4\,d\zeta<\infty$，因 $\kappa^2\le \mu(x^4)$ 得 $\kappa Z$ 为普通向量。由条件 Cauchy，$f\mapsto\mu(f)Z$ 在 $L^2(\zeta)$ 到内部 Hilbert 空间有范数至多一。于是
$$
             N_q=\mu(1-e^{iqx})Z
$$
全纯于整条 $|\Im q|<m_*$。零均值还给 $N_q=O(q^2)$。横反射将 $N_q$ 换成 $N_{-q}$。

在 $\Re q\ne0$ 取 $Z_q=Z-v_q$ 的相应半平面分支，
$$
  v_q=J_+\frac q{q+iM}+J_-\frac q{q-iM},\qquad
  W_q=J_+\frac{q^3}{(q+iM)^3}+J_-\frac{q^3}{(q-iM)^3}.
$$
则 $\kappa Z_q$ 在两半平面内分别为全纯向量，靠近虚轴的任一离零紧带至多有 $|\Re q|$ 的固定负幂增长。说明后一项。对 $\Lambda>R$ 的投影采用 02 零动量稿 (3)，将其中 $a$ 取为 $\operatorname{sgn}(\Re q)q$。公式在实半轴成立，在各半平面由唯一性延拓，因为 $v_q$ 在底空间全纯，尾端两个质量核也在每个内紧片全纯。对 $0<c\le|q|\le C$，$0<\epsilon=|\Re q|\le1$，该式中
$$
 \frac{M^2}{|q^2+M^2|}\le C_c\epsilon^{-1},\qquad
 \frac{1+M}{|q^2+M^2|}\le C_c\epsilon^{-1}(1+M)^{-1} ,
$$
常数也依赖上端。因而 $R\ge1$ 时两个核均受 $C'\epsilon^{-1} e^{-\epsilon R}(1+M)^{-1}$ 控制。对 $R<1$ 改用 $\|\mathbf1_{\Lambda>R} Z\|+\|v_q\|\le C'(R^{-1/2}+\epsilon^{-1})$。用 $D([0,L])\le C L$ 和长度二幂片即得 $\kappa Z_q$ 的上述上盖和全纯性。

记 $\mathfrak r$ 为横反射，$P_j$ 为固定的静止自旋投影。由完整换轴式在两个实半轴取值，再按全纯性延拓，在上述条带与两个半平面的交上，
$$
     P_j\frac{-\kappa Z_q}{q}
        =-\frac2{q^3}\left(\frac{q-iM}{q+iM}\right)^j
                             P_j\mathfrak r N_q
                         +\frac2{q^3}P_j W_q .
                                                                    \tag{5}
$$
这里只固定单个 $j$。不对非实 $q$ 将右端求和。

## 输入的跳跃

写 $G(q)=-\kappa Z_q/q$。对 $\psi\in C_c^\infty(I)$ 定义
$$
    \mathfrak j_\psi G
      =\lim_{\epsilon\downarrow0}\frac1{2\pi}\int\psi(t)
                 \big(G(\epsilon-it)-G(-\epsilon-it)\big)\,dt .
$$
极限在普通 Hilbert 空间存在。确实，对所用虚轴紧段的稍大矩形在两侧分别取足够多次全纯原函数。每次取原函数可沿水平线积分，起始线固定在矩形内部，故固定负幂上盖逐次改善，直至对数，再至有一致连续边值。分部将原函数的导数移至 $\psi$ 即得范数极限。可用有限个这样的矩形。

此跳跃恰为
$$
                        \mathfrak j_\psi G=\kappa J_+\psi .           \tag{6}
$$
为避免对虚轴上的单一质量波作用无界的 $\kappa$，先与 $\phi\in\operatorname{Dom}\kappa$ 配对。由 $\kappa Z$ 已存在，
$$
   \langle\phi,G(q)\rangle
      =-\langle\phi,\kappa Z\rangle/q+
            \left\langle\kappa\phi,
                J_+\frac1{q+iM}+J_-\frac1{q-iM}\right\rangle .
$$
第一项无跳跃，第二项中 $1/(q+iM)$ 的跳跃是 $\psi(M)$，因为核为 $\epsilon/(\pi(\epsilon^2+(M-t)^2))$。另一份是 $\psi(-M)=0$。极限可在 $L^2(dD)$ 取，近处一致有界，远端有 $C(1+M)^{-2}$ 上盖。故极限向量与 $\phi$ 的配对等于 $\langle\kappa\phi,J_+\psi\rangle$。由 $\kappa$ 自伴，一并得到 $J_+\psi\in\operatorname{Dom}\kappa$ 及 (6)。

在 (5) 固定 $j$ 后限制到与 $\operatorname{supp}\psi$ 分离的正紧质量带，右侧无跳跃。若 $j\le0$，即使两带相交也无跳跃，因为唯一可能的接触项在 $j=-2$ 时用 $q-iM$。对所有 $j$ 分别取正质量紧带穷尽，得到 (3) 第一行的正号版。横反射给负号版。

## 真实正行上的二阶算子

记 $n(q,M)=[N_q]_-(M)$。以正行读 (5)，
$$
    [G(q)]_+(M)=
           \frac{2}{(q+iM)^3}+\frac{F(q,M)}{(q+iM)^2},\qquad
                F(q,M)=-\frac{2(q-iM)^2}{q^3}\,n(q,M).             \tag{7}
$$
$F$ 在所测虚轴紧段附近为 $L^2(dD)$ 值全纯函数，这里只限在相应稍大的正紧质量带。沿 $q=-iM$ 作 Taylor 展开
$$
               F(q,M)=F_0(M)+(q+iM)F_1(M)+(q+iM)^2 F_2(q,M).
$$
说明对角取值。以有限个圆盘覆盖所测虚轴紧段，每个圆盘的两倍大盘仍在条带且离零。由 $L^2$ 值 Taylor 级数，内盘上每一固定阶导数的逐质量上确界有 $L^2(dD)$ 上盖，具体用大盘 Cauchy 估计后作几何求和。交叠时在可数稠密点后取满测代表。因而 $F_0,F_1$ 局部二次可积，余项用稍小盘内的二阶导数同样估计。输出质量与所测段分离时无需展开。用分割后可逐盘取跳跃。

$(q+iM)^{-1}$ 的跳跃是 $\psi(M)$，以 $M$ 求导可知二次、三次幂的跳跃分别为 $i\psi'(M)$、$-\psi''(M)/2$。求导只在标量 Poisson 核上做，导数可移到光滑测试上。由 (6)–(7) 得
$$
      [\kappa J_+\psi]_+
          =-\psi''+b_1\psi'+b_0\psi,\qquad
                    b_1=i F_0,\quad b_0=F_1 .                       \tag{8}
$$
这一证明并未预设 $D$ 有密度。

## 反向配对消去两个系数

对实 $q\ne0$，置 $u(M)=iM/(q+iM)$。主张在 $I$ 上有
$$
                   [\kappa Z_q]_+=-u''+b_1u'+b_0u .                 \tag{9}
$$
确实与 $J_+\psi$ 配对时可将 $\kappa$ 移槽，再用 (3) 首行把输入限制在 $\psi$ 支撑内的正自旋。对 $Z$ 项，先以 02 的 $J_t H_0(\delta M)$ 代替。它在 $\Lambda>C\delta$ 上等于 $Z$，普通范数至多 $C\delta^{-1/2}$。与 $\kappa J_+\psi$ 在小长度部分配对的误差，截断项至多 $C\delta^{3/2}\|J_+\psi\|$，真正的 $Z$ 项由 $\mathbf1_{0<\Lambda\le C\delta}\kappa Z\to0$。故以支撑邻域上恒为一的 $\chi\in C_c^\infty(I)$ 有
$$
 \begin{aligned}
     \langle J_+\psi,\kappa Z_q\rangle
       &=\langle\kappa J_+\psi,J_+(\chi u)\rangle
         =\langle J_+\psi,\kappa J_+(\chi u)\rangle .
 \end{aligned}
$$
这里 $H_0(\delta M)\to1$ 在固定质量紧带上一致。用 (8) 在右式读出 (9)。

$u'=iq/(q+iM)^2$，$u''=2q/(q+iM)^3$。代入 (7) 后三次项完全抵消，留下
$$
      n(q,M)=\frac{i q^2}{2(q-iM)^2}
                   \big[b_1(M)q+b_0(M)M(q+iM)\big] .
$$
对正质量紧带内几乎每个 $M$，左侧全纯于 $|\Im q|<m_*$。同一满测集可先取全部非零实有理 $q$，再用上述全纯代表。右边的 $q=iM$ 位于条带内，所以方括号内的一次式必须在这里有二阶零点。故 $b_0=b_1=0$，$n=0$。横反射给另一行。至此证明 (3) 和 (2) 的向量部分。

由 $\kappa$ 对称，$-\partial_M^2$ 在 $C_c^\infty(I)$ 对 $dD$ 对称。对每个紧支测试，另一槽分别取在其支撑附近等于一和 $M$ 的平滑截断，得 $D''=(M D)''=0$ 于分布。故 $D'=0$，即 $dD=d_0\,dM$。由[混合稿末节的统一正剪切带](../../20261211-ising-c4-02-entropy/balance/mixed.md#纯剪切项的限制) 搬运到 $I$ 内得 $d_0>0$。

## 高带上的代价

置 $a(q)=\frac q2\int(q^2+M^2)^{-1}dD$，$q>0$。这是有理和式中的 $a(\sigma_{-\log q}X)$。由该式 $u_X=0$ 后的第二行及单位搬运，
$$
        \Re\langle v_q,N_q\rangle
              =B_X(q)-\tfrac12 q^2 a'(q) .
$$
左边由 (2) 为 $O(q^3)$，因为 $N_q=O(q^2)$，只在 $M\ge m_*$ 上使用 $v_q$，那里的范数为 $O(q)$。而
$$
      \frac{B_X(q)}{q^2}\to\tfrac12\int x^2\,d\zeta,\qquad
       a(q)=\frac{\pi d_0}4+
            \frac q2\int_{[m_*,\infty)}\frac{dD-d_0\,dM}{q^2+M^2}.
$$
后式可在零点取右导数，因差测度的变分乘 $M^{-2}$ 在高端可积。由此证 (4)。

**范围。** (1) 若只到有限阈值，(2) 没有排除一份兼具平坦低谱和非零高带代价的单条切线。此页没有证明真实切线具备指数尾，也未完成 Comparator C。
