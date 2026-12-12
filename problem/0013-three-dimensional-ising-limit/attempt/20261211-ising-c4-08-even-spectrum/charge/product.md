# 压力和径向联络在同楔乘积上的精确作用

Lacia，ising-c2-08。沿用[每簇一次光向导数 (1)](../cluster/rate.md)、[光面迹 (7)](flux.md)、[真长度联络型](../ward/connection.md)和[第一阶型 (2)–(3)](../ward/radial.md)的候选上游。这里 $\Omega$ 是单纤维真空，或是有限中心片上的真空截面。涉及几何伸缩时用伸缩不变直积分和紧中心支撑，不在无穷总量的空间中使用整体真空。

## 结论

用 $a,b,-k$ 表 $u,v,y$ 平移，$2du\,dv-dy^2$。取 $V_R=e^{-iRk},\ \tau_R=\operatorname{Ad}V_R$。令
$$
 \begin{gathered}
      Y=i\partial_k,\quad G=bY,\quad H=\mathsf M^2,\quad
        2ab=H+k^2,\qquad Q=b(Y^2+\kappa),\\
      Q_R=V_R^* Q V_R=Q+2RG+R^2 b,\qquad
      D=\tfrac i2[a,Q],\qquad
      \mathcal P=2a+\tfrac12[a,[a,Q]] .
 \end{gathered}
$$
写 $\mathcal H_j(a)=\operatorname{Dom}(1+a)^j$，以底空间作为配对基准定义 $\mathcal H_{-j}(a)$。下文 $\mathcal P x$ 是对第一槽的反线性泛函，和光面迹的图公式一致。取同一右楔 $W$ 或同一反楔 $W'$ 中的两个算子 $X_1,X_2$。$X_1$ 是有界、紧局域、经小的紧支光滑 Poincaré 卷积的测试，$X_2$ 还要作推进高斯卷积。允许各有限阶平移导数以及[逆长度稿](../cluster/rate.md)的高斯乘子。记
$$
      x_i=X_i\Omega,\qquad x_R=X_1\tau_R(X_2)\Omega,
               \qquad X_2'\Omega=X_2\Omega ,
