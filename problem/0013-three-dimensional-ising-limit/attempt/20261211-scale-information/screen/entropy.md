# 单站预测的非线性部分与局部互信息

ising-c4-04，Lacia。采用 [格边局部估计](lower.md)、[替换稿 (3)–(4)](swap.md) 和 [全格宏观后验](../posterior.md) 的候选输入。本文从全格的差报告出发。宏观目标可以先做线性平滑，本稿的目标只读**一枚真自旋**。在该站须扣除一个比宏观信号更大的、可精确计算的线性预测。余下部分有正则的空间极限。

## 结论

取固定三维最近邻单位耦合、精确临界、零场无限自由态。$i=(x,x+e_j)$ 遍历全部正向格边，$X_i=\sigma_x-\sigma_{x+e_j}$，取独立标准高斯 $\xi_i$，$\mathcal U_s$ 给出所有 $\sqrt{s}\,X_i+\xi_i$。写
$$
       m_s(x)=E[\sigma_x\mid\mathcal U_s],\qquad
       l_s(x)=\text{在全部报告闭线性张成中对 }\sigma_x\text{ 的正交投影}.
$$
取 [宏观定标](../posterior.md) 的 $A_R,\ell_R=A_R^2/R^3$，令 $b_R=A_R/R^3\asymp g_R$。用 $G$ 记原格二点，以 $\omega(k)=2\sum_j(1-\cos k_j)$ 记格 Laplace 乘子，$d_*k=dk/(2\pi)^3$。定义只依赖原格量的两个常数
$$
         c_1=\tfrac12\int_{\mathbb T^3}\omega\widehat G^2\,d_*k,
         \qquad
         c_2=c_1^2-\tfrac12\int_{\mathbb T^3}
                                       \omega^2\widehat G^3\,d_*k.
$$
$\omega\widehat G$ 有界且 $\int\widehat G\,d_*k=1$，故二者有限。

固定任意 $s=s_R>0$ 使 $s_R^3\ell_R\to u\in(0,\infty)$。沿任意场律收敛列 $X_R\Rightarrow X$，记 $t=I_3 u$，$W$ 为独立标准白噪声。则
$$
  \boxed{\quad
     \frac{m_s(\lfloor Rz\rfloor)-l_s(\lfloor Rz\rfloor)}{b_R}
               \ \Longrightarrow\ M_{X,t}(z),
      \qquad M_{X,t}=E[X\mid X+t^{-1/2} W].
        \quad}                                                       \tag{1}
$$
右边本来由测试函数读出，这里得到均方连续的点版本。收敛指任意有限组点的联合分布和二次矩，可以同时带上原场的有限组紧支光滑读数。对数取自然底，以下为单站互信息的展开，
$$
  \boxed{\quad
    I(\sigma_0;\mathcal U_s)=
      c_1 s+c_2s^2+\frac{b_R^2}{2}\,E M_{X,t}(0)^2+o(b_R^2) .
    \quad}                                                          \tag{2}
$$
特别地，$s^3=o(b_R^2)$，$b_R^2=o(s)$。没有预先比较 $s^2$ 与 $b_R^2$ 的大小。$E M_{X,t}(0)^2$ 严格正，对每个固定 $t$ 在实际切线间有统一正下界和有限上盖。下面的证明不要求普通两点幂律。尚未证明余项除以 $b_R^2$ 后在不同切线上有相同极限。

## 尺度及既有上盖

以下用 L 和 S 分别标出 [格边下界](lower.md) 和 [替换稿](swap.md) 中的式号。为免与场单位 $b_R$ 混淆，(L3) 中的两个固定指数在本稿记 $a,b$，满足 $1/2<a\le b<3/4$。$g_r=\sqrt{G(\lfloor r\rfloor e_1)}$。暂取任意大整数 $d$，$s\le c\chi_d^{-1/3}$，$c$ 足够小，记
$$
 h=\sqrt{s},\quad B_r=r^{3/2}g_r^2,\quad S_r=r^{3/2}g_r,\quad
 k_r=r^{-1}+h g_r+h^2,\qquad
 w_\sigma(r)=g_r,\quad w_\nabla(r)=g_r k_r .
