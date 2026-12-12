# 删去零自旋的角速度与径向滤波

ising-12，Lacia。固定题定三维单位键最近邻精确临界零场无限自由态的一枚实际磁切线。取正质量、磁翻号奇的内部空间。使用[磁系数 (1)](ladder.md)、t16w [整数速度 (1)–(3)](../../20261211-conformal-locality/horizon/integer.md)、[各个自旋带 (1)](../../20261211-conformal-locality/horizon/match.md)、12 [非零速度的绝对连续性 (1)](../fiber.md)及各自候选输入。[径向能量 (1)](../resistance.md) 用消去最高两行的算子，这里改用恰好消去零行的一阶算子。相应源向量可直接写出，且有原长度和删行后长度的同一壳支撑。

## 同一径向壳

固定整数 $j\ge1$。下文在 $\mathcal K_j=E_{|S|\le j}\mathcal K$ 中，写
$$
    J=MS,\quad R=R_j,\quad X=X_j=i[J,R],\quad
    P_r=E_{R\le r},\quad Q_0=E_{S=0},\quad
    z_r=z_{r,j},\quad F(r)=\|z_r\|^2.
$$
$X$ 只在本页作为速度，$\|X\|\le j$，$[X,R]=0$。$P_r$ 投到 $U_{r,j}$，即在所取自旋带内的真实长度 $\Lambda\le r$。令 $P^*_r$ 为 $U_{r,j}\cap\ker Q_0$ 的正交投影，星号只用来标记删去零行。此谱族右连续，其无穷端为 $I-Q_0$。确实对 $w\in\operatorname{Dom}M$ 可取有限长度、$|S|\le j$ 的图逼近，先普通逼近再用余弦小窗磨光。故 $Jw$ 是有限长度且无零行的波的极限。这样的 $Jw$ 在非零行内稠密，因为 $M>0$。在该空间上由 $P^*_r$ 定义 $R_*$。

置
$$
        \mathcal Y=\overline{\operatorname{span}}
            \{ P_r v:\ Q_0v=v,\ r>0\}.
$$
则
$$
 \boxed{\quad
    z_r\in\mathcal Y,\qquad X\mathcal Y\subset\mathcal Y^\perp,
       \qquad P_s y=P_s^* y\quad(y\in\mathcal Y^\perp,\ s>0).
      \quad}                                                       \tag{1}
$$
确实 $z_r$ 消去 $P_r^*$ 的像，因系数由零行低质量读出。$P_r-P_r^*$ 的像恰为 $\overline{\operatorname{ran}P_r Q_0}$，在 $U_{r,j}$ 内取正交补即得。对 $y\in\mathcal Y^\perp$，每个 $P_s y$ 都无零行，故给最后一式。对 $Q_0 v=v$ 及实光滑紧支 $f$，整数速度稿有
$$
             J f(R)v=-i f'(R)Xv.
$$
左边无零行。可令 $f'$ 在非负轴等于任一给定光滑紧支窗，取到无穷端的负积分再在负半轴延伸。于是任意有界 Borel 窗 $g$ 都有 $Q_0 g(R)Xv=0$。因此 $Xv\in\mathcal Y^\perp$，配合 $X$ 与 $R$ 交换即得 (1)。

特别 $Xg(R)z_b$ 对任意有界窗 $g$ 均在 $\mathcal Y^\perp$ 中，每个径向子段也都无零行。在此子空间上按 $R_*$ 或 $R$ 截断完全相同。这不要求 $J$ 保持 $\mathcal Y^\perp$。

## 对任意半径窗的精确滤波

用 $z(dr)$ 记嵌套的 Riesz 增量，$z((a,b])=z_b-z_a$，不要求其有有界全变差。对任意 $b$ 以内的紧段，$z(dr)=E_R(dr)z_b$。由 $X^2\le j^2T_j$ 与非零速度绝对连续性，存在非负局部可积密度
$$
       \tau(r)\,dr=\|X z(dr)\|^2\le j^2\,dF(r).
