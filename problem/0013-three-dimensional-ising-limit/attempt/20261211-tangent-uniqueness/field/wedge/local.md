# 临界角下局部磁化的精确上确界

用[全几何四点 (2)](../../../20261211-ising-c4-09/growth.md)、[受控首根权 (3)](../../../20261211-ising-c4-09/dosage.md)、[临界角混合磁荷](../sector/edge.md)的候选输入。把远端改为任意局部观测站。以下仍是数学工作稿。

## 比较定理

对题定模型的任意两条实际磁切线按各自任意正单位取 $X,Y$。记 $K_X,K_Y$ 为零场径向二点，
$$
   R(r)=K_X(r)/K_Y(r),\qquad k=\sup_{r>0} R(r),\qquad
            H_*=\sup_{0<s\le r}\frac{R(r)}{\sqrt{R(s)}} .
$$
假设 $H_*<\infty$，于是 $k\le H_*^2$。对复源 $z$、实测试窗 $p$ 记
$$
       m^X(z;p)=\frac{E[X(p)\exp X(z)]}{E\exp X(z)} .
$$
有模型常数 $\delta>0$，每个 $0<t\le\delta k/H_*$ 满足
$$
 \boxed{\qquad
   \sup_{h,u,p}\frac{\Re m^X(h+\mathrm i u;p)}
                    {\Re m^Y(t(h+\mathrm i u);p)}
              =\frac{k}{t},\qquad |u|\le h/\sqrt3 .
       \qquad}                                                      \tag{1}
$$
$h,p$ 为非负非零光滑紧支体窗，$u$ 为实光滑紧支体窗，两个位置支撑可交叠。假设仅要求上述按内外尺度排序的比值有限，未用 $\sup_s 1/R(s)<\infty$。若另固定 $\theta_0<\pi/6$，两边可各自取不同的虚部 $|u|,|u'|\le h\tan\theta_0$，此时 $\delta$ 可依赖 $\theta_0$。

量 $H_*$ 也是大强度的必要比较量。由[环带稿 (5)](../../../20261211-ising-c4-09/annulus.md)在实源上给出的下界，若左边等于 $k/t$ 且 $k$ 有限，则 $t\le C k/H_*$。这确定了可用剂量比的量级，未确定阈值常数。

## 固定观测站的核

先在题定原格，固定 $x$。置
$$
 \begin{aligned}
    k_i&=G(x,i),\quad L_x(f)=\sum_i k_i f_i,\quad d\mu_f(i)=k_i f_i,\\
    P_{ij}&=G(i,j)/(k_i k_j),\qquad
    p_{ijl}=\min(P_{ij},P_{il},P_{jl}),\\
    W_{ijl}&=k_i k_j k_l p_{ijl}
        =\min\{k_i G(j,l),k_j G(i,l),k_l G(i,j)\}.
 \end{aligned}
$$
保留重合标签。用 $W(i,f,f)$ 表在后两处对源积分。定义
$$
 \begin{aligned}
    E_{3,x}(f)&=\sum_{i,j,l} W_{ijl} f_i f_j f_l,\\
    E_{5,x}(f)&=\sum_i \frac{f_i}{k_i} W(i,f,f)^2
        =\int\left(\iint p_{ijl}\,d\mu_f(j)\,d\mu_f(l)\right)^2d\mu_f(i).
 \end{aligned}                                                      \tag{2}
$$
关键性质为
$$
                       P_{ij}\ge c\min(P_{iv},P_{vj}).             \tag{3}
$$
等价地，$G(i,j)G(x,v)$ 至少为另外两种配对积中较小者的常数倍。由同一四点缺口的下盖和上盖本身不能直接推出这个四点距离事实。一个几何证明如下。以 $1\vee|\cdot|_\infty$ 为距离，令 $D=\max(d(i,j),d(x,v))$，$d$ 为这两距离中的较小者。交换两对以使 $D=d(i,j)$。可交换 $i,j$ 使 $d(i,x)\ge D/2$。若 $d(j,v)\ge d/4$ 则取 $(ix)(jv)$ 即可。否则 $d(i,v)\ge D-d/4$ 且 $d(j,x)\ge3d/4$，取 $(iv)(jx)$。二点滑动幂和定倍程比较给 (3)。

## 局部的五次系数

记 $m_x(f)=E_f\sigma_x$。有
$$
        -[s^3]m_x(sf)\asymp E_{3,x}(f),\qquad
           [s^5]m_x(sf)\asymp E_{5,x}(f).                          \tag{4}