$$
这里 $B_r$ 是平方泡量级的**平方根**。$B_r,S_r$ 均有严格正的滑动增长幂，$S_r^2\asymp\chi_r$。下文尺度和用二幂层，最末层可截断。由 (L3) 对 $1\le r\lesssim d$ 有
$$
 \begin{split}
   &h^3 S_r\lesssim c^{3/2},\qquad
     h^2 B_r\lesssim c r^{-1/6},\qquad
     h^2\sqrt r\lesssim c r^{-\eta},\\
   &\sqrt r\,k_r\lesssim1,\qquad B_r k_r\lesssim1,\qquad
                                      h S_r k_r\lesssim1
 \end{split}                                                         \tag{3}
$$
其中 $\eta>0$。例如 $B_r k_r$ 的三项分别是 $\sqrt r\,g_r^2$、$h r^{3/2}g_r^3$、$h^2 B_r$。在 $O(d)$ 的较大盒中使用较小的 $c$，使 (L9)–(L10) 和 (S4) 可用于该固定倍数的 $d$。

设报告精度是 $[0,s]$ 中任意确定表，支撑在半径 $O(d)$ 的格盒。以下用 $M$ 记当前全体报告下的条件期望，未给出其它真自旋。对于格站或格边 $A$，即单个自旋或一格差，$H_{A,r}$ 表示 (L7) 与 (S4) 的全格局部响应，$H^0_{A,r}$ 为其无报告值。它们只读相应的 $Q_{r+1}$ 及内部噪声。对每个预先固定的矩阶 $p$，
$$
 \begin{split}
   \|H_{A,r}\|_p+\|H^0_{A,r}\|_\infty
                      &\le C_p w_A(r),\\
   \|H_{A,r}-H^0_{A,r}\|_p
                      &\le C_p w_A(r)\theta_r,\qquad
                             \theta_r=1\wedge(h/g_r).
 \end{split}                                                         \tag{4}
$$
单站的第二行由 (S4)，因 $g_r(h r^\theta+h^2 B_r+h^3 S_r)\lesssim h$。格边用 (L9) 及 $(h g_r^2+h^2)\le C(h/g_r) k_r$。$w_A$ 取 $\sigma$ 或 $\nabla$ 相应的一项。矩阶由选大的 (L9) 中 $p_0$ 支付。下文只涉及有限批这样的选择，常数 $c$ 可统一再减小。

## 局部量的外响应

下面把 (4) 中所需的一部分估计推广到任意局部量。对以 $o$ 为心、半径 $\ell$ 的局部自旋和本盒内报告所生成的随机量 $F$，写
$$
 D_r(F)=E[F\mid \mathcal Y_{o,r},\,\sigma_{Q_r(o)^c}]
                      -E[F\mid\mathcal Y_{o,r}],\qquad r\ge C_0\ell .
$$
$\mathcal Y$ 取 (L7) 的所有当前局部报告。若 $F$ 为无报告的静态自旋函数，记 $D^0_r(F)=E[F\mid\sigma_{Q_r(o)^c}]-EF$。对每个固定 $p\ge2$，有
$$
 \begin{aligned}
       \|D_r(F)\|_p &\le C_p(g_r/g_\ell)\|F\|_{2p},\\
       \|M(F)-E F\|_p &\le C_p\theta_\ell\|F\|_\infty
                                      &&(F\text{ 静态}),\\
       \|D_r(F)-D^0_r(F)\|_p
             &\le C_p(g_r/g_\ell)\theta_\ell\|F\|_\infty
                                      &&(F\text{ 静态翻号偶}).
 \end{aligned}                                                       \tag{5}
$$
后两行可用更大的固定 $p$ 证明后降阶。第一行允许 $F$ 依赖报告，但只依赖自身局部的、已经揭示的报告。$C_0$ 取充分大固定数，第一行在较小固定比例下只要局部支撑包含在 $Q_r$ 也可直接用收缩。另有 $\|D^0_r(F)\|_\infty\le C(g_r/g_\ell)^2\|F\|_\infty$ 于静态偶情形，由 (L5)。