$$
全轴均有相容定义。对任意有界紧支 Borel 窗 $\varphi$ 取普通向量积分
$u_\varphi=\int_0^\infty\varphi(r)z_r\,dr$。由整数速度稿 (3) 用原函数 $f(t)=\int_t^\infty\varphi(r)dr$，有
$$
 \boxed{\begin{aligned}
        Ju_\varphi &= i\int_0^\infty \varphi(r)Xz(dr)
                         \ \in\mathcal Y^\perp,\\
        \|Ju_\varphi\|^2 &=\int_0^\infty|\varphi|^2\tau\,dr,\\
        \int_0^\infty
           \frac{|\langle z_r,v\rangle|^2}{\tau(r)}\,dr
                          &\le\|J^{-1}v\|^2
           \qquad (Q_0 v=0,\ v\in\operatorname{Dom}J^{-1}).
 \end{aligned}}                                                    \tag{2}
$$
光滑窗时直接用一阶式，复窗用线性，普通 Borel 窗可按 $dr+\tau dr$ 同时逼近后利用闭性。末式由前两式与 $J^{-1}v$ 配对取对偶。正数除零为无穷，零除零为零。按 (1)，若 $\varphi$ 支在一枚壳上，第一行的向量在 $R$ 和 $R_*$ 的同一壳上。

给定 $0<a<b$，$I=(a,b)$，设
$$
           D(I)=\int_I \frac{dr}{\tau(r)}\in(0,\infty].
$$
则
$$
 \boxed{\quad
     \inf_{\varphi\ge0,\ \operatorname{supp}\varphi\subset I,\
                \int\varphi=1}\|Ju_\varphi\|^2=\frac1{D(I)} .
      \quad}                                                       \tag{3}
$$
可取有界紧支窗。下盖是 Cauchy。上盖用紧子段穷尽 $I$，在各段将 $\min(n,1/\tau)$ 除以其积分，因 $\tau\min(n,1/\tau)^2\le\min(n,1/\tau)$ 即得。全部这些输入位于 $U_{b,j}$，且
$$
 \begin{aligned}
  c_X(u_\varphi)&=\int_I\varphi(r)F(r)\,dr\ge F(a),\\
  \|u_\varphi-z_a\|^2&\le F(b)-F(a),\qquad
               \|u_\varphi\|\le\sqrt{F(b)} .
 \end{aligned}
$$
系数符号中 $X$ 仍指实际切线。

## 真正降到零行的判据

设 $F_0$ 为[降阶稿 (1)](ladder.md)在真零行的系数范数平方。则
$$
 \boxed{\begin{aligned}
   D((a,b))=\infty &\ \Longrightarrow\ F(a)\le F_0(b),\\
   \left(\forall b>a,\ D((a,b))=\infty\right)
       &\ \Longrightarrow\ z_a=z_{a,0},\quad F(a)=F_0(a).
 \end{aligned}}                                                    \tag{4}
$$
第一式不需预设质量谱在零点附近有统一下界。取 (3) 的逼近列，$u_\varphi$ 均在 $\{z_s:a\le s\le b\}$ 的闭凸包。这个集合紧，因
$\|z_s-z_t\|^2=|F(s)-F(t)|$，先对 $F([a,b])$ 取有限网即可，再对有限网的凸包取有限网。于是沿子列强收敛到 $u$，$Ju=0$，由 $M>0$ 得 $Q_0u=u$，且 $u\in U_{b,0}$。由凸性 $\|u_\varphi\|^2\le c_X(u_\varphi)$，极限保持，故
$$
          F(a)\le c_X(u)
               \le \sqrt{F_0(b)}\,\|u\|
               \le \sqrt{F_0(b)c_X(u)} .
$$
这给第一行。第二行由右连续和投影关系即得。也可在 (2) 逐个取非零行逆图测试，用右连续性直接得到 $z_a$ 的每个非零行均为零。

因而若有共同 $B>1$ 使所有 $X,j,a$ 的 $(a,Ba)$ 上 $D$ 发散，则所求一致磁系数上盖成立。反过来，在题设变化的列 $F_{j_i}(1)\ge H_{j_i}/2\to\infty$ 上，对任意固定 $B>1$，充分大 $i$ 必有
$$
           \int_1^B\frac{dr}{\tau_i(r)}<\infty,\qquad
                 \tau_i>0\quad\text{几乎处处于 }(1,B).
                                                                    \tag{5}