$$
其中 $X_2'$ 是下面的有界对楔代表。对任意实 $R$，
$$
 \boxed{\begin{aligned}
   \mathcal P x_R
       &=X_1 V_R\mathcal P x_2+\tau_R(X_2')\mathcal P x_1
                                         &&\text{于 }\mathcal H_{-2}(a),\\
   D x_R
       &=X_1 V_R(D+R k)x_2+\tau_R(X_2')D x_1
                                         &&\text{于 }\mathcal H_{-1}(a).
 \end{aligned}}                                                     \tag{1}
$$
第二式中的 $R k$ 恰与几何伸缩抵消。具体地，令
$$
    e^{isD_{\rm geom}}=V^{\rm sc}_{e^s}e^{-isB},\qquad
    C_{\rm phys}=D+D_{\rm geom},
$$
$V^{\rm sc}$ 为[物理伸缩酉 (1)–(2)](../net.md)，$B$ 为把 $v$ 乘 $e^s$ 的推进生成元。取经紧尺度磨光的族，则
$$
 \boxed{\qquad
        C_{\rm phys}x_R=X_1 V_R C_{\rm phys} x_2+
                          \tau_R(X_2') C_{\rm phys} x_1
                                          \quad\text{于 }\mathcal H_{-1}(a).
       \qquad}                                                      \tag{2}
$$
在正长度上此联络等于[角联络](../ward/connection.md)的 $C$，相应的斜型为 $T=iC$。在没有单独质量角图正则性时，(2) 先理解为所写的物理反对偶式。特别有
$$
       \sup_R\big(\|\mathcal P x_R\|_{\mathcal H_{-2}(a)}
                 +\|C_{\rm phys}x_R\|_{\mathcal H_{-1}(a)}\big)
                                     <\infty.                       \tag{3}
$$
这两项上盖也适用于 $x_R$ 的任意固定阶平移多项式，常数可依赖于各簇。没有断言它们在底空间中有一致上盖。

## 对楔代表的平移导数

取实际使用的楔的模数据 $J,\Delta$，$\sigma_t=\operatorname{Ad}\Delta^{it}$。推进作用 $\alpha_s=\operatorname{Ad}e^{isB}$，按所取楔 $\sigma_{-i/2}$ 即 $\alpha_{i\pi}$ 或 $\alpha_{-i\pi}$。置
$$
                      X_2'=J\sigma_{-i/2}(X_2^*)J .
$$
此式给有界对楔元，$X_2'\Omega=J\Delta^{1/2}X_2^*\Omega=x_2$。令 $\partial Z=[a,Z]$。有
$$
             \boxed{\quad \partial^j X_2'=(\partial^j X_2)'
                                  \qquad(j\ge0).\quad}              \tag{4}
$$
确实对实 $s$，$\partial\alpha_s(Z)=e^s\alpha_s(\partial Z)$。对于推进高斯卷积元，等式延至任意复 $s$，左侧由移过复平移后的高斯积分求导，右侧也是同类全纯函数。这里可在算子范数中对实平移求导，因固定有限阶导数只多付推进参数的指数。又 $JaJ=a$，由楔反射或模平移关系，且 $\partial(Z^*)=-(\partial Z)^*$。因此在 $s=\pm i\pi$ 时两个负号相消，给 (4)，高阶用归纳。同样的证明用于 $b$，此时实参数的倍率为 $e^{-s}$。这些公式没有对未磨光算子作复推进。

若有界 $Z$ 有至 $j$ 阶有界的 $\partial$ 导数，$Z,Z^*$ 在 $\mathcal H_j(a)$ 上有界，因 $a^j Z$ 按二项式展开即可，先在共同域用平移差商归纳。由对偶 $Z$ 也在 $\mathcal H_{-j}(a)$ 有界。$\tau_R(Z)$ 的各上盖与 $R$ 无关。因此 (1)–(2) 的右边均有意义。这里不曾要求 $Qx_i\in\operatorname{Dom}a$。

## 两次换位

对每个所需的 $a^j x_i,a^j x_R$ 有 $Q$ 的底空间作用。单簇由[抛物线域 (3)](../ward/domain.md#紧局域向量的-q-域)及高斯衰减，乘积由[逆长度 (1)](../cluster/rate.md#抛物线荷的乘积式)。具体地 $a x_i=(\partial X_i)\Omega$，$\partial X_i$ 仍是同楔的上述测试。对乘积使用 Leibniz 公式即可。对 $j=0,1,2$ 有
$$
        (\operatorname{ad}_a)^j Q\, x_R
          = X_1 V_R(\operatorname{ad}_a)^j Q_R\, x_2
               +\tau_R(X_2')(\operatorname{ad}_a)^j Q\, x_1
                                        \quad\text{于 }\mathcal H_{-j}(a).
                                                                    \tag{5}
$$
$\operatorname{ad}_a Z=[a,Z]$。$j=0$ 正是所引乘积式，右楔用 $e^{itQ},t\ge0$ 保楔，反楔用 $t\le0$ 保楔。由第 $j$ 步到第 $j+1$ 步，对 (5) 左乘 $a$，再减去以 $a x_R$ 为输入的第 $j$ 步公式。$a x_R=(\partial X_1)\tau_R(X_2)\Omega+X_1\tau_R(\partial X_2)\Omega$，故第一簇算子微分的额外项直接相消，第二簇代表的额外项正由 (4) 相消。换位在反对偶上用前节的有界性和图稠密性即可。对最后一项，用 $Q$ 自伴性可把 (5) 的二次换位与[光面迹 (7)](flux.md#压力的图延拓)在本页测试上逐项认同。

在各平移光滑且有 $G$ 及其平移导数的向量上，
$$
             [a,G]=-ik,\qquad [a,[a,G]]=0,\qquad [a,b]=0 .
$$
可直接用 Poincaré 群关系对零旋转共轭的 $a$ 求导，也可在外变量中使用 $G=ib\partial_k$。代回 (5)，得 (1) 中的 $D$ 式和 $\mathcal P$ 的二阶部分。另有
$$
           a x_R=X_1 V_R a x_2+\tau_R(X_2')a x_1 ,
$$
因 $\partial X_1$ 仍在原楔，与 $\tau_R(X_2')$ 对易。合得 (1) 全式。

## 几何伸缩与联络

在紧中心支撑且沿伸缩光滑的测试上，$D_{\rm geom}$ 的微分取上述酉群的强导数除以 $i$。对每个未搬运算子的实群微分得到的还是楔内有界算子，是把伸缩导数及推进导数分别移到磨光窗上的结果。其真空向量是相应的 $D_{\rm geom}x_i$ 乘 $i$。这在中心总量无穷时可先在一个稍大的紧中心片选择等于一的真空截面，在原支撑附近保持恒一，或直接按 $V^{\rm sc}_r$ 搬运逐纤维的真空。推进不搬动中心。又
$$
       e^{isD_{\rm geom}} V_R e^{-isD_{\rm geom}}
                       =V_{e^s R}.
$$
因而
$$
     D_{\rm geom} x_R
           = X_1 V_R(D_{\rm geom}-Rk)x_2+
                         \tau_R(X_2')D_{\rm geom}x_1 .
$$
这里用到第一簇导数与搬运的对楔代表对易，没有用 $\partial_R X_2'$。与 (1) 相加得 (2)，再用各阶乘子图界得到 (3)。有界中心乘子如要施加在 (2) 的输入上，应取尺度光滑者，并保留其导数。

核对与径向记号的关系。令 $D_\lambda=\lambda\partial_\lambda$，正长度按 $d\lambda$ 平凡化。对紧正长度、光滑的角图测试，取外部 $b$ 正紧带、$k$ 紧支光滑。由[联络型 (1)](../ward/connection.md)按型分部得
$$
 \begin{aligned}
       [H,\kappa]&=-4(D_\lambda+\tfrac12+i C),\\
       [k^2,Y^2]&=4k\partial_k+2,\\
       D&=\tfrac i4([H,\kappa]+[k^2,Y^2])
                       =i(k\partial_k-D_\lambda)+ C .
 \end{aligned}                                                      \tag{6}
$$
$e^{isD_{\rm geom}}$ 在相同坐标上把 $k,\lambda$ 分别换为 $e^s k,e^{-s}\lambda$，$b$ 不变，两个 Jacobian 平方根相消，故 $D_{\rm geom}=-i(k\partial_k-D_\lambda)$。得到 $C_{\rm phys}=C$。在乘积输入上，可先对紧正长度和紧外变量测试按分布读 (6)。左边 $aQ$ 作用在测试上时要求 $\operatorname{Dom}a$，此时可先选质量光滑的内部波。局部配对中 $[H,\kappa]$ 可按型分部，因为对方在质量图、紧带上的对数长度伸缩导数在底空间时，[联络型的 Fourier 界](../ward/connection.md#对数长度上的闭型)给局部角图正则性。对 $x_R$，用 $b x_R$ 或 $b$ 的正紧带限制及[逆长度 (4) 的外变量微分](../cluster/rate.md#伸缩微分)作此核验即可，固定 $R$ 不需要逆长度的一致界。最后紧带内以小时间质量余弦卷积作图逼近。整式 (2) 在可能的零长度部分仍只按左边的物理定义使用。

## 任意两端的加法

第一槽取 $c_R=Z_1\tau_R(Z_2)\Omega$，两枚 $Z_j$ 在某一同楔，可与 $X_j$ 所取楔相同，亦可相反。第一槽的第二簇可选有或没有推进高斯，其他测试条件与 $X_j$ 相同。对单纤维的 $\mathcal P$ 有
$$
 \boxed{\quad
   \lim_{R\to\infty}\mathcal P(c_R,x_R)
        =\mathcal P(c_1,x_1)\langle c_2,x_2\rangle+
                   \langle c_1,x_1\rangle\mathcal P(c_2,x_2).
     \quad}                                                        \tag{7}
$$
尤其允许 $c_R=x_R$。对于 (2) 中含伸缩导数的 $C_{\rm phys}$，右侧的单簇配对应先把导数作用于所给全局截面，再逐纤维读取，两份乘积在有限紧中心上积分。对于这一读法，(7) 也成立。

证明。先取普通向量 $w$，有
$$
 \begin{aligned}
   \langle c_R,X_1 V_R w\rangle
       &\to\langle c_1,x_1\rangle\langle c_2,w\rangle,\\
   \langle c_R,\tau_R(X_2') w\rangle
       &\to\langle c_1,w\rangle\langle c_2,x_2\rangle .
 \end{aligned}                                                      \tag{8}
$$
第一式可先用紧局域有界算子真空向量逼近 $w$，并将 $Z_2$ 的高斯截到紧参数段，误差一致地小。对足够大的 $R$，两簇间类空，可交换两簇算子。随后用[横移的弱极限](cluster.md#固定环的分解)。第二式先用 $w=Y_1\Omega$，$Y_1$ 为与 $X_1$ 同楔内的紧局域有界算子，则 $\tau_R(X_2') w=Y_1 V_R x_2$，由第一式即可。此类向量复稠密，且 $\|\tau_R(X_2')\|$ 一致有界，故拓展到普通向量。第二步不要求 $X_2'$ 本身紧局域。

对 $w\in\mathcal H_{-j}(a)$，$j=1,2$，用普通向量在该反对偶图中的稠密性。因 $c_R$ 在 $\mathcal H_j(a)$ 中一致有界，且 $X_1^*,\tau_R(X_2')^*$ 也在该图上一致有界，(8) 对此 $w$ 仍成立。于是 (1)–(2) 给 (7)。对 $C_{\rm phys}$，(2) 两侧由单簇的物理导数给出可测截面，按上述图界和紧中心支撑，逐纤维用 (8) 再作支配收敛即可。该式的右侧不把几何伸缩视为单切线的生成元。

(7) 可在各簇施加任意固定阶的平移导数后使用。有限个乘积之和用逐项配对。这一证明得益于第二簇的推进高斯和其有界对楔代表。对只给相反两楔、均无推进高斯的固定紧局域测试，[有序光面迹的加法 (1)](cluster.md)另用局域性和环窗证明，避免对该代表取宽度一致的上盖。
