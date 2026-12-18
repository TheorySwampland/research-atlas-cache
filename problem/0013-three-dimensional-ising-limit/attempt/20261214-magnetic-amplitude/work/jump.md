# 单向长跳与逐站报告的互信息比较

采用[三跳平方和](tripod.md)、[起步](core.md)、[逐圈估计](relay.md)与其候选输入。沿用 04 [整壳替换][A]的互信息插值。这里长跳的两个端点是真实格点，允许 $k\to\infty$ 与试验尺度 $R\to\infty$ 同时发生，只要求 $k/R\to0$。

## 精度单位

记 $u$ 为裸自旋差的报告精度，$w^2=u\mathcal C_k$。取
$$
  \tau=w^6\frac{\mathcal C_R}{\mathcal C_k}\asymp1,\qquad
  J_k=\frac{I_k^\to}{\mathcal C_k^2},\qquad t=\tau J_k.
$$
则 $w\to0$、$t\le C$。精度插值 $0\le v\le1$ 时读
$$
 \begin{aligned}
       Y_i&=\xi_i+\sqrt v\, w k^{-3/2} S_i,\\
       Y'_i&=\xi'_i+\sqrt{(1-v^3)t/\mathcal C_R}\,\sigma_i .
 \end{aligned}                                                       \tag{1}
$$
第二行在 $Z_i=\sigma_i/g_k$ 单位的系数为 $\sqrt{(1-v^3)J_k}\,w^3 k^{-3/2}$。所有噪声独立。$v=0$ 时裸站精度恰为 $u^3 I_k^\to$。