$$
因 $F_0(B)\lesssim 1/h(1/B)^2$ 对固定 $B$ 一致。更可令 $B$ 随 $i$ 增长，只须 $B^{2\delta_+}=o(H_{j_i})$。故高代价列不能存在一段角速度能量严格为零的过渡壳。

## 逐尺度的上端与反向必要条件

记 $K>0$。由 (3) 和窗口误差界，
$$
 \boxed{\quad
    \|E_{|J|\ge K}z_a\|
       \le\sqrt{F(b)-F(a)}
                    +\frac1{K\sqrt{D((a,b))}} .
       \quad}                                                       \tag{6}
$$
对 $E_{|S|\ge k}E_{M\ge m}$ 可取 $K=km$。与直接用 $\sup |X|\le j$ 不同，这里用整段倒数密度，允许其中许多位置速度大而只在少数位置小。用 (2) 的同一对偶估计还给对任意 $v\in E_{|J|\ge K}\mathcal K_j$ 的
$$
       \int_0^\infty\frac{|\langle z_r,v\rangle|^2}{\tau(r)}\,dr
                            \le K^{-2}\|v\|^2 .
$$

回到 $a=1,\ b=B$ 与 $H=H_j$，令 $A=H D((1,B))$。在 (5) 成立时可取一份窗使 $u=u_\varphi/\sqrt H$ 满足
$$
  \boxed{\begin{aligned}
       \|u\|&\le \sqrt{F(B)/H},\quad
                 c_X(u)\ge \sqrt H/2,\\
       \|E_{|S|\ge k}E_{M\ge m}u\|
                    &\le \frac{\sqrt{2}}{km\sqrt A}.
  \end{aligned}}                                                    \tag{7}
$$
若需同时保持各质量图，取任意固定支在 $(-1,1)$ 的偶光滑概率窗的余弦变换 $\chi$，换为 $\chi(M)u$。长度上端改成 $B+1$，系数不变，(7) 同时保持，且 $\|M^n\chi(M)u\|\le C_n\sqrt{F(B)/H}$。当 $B$ 固定且 $j_i^2 A_i\to\infty$，可选择 $k_i=o(j_i)$ 使 $k_i\sqrt{A_i}\to\infty$，例如
$k_i=\max(1,\lceil\sqrt{j_i/\sqrt{A_i}}\rceil)$。这在每个 $M\ge m>0$ 上把自旋规模降到 $o(j_i)$，精度为普通范数误差，不把换后的波称为 $U_{B+1,k_i}$ 的向量。

若上述降幅条件不能沿任何子列成立，则 $j_i^2 A_i$ 有界。由
$\int_I\tau\,dr\int_I \tau^{-1}dr\ge |I|^2$，在 $(1,B)$ 内的每个区间 $I$ 同时有
$$
       \frac1{H_{j_i}j_i^2}\int_I\tau_i\,dr\ge c |I|^2 .
                                                                    \tag{8}
$$
特别 $\int_I dF_{j_i}/H_{j_i}\ge c |I|^2$。令 $Z_i=z_{B,j_i}/\sqrt{H_{j_i}}$，由 $\|Z_i\|\le C_B$，对每个固定 $I$ 取 $\epsilon_I=\sqrt{c/2}\,|I|/C_B$，则
$$
    \|E_{|X_{j_i}|\ge\epsilon_I j_i} E_{R_{j_i}\in I} Z_i\|^2
                             \ge (c/2)|I|^2 .
$$
确实该带外在归一角速度平方中至多贡献 $\epsilon_I^2 C_B^2$，带内速度平方至多一。由于 $T_j\le1$，同样下盖适用于 $|X_j|/\sqrt{T_j}\ge\epsilon_I j$，在 $T_j=0$ 处取比值零。

## 每个固定半径段上的同一高自旋见证

可以把 (8) 加强到真实静止自旋的**同一份**测试，而且不需先有质量高端的能量紧性。固定任一 $B>1$ 及 (7) 所用的 $\chi$。以下两种情况中至少一种成立。