$$
三次和五次下盖分别用全几何四点与[六点稿 (3)](six.md)固定 $x$ 的 Jensen 式。在后者取远站符号 $o=x$、另一站为 $i$，再对 $f_i$ 求和。无需送远。

五次上盖也沿用六点稿的逐系数三阶比较。给定五枚源标签，取 $a,b$ 使 $P_{ab}$ 最小，记最小值为 $m$，余三枚为 $i,j,l$。设 $M$ 是五枚标签任取三枚的 $p$ 的最大值。对
$$
 \kappa_6(x,a,b,i,j,l)
       \le 2G(a,b)U(x,i,j,l)
                +2\sum_{\mathrm{cyc}(i,j,l)} k_i U(a,b,j,l)
$$
同除五枚源标签的 $\prod k$，其中 $U=-\kappa_4$。第一项至多 $C m M$，其余项分别由
$$
         C\min(P_{ab}P_{jl},P_{aj}P_{bl},P_{al}P_{bj})
$$
上盖。若 $P_{jl}\le C_0 M$ 即成。否则用 (3)，可交换 $a,b$ 使 $P_{aj}\le m/c$。又 $p_{bjl}\le M$，故 $P_{bl}\le M/c$，只需 $C_0>1/c$。这证明了同一上盖。取达到 $M$ 的三标 $v,w,y$，另两枚为 $s,t$，则 $mM\le p_{vwy}p_{vst}$。对所有可能分法的乘积求和，再对 $\mu_f^{\otimes5}$ 积分即得 (4)。

## 沿用临界角插值的条件

写 $f=f_++f_-$，$f_\pm\ge0$，$Z_\theta(f)=e^{\mathrm i\theta}f_++e^{-\mathrm i\theta}f_-$，$0\le\theta\le\pi/6$。对 $w_\pm\le f_\pm$ 取 $w=w_++w_-$。定义
$$
 J_{\theta,x}(w)
     =E_{3,x}(w)-4\sin^2\theta\big(E_{3,x}(w_+)+E_{3,x}(w_-)\big),
 \qquad V_{\theta,x}(w)=J_{\theta,x}(w)+E_{5,x}(w).
$$
这里直接用最小配对核。其与[插值稿](../sector/transfer.md)的真实三次系数版本逐项可比，因为纯色系数为 $1-4\sin^2\theta\ge0$，混合系数为一。要精确展开时仍使用真实系数。

有常数 $c,C>0$，对全部 $x$、角度和两种非负窗，
$$
 \boxed{\quad
  \sup_{w_\pm\le f_\pm}\{L_x(w)-C V_{\theta,x}(w)\}
       \le\frac{\Re m_x(Z_\theta(f))}{\cos\theta}
       \le\sup_{w_\pm\le f_\pm}\{L_x(w)-c V_{\theta,x}(w)\}.
       \quad}                                                       \tag{5}
$$
所有子权均非负。以下说明[实轴插值](../sector/transfer.md)和[临界角合并](../sector/edge.md)在这个局部核上所需的修改。

### 实轴增量

对任意非负源 $h$，有 $0\le u\le h$ 使 $L_x(u)\ge c m_x(h)$、$E_{3,x}(u)\le L_x(u)$。事实上按[局部变分 (1)](../../../20261211-ising-c4-09/envelope.md)的上盖先取使 $L_x(v)-c_1 E_{3,x}(v)\ge m_x(h)$ 的 $v$，再将 $v$ 缩小一个统一倍数即得。

对 (2) 的三线性型仍有
$$
 \begin{aligned}
 E_{3,x}(g,g,u)&\le\epsilon L_x(u)+C_\epsilon E_{5,x}(g),\\
 E_{3,x}(g,u,u)&\le C\big(L_x(u)+E_{5,x}(g)\big)
                           \qquad (E_{3,x}(u)\le L_x(u)).
 \end{aligned}                                                       \tag{6}
$$
核对两点。令 $B_i(t)=\{j:P_{ij}\ge t\}$，由 (3)，
$$
 E_{3,x}(a,b,d)\asymp
       \int d\mu_a(i)\int_0^\infty
                    \mu_b(B_i(t))\mu_d(B_i(t))\,dt .