令 $cR\le N\le C R$，$A=Q_N,\ B=Q_{4N}^c,\ D=Q_{4N}\setminus Q_N$。读所有触及 $D$ 的跳，所有 $D$ 中的站。另给 $P$ 中的真自旋，$P$ 为固定数目上界的矩形板与 $D$ 交集之并，各板是格长方体，至少一维宽至多 $C k$。用 $M$ 表当前预测，给出附加端 $E$ 时记为 $M_E$。令
$$
       \mathcal I(v)=I(\sigma_A;\sigma_B\mid Y,Y',\sigma_P).
$$
则在上述参数上一致有
$$
               \sup_{0\le v\le1}|\mathcal I'(v)|\longrightarrow0 .   \tag{2}
$$
端点用单侧导数。两道端记录都可以只取靠壳一侧的 $k+1$ 层，因先验最近邻且报告跨度至多 $k$。所以精度微分只涉及有限端表。

## 任一远端的差

按起点是否在 $Q_{\lfloor5N/2\rfloor}$ 内分两区。每区选较远的端 $F$，另端或空集记为 $E$。写 $L(U)=M_{E\cup F}(U)-M_E(U)$。按[整壳稿 (2)–(4)][A]，证明 (2) 只须对两个区和每种 $E$ 证明
$$
    \frac{w^2}{k^3}\sum_i E_{\rm law} L(S_i)^2
     -\frac{3v^2 t g_k^2}{\mathcal C_R}
                             \sum_i E_{\rm law} L(Z_i)^2\to0 .        \tag{3}
$$
两和分别遍历本区的跳和站，$E_{\rm law}$ 是无条件真实平均，含真冻结片及报告。事实上两端互信息的偏导是两种 $E$ 的远端增益平方差的一半，可交换两端，逐坐标选远者。

先限在距壳边、分区边及各板的两张大面所在平面 $>\delta R$ 的内部。取 $d=\lfloor\epsilon R\rfloor$，$\epsilon\ll\delta$。因所有真记录远离 $Q_d(i)$，给定它的全部真外部后，局部条件核只使用触及该盒的报告。于是 $L$ 可直接作用在[逐圈稿](relay.md)的全格 $H_{i,d}$ 上，后者减去的基线只读共同报告。

取局部指标集为所有触及 $Q_{\lfloor Ak\rfloor}(i)$ 的跳，$A$ 固定充分大。此节用 $A$ 表局部倍率。定义
$$
     T_i(y)=\frac1{2k^3}\sum_{j,l\text{ 局部}}L_{ijl}
                            (y_jy_l-\mathbf1_{j=l}).
$$
插值因子 $v$ 已提出。写 $z_s=g_s/g_k$，$P_i=L(S_i)$、$Q_i=L(Z_i)$。则一致有
$$
 \begin{aligned}
     &\|P_i\|_4\le C_\delta w^2 z_R,\qquad
                    \|Q_i\|_8\le C_\delta z_R,\\
     &\limsup_{R/k\to\infty}
        \frac{\|P_i-vw^2 T_i(\xi)Q_i\|_2}{w^2 z_R}
        \le C\big(\epsilon^{-b}A^{-\eta}+\epsilon^{3/2-2b}\big),\\
     &\sup_{|i-i'|\le mk}\|Q_i-Q_{i'}\|_4/z_R\to0
                                          \qquad(m\text{ 固定}).
 \end{aligned}                                                        \tag{4}
$$
此处和下文内部取上确界，必要时把预留边距减半。第一行直接用[逐圈稿 (2)](relay.md)于一个固定小比例盒。注意固定 $\epsilon$ 时
$$
   \frac{k/d}{w^2}\to0,\qquad \frac{z_d}{w}\to0,\qquad
   \sum_{k\le s\le d}j_s\to0 .
$$
前两项由 $w^2\asymp(k/R)z_R^{-2/3}$ 及 $a>1/2$，末项为逐圈稿 (4) 后的幂节省，按二幂求和。

第二行先对首盒用[起步 (4)](core.md)，再用[逐圈稿 (9)–(10)](relay.md)到 $d$。半径 $Ak$ 可比初始半径大，(9) 用于全部后续档即可。具体把 $H_{i,d}(S)$ 换为 $vw^2 T_i(Y)m_i^\omega/g_k$，其中 $\omega$ 是 $Q_d$ 外图样，再把 $m_i^\omega/g_k$ 换为 $H_{i,d}(Z)$。固定 $A$ 时 $T_i(Y)$ 的固定阶范数上极限有与 $A$ 无关的上盖。上述费用除以 $w^2 z_R$ 的上极限至多为
$$
             C\frac{z_d}{z_R}\big(A^{-\eta}+d_d\big)
          \le C'\big(\epsilon^{-b}A^{-\eta}+\epsilon^{3/2-2b}\big),
$$
这里 $d_d=w^3(d/k)^{3/2} z_d$。先对两个投影提出 $T_i(Y)$，再按起步 (4) 与第一行换为 $T_i(\xi)$。第三行对 $i,i'$ 用同一只盒，按逐圈稿 (10) 先还原无报告的两枚条件均值，差由[格梯度][G]上盖 $C(mk/d)z_d$。余项除以 $z_R$ 的上极限至多 $C\epsilon^{3/2-2b}$，送 $\epsilon\to0$ 即得。

## 平均及壁层

[三跳稿 (1)](tripod.md)给
$$
      E_{\rm law} T_i(\xi)^2
         =\frac{1}{2k^6}\sum_{j,l\text{ 局部}}L_{ijl}^2
         =3J_k+O(A^{-\eta}) .
$$
将内部按宽 $mk$ 的整立方分块，边缘余量 $O_{\delta,m}(kR^2)$。各块上用 (4) 第三行将 $Q_i^2$ 换为共同值。由高斯二次混沌的四次矩界及 $O(Ak)$ 依赖范围，每块的 $T_i(\xi)^2$ 减其均值后取块平均，二次范数至多 $C_A m^{-3/2}$。与共同值仅用 Cauchy，不假定独立。因
$$
      w^6(R/k)^3 z_R^2=\tau,\qquad
           t g_k^2/\mathcal C_R=J_k w^6/k^3,
$$
依次送 $R/k,m,A\to\infty$ 再送 $\epsilon\to0$，得到 (3) 的内部部分。更强地，内部两随机平方和之差在 $L^1$ 趋零。

余下部分取 $d_0=\lfloor\epsilon_0 R\rfloor$，固定小 $\epsilon_0$，只避开新增端 $F$。在 $\sigma_P,\sigma_E$ 的条件先验下，同样以 $H_{i,d_0}$ 代入 $L$。壳边的截断及跨壁跳已在[逐圈稿 (2)–(3)](relay.md)内，$P$ 裁到壳后是固定数目上界的长方孔，外框可为全格。两端全冻时差为零，单端冻结时以活动端为中心。站项按计数至多 $C(\delta+k/R)$。跳项的加权平方和开根时，逐圈稿 (3) 的 $s_{d_0}^\partial,j_{d_0}$ 都趋零。最后的 $w^2 z_v$ 项在壁权中处处至多 $C w^2 z_{d_0}$，因 $(v/j)^\gamma g_v/g_j\le C$，这里 $v,j$ 只在此式指该稿的壁距与棱距。全删带含 $O(\delta R^3+kR^2)$ 枚，故这一项的平方和同有 $C(\delta+k/R)$ 上盖。再令 $\delta\to0$ 即得 (3) 及 (2)。

[A]: ../../20261211-scale-information/annulus.md
[G]: ../../20261211-tangent-uniqueness/rigidity/subgaussian.md