**证明第一行。** 固定 $p$，令 $D$ 为 $d$ 的充分大固定倍，覆盖所有使用的半径。对随半径 $r$ 变化的矩阶取
$$
         q(r)=\frac{2p}{1+(r/D)^\beta},
$$
其中 $\beta>0$ 小于 (L9) 允许的 $\varepsilon$，且 $3\beta<3-2b$。归纳第一行时左边取 $q(r)$，右边恒用 $2p$。在尺度 $v\le r$ 的环作 (L17) 的小盒投影，小盒半径 $l=\lfloor v/L_*\rfloor$。若 $v\ge C_1\ell$，则 $l\ge C_0\ell$，且
$$
       1/q(r)-1/q(l)\ge c_p(v/D)^\beta .
$$
故乘积中中心变量 $D_l(F)$ 可用 $q(l)$，外腿可用 $C_p(D/v)^\beta$ 的矩阶，包括 (L19) 漂移中的两份外腿。取 (L9) 的 $p_0$ 足够大即可。注意此处分给 $F$ 的总阶数不超过 $2p$，不能对它在每个尺度都加倍。

先读 $Q_{C_1\ell}$ 以内的报告，若 $r$ 较小则读至 $r$。在 $r\gg C_1\ell$ 时，以 (L5) 的密度比作两预测相减，初始费用至多 $C(g_r/g_\ell)\|F\|_{2p}$。对相近半径直接收缩。以下环不再改变 $F$ 的报告坐标，给定初始资料后 (L11) 适用。用 (L18)–(L20) 的条件化和投影，当前环对差的增量至多
$$
         C(g_r/g_v)\|D_l(F)\|_{q(l)}\, h\,J_v(h_v)
                                      (1+h\,J_v(h_v)),              \tag{6}
$$
其中 $h_v=h(D/v)^{\beta/2}$，$J_v(k)=v^{1-\gamma}+k B_v+k^2 S_v$，$\gamma$ 取 (S3) 的贴壁指数。固定矩阶常数和 $K_W,K_1,K_2$ 已并入 $C$。在近环，先在给出外真图样的条件先验中作局部投影，中心小盒不触该壁，可减同一全格局部基线。对这个分支取联合 $q(r)$ 范数而不取最坏外图样，中心腿仍为全格 $D_l(F)$ 的范数。此时 $g_r/g_v\asymp1$。远环中转换固定外边界报告律的密度有界。(6) 的 $h$ 而非 $h_v$ 来自 (L12) 的输出阶 $q(r)\le 2p$。若在给定外图样下算随机积分，也可直接对包括初始外图样的联合过滤用 (L12)。

由 $\gamma>1$，且 $h_v$ 按 (L16) 有相应小量，
$$
       \sum_{v\le D} h J_v(h_v)=o_{c\downarrow0}(1)
$$
一致成立。例如第一项直接可和，第二项用 $h_v^2 B_v\lesssim c v^{-1/6}$，末项用 $h_v^3 S_v\lesssim c^{3/2}(v/D)^{(3-2b-3\beta)/2}$。将较小半径的上盖代入 (6)，用 $g_l\asymp g_v$，吸收后得第一行。

**证明第二行。** $F$ 静态时，先在 $C_1\ell$ 内用 (L14)，费用至多 $C(h/g_\ell)\|F\|_\infty$。对于之后的每个环，只用 (L11)、(L17) 和刚证第一行。中心腿直接取固定的 $2p$，故无需随尺度升阶。其余估计和 (6) 相同，去掉外边界密度因子，$h_v$ 换成 $h$。于是追加费用至多
$$
       \frac{C h\|F\|_\infty}{g_\ell}\sum_{v\le D}g_v J_v(h)
                                     \le\frac{C h\|F\|_\infty}{g_\ell}.
$$
最后一步的三项分别用 $\sum g_v v^{1-\gamma}\lesssim1$、$\sum v^{3/2}g_v^3\lesssim1$ 和 $h^2\sum B_v\lesssim1$。再用平凡收缩。