$$
对两枚后标 Cauchy 再轮换锚点，给出
$E_{3,x}(g,g,u)\le C E_{3,x}(g)^{2/3}E_{3,x}(u)^{1/3}$
和 $E_{3,x}(g,u,u)^2\le C E_{3,x}(g,g,u) E_{3,x}(u)$。另令
$V_g(i)=\iint p_{ijl}\,d\mu_g(j)d\mu_g(l)$。按 $p_{ijl}$ 从小到大排列。若至当前值 $p_{ijl}$ 的总贡献至少 $\epsilon/2$，则 $V_g(j),V_g(l)\ge c\epsilon/2$。因为 $P_{ij},P_{il}\ge p_{ijl}$，对每一在先或同值的对 $a,b$，由 (3) 得 $p_{jab},p_{lab}\ge c p_{iab}$。于是 $g_*=g\mathbf1_{\{V_g\ge c\epsilon/2\}}$ 有 $V_g\le\epsilon/2+V_{g_*}$ 和 $E_{3,x}(g_*)\le2 E_{5,x}(g)/(c\epsilon)$。将上一组不等式用于 $g_*$ 再用 Young 得 (6)，其中第一式的阈值可先缩小固定倍。

在 $h=f-g$ 取上面的 $u$。以 (4)、(6) 代入[实轴插值 (2)–(5)](../sector/transfer.md)，即有 $m_x(f)-m_x(g)\ge c m_x(f-g)-C E_{5,x}(g)$。其余正实部表示与三点差商不依赖观测位置，便得该稿 (1) 的两个局部版本。特别是去掉非负余项后得到 (5) 左端。

### 切割权的首根

按[切割 (3)](../sector/cut.md)以 $D m_x$ 和 $L_x$ 取权，$D$ 为后定的大常数。所得 $w$ 满足
$$
     w_A=f_A,\qquad L_x(w_B)=D m_x(f_B),\qquad
           L_x(w_S)\le D m_x(f_S)\quad(S\subset\operatorname{supp}f).
$$
在第 $j$ 环带 $B_j(x)$ 内任意子集 $S$，$G(x,i)\asymp q_j$，由[环带稿 (1)](../../../20261211-ising-c4-09/annulus.md)，
$$
                 \sum_{i\in S}w_i\le C_D Q(+\infty\,\mathbf1_S).