* 有子列和半径不超过 $B+1$ 的波，系数至少 $\sqrt{H_{j_i}}/2$，任意固定质量图一致有界，且在每个 $M\ge m>0$ 上自旋规模降到 $o(j_i)$，读法同 (7)。
* 有常数 $\epsilon,c>0$，对所有充分大的 $i$ 有同一枚单位波 $v_i$，其质量支在 $[\epsilon,1/\epsilon]$、真实静止自旋支在 $|S|\ge\epsilon j_i$，对所有 $1\le s\le B$ 同时成立
$$
     \boxed{\qquad
       \Re\left\langle \frac{z_{s,j_i}}{\sqrt{H_{j_i}}},
                       \frac{J}{j_i}v_i\right\rangle\ge c .
            \qquad}                                                \tag{9}
$$
这枚波还可取为相应谱带上一枚滤波后 Riesz 平均的归一化，并在 $R_{j_i}$ 的每个小区间中都有下盖。具体对 $I\subset(1,B)$，
$$
          \|E_{R_{j_i}\in I}v_i\|^2
              \ge c^2 H_{j_i} j_i^2\int_I\frac{dr}{\tau_i(r)}
              \ge c_B' |I|^2 .                                    \tag{10}
$$

证明记 $A=J/j_i$，$Z_s=z_{s,j_i}/\sqrt{H_{j_i}}$。对 $1\le s\le B$ 的 $\{A\chi(M)Z_s\}$ 取闭凸包。若到零的距离沿子列趋零，选有限凸平均 $w_i$ 的输入为 $Z_s$，使 $\|A\chi(M)w_i\|\to0$。于是 $u_i=\chi(M)w_i$ 即为第一种波，取 $k_i=\max(1,\lceil j_i\sqrt{\|Au_i\|}\rceil)$。否则闭凸包内的最小范数元 $y_i$ 有一致正下盖 $d$。取 $v_i^0=\chi(M)y_i/\|y_i\|$，则
$\Re\langle Z_s,A v_i^0\rangle\ge d$ 对全段成立。因为 $\|Z_s\|\le C_B$，对 $v_i^0$ 去掉门槛外的部分，左边损失至多
$$
 C_B\left(\epsilon+\sup_{m>1/\epsilon}m|\chi(m)|
                     +\epsilon\sup_{m\ge0}m|\chi(m)|\right).
$$
取足够小固定 $\epsilon$ 后损失小于 $d/2$。剩余波的范数至多一，归一化即得 (9)。若希望直接用有限凸平均，可以对 $y_i$ 先作普通范数小误差逼近，因为 $A\chi(M)$ 的算子范数有一致上盖。最后将 $v_i$ 与 (2) 第一行配对，取所有支在 $I$ 上的非负窗，按 (1) 只用 $v_i$ 在该壳的投影，Cauchy 和 (3) 给 (10) 首式。次式用 $\int_I\tau_i\le j_i^2 F_{j_i}(B)\le C_B^2 j_i^2 H_{j_i}$。因而单纯的质量高频能量逃逸不足以阻碍这里的降幅。

保留真实长度的另一种用法是在谱截断前停在 $v_i^0$。用有限凸平均取代 $y_i$ 后，这份波为
$$
      v_i^0=\chi(M)^2 A w_i/\|A\chi(M)w_i\| ,
$$
其中 $w_i$ 为 $Z_s$ 的凸平均。故 $v_i^0$ 严格支在 $U_{B+2,j_i}$ 内且无零自旋，所有固定质量图有一致上盖，它与 (9)–(10) 的同型下盖也成立。$v_i^0$ 在 $M<\epsilon$ 或 $|S|<\epsilon j_i$ 上的普通范数均至多 $C_B'\epsilon$，质量高端快降。对 $J$ 使用局部性的前提由先乘 $\chi(M)^2$ 后具有所有质量图和有限自旋得到。此版本的高自旋支撑为尾估计，先前 $v_i$ 的高自旋支撑精确但不要求长度紧支撑。

**范围。** (5) 是真零行投影的必要条件，(7) 是保持系数的显式滤波。没有排除 (8)，质量同时趋零的高自旋也未由 (7) 控制。未从归一化角速度的固定向量极限推出变化向量列的极限，未推出 Comparator C。