**证明第三行。** 仅需考虑 $\|F\|_\infty\le1$、$\theta_\ell=h/g_\ell<1$。初始报告只在 $Q_{C_1\ell}$ 内，若 $r$ 远大于 $C_1\ell$，写 $L$ 为 (L5) 的密度。对
$$
          \frac{M((L-1)F)-M(L-1)M(F)}{M(L)}
$$
减去无报告值。用 (L14) 分别估计各静态量的变化，得 $C(g_r/g_\ell)h/g_\ell$。若 $r$ 与 $\ell$ 可比，对给定和未给定外图样两支分别用 (L14) 的长方体和全格版本即可。

以后各环在中心腿把 $D_l(F)$ 拆成 $D^0_l(F)$ 和误差。对误差用 (6) 已说明的矩阶分配，按归纳吸收。对 $D^0_l(F)$ 用静态偶上盖 $C(g_v/g_\ell)^2$，外腿可取固定矩阶。因此总费用至多
$$
          C\sum_v(g_r/g_v)(g_v/g_\ell)^2 h J_v(h)
                           \le C(g_r/g_\ell) h/g_\ell .
$$
分拆只用于每个增量的协方差及漂移系数，均对中心腿线性。至此得 (5)。

## 观察后的三点

若 $A,B,C$ 分别为单站自旋或一格差，记 $\kappa_M$ 为当前报告后的累积量。取三处首端中最近的一对为 $A,B$，最近距离加一为 $\ell$，总直径加一为 $r$。有
$$
       \|\kappa_M(A,B,C)\|_2
         \le C_*\frac{g_r}{g_\ell}\theta_\ell
                         w_A(\ell)w_B(\ell)w_C(r).                  \tag{7}
$$
这里 $C_*$ 为固定常数。在两个位置距离加一为 $v$ 时另有
$$
       \|\operatorname{Cov}_M(A,B)\|_4\le C_* w_A(v)w_B(v)           \tag{8}
$$
及任意预设固定矩阶版本，直接由 (L17)、(4)。