$$
故该环的任意子权 $v$ 满足 $E_3(v)\le C_D\sum_i v_i$，此处 $E_3$ 是远端三次直径能量。按[小剂量稿 (3)](../../../20261211-ising-c4-09/dosage.md#正实场上三阶的逐点分配)中同一求和，全体环带合并后的任意子权仍满足此式。具体地，设各环子权总质量为 $a_j$，则 $q_j a_j^3\lesssim E_3(v_j)$ 给 $a_j\le C_D/\sqrt{q_j}$。层差不超过一的三标用相邻两环的能量准次可加，其余按最大层 $j$ 的贡献至多
$C q_j a_j(\sum_{\ell\le j}a_\ell)^2\le C_D a_j$。
所以由[首根上盖 (2)](../../../20261211-ising-c4-09/radius.md)有 $F(w)\le C_D$。

### 平方和合并

用 $S_i(z)=\Gamma_{xi}(z)/k_i$。按[临界角稿 (3)–(4)](../sector/edge.md)，
$$
 \begin{aligned}
      1-\Re[(1+\mathrm i u)S_i(Z_\theta(f))]
            &\ge (1-S_i(f))^2/8
                                  &&(|u|\le1/\sqrt3),\\
        \sum_i k_i f_{A,i}(1-S_i(f_A/2))^2
            &\ge c_D E_{5,x}(f_A).
 \end{aligned}
$$
后一行用 $S_i(\sqrt s f_A)=E e^{-s U_i}$ 时，$E U_i\asymp W(i,f_A,f_A)/k_i$。故平方按 $k_i f_{A,i}$ 加权恰与 (2) 可比，三次矩的同一加权和由 (4) 与 $F(f_A)\le C_D$ 控制。$T_x=m_x+(m_x-Dm_x[f])/2$ 满足[同向稿 (5)](endpoint.md#去掉三次项后的-ghs)，因证明本来就在单站进行。余下取凸组合、分配 $w_\pm$ 及将 $w_B$ 的混合项交给 $L_x(w_B)+[s^5]m_x(sw)$，逐步用[临界角稿 (5) 及紧随两式](../sector/edge.md#切割后合并两种上盖)，得到 (5) 的右端。常数不依赖 $x$。

## 保留精确线性系数

在连续核上对观测点 $x$ 令
$$
                  b_i=\frac{K_X(x,i)}{k K_Y(x,i)}
                       =\frac{R(|x-i|)}k\le1 .
$$
在重合点可任意指定，积分不受影响。若 $w_\pm\le f_\pm$，则 $t b w_\pm\le t f_\pm$，且
$$
 \begin{aligned}
    (k/t)L_{x,Y}(t b w)&=L_{x,X}(w),\\
              k J_{\theta,x,Y}(b w)&\le C(H_*/k)^2 J_{\theta,x,X}(w),\\
              k E_{5,x,Y}(b w)&\le C(H_*/k)^4 E_{5,x,X}(w).
 \end{aligned}                                                       \tag{7}
$$
先证三次核。用 $W_X$ 的最小配对，重排为 $(x i)(j l)$，记 $s=|j-l|$、$r=\max(|x-j|,|x-l|)$。于是
$$
      k b_i b_j b_l\frac{W_{Y,ijl}}{W_{X,ijl}}
               \le\frac{b_j b_l}{R(s)}
               \le C(H_*/k)^2 .
$$
若 $s\le r/2$，两枚源标签到 $x$ 的距离都至少 $s$，逐枚用 $H_*$ 即可。若 $s>r/2$，由 $s\le2r$ 和滑动幂，远标签的 $b$ 至多 $C R(s)/k$，另一枚至多一，再用 $H_*^2\ge k$。三次式每个标签的系数非负，故可积分。五次核的相应比值正好是共用标签 $i$ 的两个三次比值之积，因为 $K_X(x,i)/K_Y(x,i)=k b_i$。这给出 (7)。

取 $t H_*/k$ 足够小使 $C(t H_*/k)^2$ 和 $C(t H_*/k)^4$ 都不超过 (5) 中两惩罚常数之比。则 $Y$ 的下盖乘以 $k/t$ 对权 $t b w$ 已控制 $X$ 上盖对权 $w$ 的读数。若两边可各选不同相位且 $\theta_0<\pi/6$，按各自分解比例分配同一个总权。此时 $J_{\theta_0,x}$ 在 $E_{3,x}$ 与 $(1-4\sin^2\theta_0)E_{3,x}$ 之间，故可另缩小 $\delta$。

## 连续传递与取上确界

以下说明 (5) 如何用于两枚切线，不必对每个观测点选取可测的最优权。在分别实现 $X,Y$ 的两列格宽上，以各自单位取格胞常值场。同一连续位置 $x$ 的观测站各取其所在格胞。给定 $h,u$，用固定 $\theta=\pi/6$，$f=h/\cos\theta$，$f_\pm=(f\pm u/\sin\theta)/2$。格胞源仍取各自单位乘相应格胞积分。若用独立相位非零小角则取 $\theta=\theta_0$，纯实时直接取 $f=h$。

固定 $x$ 和任意子列。$X$ 的上盖权按[六点传递](six.md#连续传递)实现为被 $f_\pm$ 控制的格胞内密度，抽子列弱收敛到某 $w_\pm\le f_\pm$。具体每格取 $f_\pm$ 乘该格的实际取权比例。$Y$ 的下盖使用 $t b w_\pm$ 的格胞积分。乘观测站各自的磁单位后，(5) 各项恰使用相应的格胞二点。各次积分可直接传递。坐标分离时二点局部一致收敛，近对角用
$$
    W_{ijl}\le k_i G(j,l),\qquad
       \frac{W_{ijl}W_{iab}}{k_i}\le k_i G(j,l)G(a,b).
$$
格胞核的三个因子分别由固定紧集上的 $C|x-i|^{-2b_0}$、$C|j-l|^{-2b_0}$、$C|a-b|^{-2b_0}$ 上盖，其中 $b_0<3/4$ 是滑动幂的上参数。积分变量互不重复，乘积局部可积。与六点稿相同，先截掉任意两标近对角再送截断宽度至零。$G$ 在这些式中指相应格胞核或其连续极限。为传递只需几乎处处的分离点核及格胞极限，完全重合处的写法不影响结论。

由 (7) 得 $X$ 的读数减去 $k/t$ 倍 $Y$ 的读数的逐点上极限非正。若上极限为正，先选实现该上极限的子列，再作上面的取权即得矛盾。这一步不要求任一切线上局部复磁化先有指定的逐点版本。取非负 $p$ 积分，格胞读数的模在其撑集上一致有界，由[复截断二点 (7)](README.md)沿径向积分和二点局部可积。反向 Fatou 及固定窗的矩传递给 (1) 上盖。分母由[实部下盖](../../../20261211-ising-c4-09/coefficient/minimum.md)至少为相应正实场读数，后者由正的线性项和单调性严格为正。

反向只需 $u=0$，令正窗强度先趋零，再把观测窗和源窗缩到相距任意固定 $r>0$ 的两点，即得到 $R(r)/t$。取 $r$ 的上确界完成 (1)。这一步固定的是所有窗共同的最坏比值，未证明任意两场同单位有序。