**证明 (7)。** 先取 $r\gg \ell$。给定报告，把两处近点按半径 $c_1'\ell$ 作局部投影，远点按半径 $c_1' r$ 作投影，常数 $c_1'>0$ 充分小。用 $A',B',C'$ 记对应 $H$，用 $A^0,B^0,C^0$ 记静态投影。由局部条件独立和累积量对加常量的不变性，三点累积量不变。$\ell$ 过小时两处近点直接保留自身，此时 $A'=A^0=A,B'=B^0=B$，不要求它们之间有条件独立。对 $A'$ 的均值有
$$
           \|M(A')\|_p \le C_p\theta_\ell w_A(\ell)
$$
由 (4) 和 (5) 第二行对静态奇部的估计。$B'$ 同样。以下的矩阶只需固定有限数。写
$$
 \begin{split}
  \kappa_M(A',B',C')
      &=\operatorname{Cov}_M(A'B',C')
          -M(A')\operatorname{Cov}_M(B',C')
          -M(B')\operatorname{Cov}_M(A',C') .
 \end{split}
$$
任一局部量 $P$ 只读两近点的局部记录时，$\operatorname{Cov}_M(P,C')$ 可先把 $P$ 换成 $D_{c_2' r}(P)$，中心取近点之一，常数 $c_2'>0$ 使支撑不碰远点。这是 (L17) 的同一条件化，所用报告均已知。故由 (5) 第一行，后两项已满足 (7)。第一项把 $A'B'$ 换成 $A^0B^0$，误差局部范数至多 $C_p\theta_\ell w_A(\ell)w_B(\ell)$，仍用 (5) 第一行。

余下 $P=A^0B^0$ 为静态偶量。用 (5) 第三行把 $D_{c_2'r}(P)$ 换成静态 $P_0=D^0_{c_2'r}(P)$，代价如 (7)。$P_0$ 上确界至多 $C(g_r/g_\ell)^2 w_A(\ell)w_B(\ell)$。远点 $C'$ 换成 $C^0$ 再花 $\theta_r w_C(r)$。$P_0 C^0$ 为静态奇量，故其后验均值以及两后验均值之积按 (5) 第二行都有同一因子 $\theta_r$。利用
$$
            (g_r/g_\ell)^2\theta_r\le C(g_r/g_\ell)\theta_\ell
$$
得 (7)。若 $r\asymp\ell$，无需两近点再投影，直接对 $A^0 B^0 C^0$ 和各单点用 (5) 第二行，并用 (4) 控制换元。$r$ 有界包括三个位置重合，也由同一论证处理。

## 平方和

令 $A=\sigma_0$，$X_j$ 遍历首端在 $Q_{O(d)}$ 的格边。由 (7) 得关键上盖
$$
       \left(\sum_{j,k} E|\kappa_M(\sigma_0,X_j,X_k)|^2\right)^{1/2}
                                \le C h B_d .                       \tag{9}
$$
先固定 $\ell,r$ 两档，位置数至多 $C\ell^3r^3$。若两近点都是差，该档开方后的上盖为
$$
             C B_r\,\ell^{3/2}g_\ell\theta_\ell k_\ell^2 .
$$
后半因子对 $\ell\le r$ 求和至多
$$
       C\sum_{\ell\le r}\left(h\ell^{-1/2}
                       +h^2\ell^{3/2}g_\ell^3+h^4 S_\ell\right)
                          \le C h ,
$$
依次使用 $g_\ell\theta_\ell\le h$、$\theta_\ell\le1$ 和 (3)。若两近点是一枚自旋和一枚差，开方后为
$$
             C B_r k_r\,\ell^{3/2}g_\ell\theta_\ell k_\ell .
$$
对 $\ell$ 求和至多 $C h B_r k_r(\sqrt r+B_r+h S_r)\le C h B_r$，见 (3)。最后按 $r$ 求和即 (9)。

记 $C_0(j)=E[\sigma_0 X_j]$，$V(j)=\operatorname{Cov}_M(\sigma_0,X_j)$，$D(j,k)=\operatorname{Cov}_M(X_j,X_k)$。在任意确定 $|a_j|\le1$ 下，另有
$$
     \left(\sum_k E\left|\sum_j a_j V(j)D(j,k)\right|^2\right)^{1/2}
                           \le C B_d ,                              \tag{10}
$$
$V$ 换成 $C_0$ 也成立。由 (8) 和 Hölder，左边由两个确定核 $g_r^2 k_r$ 与 $g_v^2 k_v^2$ 的卷积二次范数上盖，$r,v$ 分别为 $0,j$ 和 $j,k$ 的距离加一。每组壳用小支撑一侧的一次范数，代价至多
$$
     C B_r B_v k_r k_v^2 \min(r,v)^{3/2}.
$$
因 $r\ge v$ 时 $k_r\le C k_v$，交换后只需加总 $r\ge v$ 的上式。先加 $v$ 得总费用
$$
         C \sum_r B_r k_r(1+h^2 B_r^2+h^4 S_r^2)\le C B_d ,
$$
其中分别用 $k_r\lesssim1$、$(B_r k_r)(h^2 B_r)\lesssim1$ 和 $(h S_r k_r)(h^3 S_r)\lesssim1$。这证明 (10)。

## 小盒线性预测的余量

在边长 $O(d)$ 的任意格盒中给出全部或部分格边报告，盒包含原点。令 $Y_j=s X_j+\sqrt{s}\,\xi_j$，$M$ 只给定所选报告。由 (9)–(10)，有
$$
       \left\| M(\sigma_0)-\sum_{j\ {\rm 已读}} C_0(j)Y_j\right\|_2
                                      \le C s^{3/2} B_d .           \tag{11}
$$
**证明。** 从精度零到 $s$ 同步增加所选边的精度，报告按 (L11) 耦合，$W$ 为创新布朗运动。下列矩阵只用已读坐标，$M_v$ 在精度 $v$ 取值。由乘积求导，
$$
  d V_v(j)=\sum_k\kappa_{M_v}(\sigma_0,X_j,X_k)\,dW_k
                   -\sum_k V_v(k)D_v(k,j)\,dv .
$$
因此在联合的二次范数（测度取格边计数与报告律之积）中，$\|V_v-C_0\|\le C(\sqrt s\,h+s)B_d\le C sB_d$，对 $0\le v\le s$ 一致。又由 (L11) 和 (10)，
$$
          \left\|\sum_j C_0(j)M_v(X_j)\right\|_2
                                    \le C\sqrt s B_d .
$$
对 $M_v(\sigma_0)-\sum_j C_0(j)Y_j(v)$，扩散系数为 $V_v-C_0$，漂移为 $-\sum C_0(j)M_v(X_j)$。积分即得 (11)。

## 线性投影与格点连续性

记 $\Gamma$ 为格边信号的协方差，$D_{\rm lat}$ 为三方向格差的向量乘子，$D_{\rm lat}^*D_{\rm lat}=\omega$。$\widehat\Gamma=\widehat G D_{\rm lat}D_{\rm lat}^*$ 有界。$C_0$ 在距离 $v$ 壳上由 $C g_v^2/v$ 上盖，既可用 (8) 的无报告版，也可用 (L4) 分别在两端条件化。故 $C_0\in\ell^2$，距原点 $\ge d$ 部分的二次范数至多 $C\sqrt d\,g_d^2$。标准线性回归给
$$
 \begin{split}
     l_s(0)&=\sum_j \big[(I+s\Gamma)^{-1} C_0\big]_jY_j,\qquad
         E l_s(0)^2=s\int\frac{\omega \widehat G^2}
                                     {1+s\omega\widehat G}\,d_*k,\\
     \left\|l_s(0)-\sum_{j\ {\rm 局部}}C_0(j)Y_j\right\|_2
                             &\le C(h^3+h\sqrt d\,g_d^2),
 \end{split}                                                         \tag{12}
$$
其中局部报告包含 $Q_{d/2}$ 的全部格边。首行的无穷和在均方下取，第二行由 $Y$ 的协方差 $s(I+s\Gamma)$ 和逆算子的一阶差上盖得到。

现在固定 $s^3\ell_R\to u$，取 $d=\lfloor\epsilon R\rfloor$，$\epsilon$ 固定且充分小，确保任意所用固定倍数的 $d$ 位于局部估计的允许范围。$Q$ 为边长 $O(d)$ 的格立方，中心考察站 $x$ 到 $Q^c$ 的距离至少 $d/2$。记
$$
     m^0_{x,Q}=E[\sigma_x\mid\sigma_{Q^c}],\qquad
     n_s(x)=m_s(x)-l_s(x).
$$
对 $Q=Q_d(0)$ 和 $x\in Q_{d/2}(0)$，由 (11)–(12) 及 (S4) 的移心版本，
$$
 \limsup_R\sup_{x\in Q_{d/2}}
      \frac{\|n_s(x)-E[m^0_{x,Q}\mid\mathcal U_s]\|_2}{b_R}
                            \le C \epsilon^{3/2-2b} .                \tag{13}
$$
确实把预测分成仅与 $Q$ 相交的格边报告的预测与全格增量。后者恰是 $E[H^\sigma_{x,Q}\mid\mathcal U_s]$，因为给定真外自旋后局部条件核不读其余报告。在 (S4) 中可以取更精确的 $C g_d(h+h^2 B_d+h^3 S_d)$ 上盖，按 (S4) 的证明即可，但其原式亦足够。对固定 $\epsilon$，$h^3/b_R=O(1/B_R)\to0$，$h\sqrt d\,g_d^2/b_R\to0$，且
$$
       h^3 B_d/b_R\lesssim B_d/B_R\lesssim\epsilon^{3/2-2b}.
$$
(S4) 的前两项按 (S5) 为 $o(b_R)$，末项同样给出所需的幂。

沿格路对无报告条件磁化用 (L4)，再条件到共同的 $Q^c$ 上，得 $|m^0_{x,Q}-m^0_{y,Q}|\le C|x-y| g_d/d$，$x,y\in Q_{d/2}$。故
$$
  \limsup_R\sup_{|x-y|\le\eta R}
        \frac{\|n_s(x)-n_s(y)\|_2}{b_R}
       \le C\left(\epsilon^{3/2-2b}+\eta\epsilon^{-1-b}\right)
                      \qquad (0<2\eta<\epsilon).                    \tag{14}
$$
这里平移 $Q$ 即可，常数与 $\epsilon,\eta$ 无关。用固定小 $\epsilon$ 还得 $\sup_R\|n_s(0)\|_2/b_R<\infty$。

## 识别极限

对固定光滑紧支窗 $f$，全格宏观后验给
$$
       A_R^{-1}\sum_x f(x/R)m_s(x)
                    \ \Longrightarrow\ E[X(f)\mid X+t^{-1/2}W],
$$
且二次矩收敛。另一方面，$l_s$ 的谱由 $Cs\widehat G$ 一致上盖，见 (12) 及 $\omega\widehat G$ 有界。因此把 $m_s$ 换成 $n_s$ 不影响该收敛。将 $f$ 取为以 $z$ 为心、半径 $\eta$ 的固定光滑概率窗。因 $R^3 b_R=A_R$，按 (14) 和 Riemann 和，其格读数与 $n_s(\lfloor Rz\rfloor)/b_R$ 的均方根差在先 $R\to\infty$ 后 $\eta\downarrow0$ 时趋零。由二次矩收敛，极限后验的一切此类概率窗读数在 $L^2$ 中为共同 Cauchy 族，给出与窗无关的点版本。它的均方连续性也由 (14) 传递。有限组点同时逼近得 (1)，与真场读数的联合收敛用 [全格后验 (2)](../posterior.md) 即可。

上盖已由 (13) 得到。取一枚非零紧内正窗 $f$，$E X(f)^2$ 在切线族上一致离开零。只做单窗线性预测就有
$$
   E M_{X,t}(f)^2
      \ge \frac{(E X(f)^2)^2}{E X(f)^2+t^{-1}\|f\|_2^2}.
$$
左边至多为 $\|f\|_1^2 E M_{X,t}(0)^2$，这证明所需下盖。

## 单站互信息

线性投影的正交性给 $E m_s(0)^2=E l_s(0)^2+E n_s(0)^2$。还有 $\|m_s(0)\|_6\lesssim h$。事实上取上述固定 $\epsilon$，局部报告下用 (5) 第二行于单自旋，外部增量用 (S4) 得 $O(g_d)$，且 $g_d=o(h)$。在 (12) 中 $l_s/h$ 为有界方差高斯加 $h$ 倍的一枚有号自旋线性组合，该组合方差有界，并由 [有号线性量次高斯 (1)](../../20261211-tangent-uniqueness/rigidity/subgaussian.md) 有一致六阶矩。于是
$$
 \begin{split}
   E m_s(0)^4
      &=E l_s(0)^4+O(h^3\|n_s(0)\|_2)\\
      &=3(2c_1)^2s^2+O(h^6)+o(b_R^2).
 \end{split}
$$
首行用 Cauchy，第二行用高斯部分与自旋部分独立且各自中心化，前者的方差为 $2c_1 s+O(s^2)$。又 $h^6=o(b_R^2)$。二元熵的缺口
$$
       \tfrac12(1+m)\log(1+m)+\tfrac12(1-m)\log(1-m)
             =\tfrac12 m^2+\tfrac1{12}m^4+O(m^6)
$$
在 $[-1,1]$ 上有统一余量，端点用连续延拓。取 $m=m_s(0)$，平均并在 (12) 中展开到 $s^2$，结合 (1) 即 (2)。

本稿以 [混合报告稿](swap.md) 的局部结论控制微观余量，以 [全格后验稿](../posterior.md) 只识别宏观读数，故没有把分布场收敛直接当成原位收敛。单站展开没有自动排除不同尺度上的振荡。
