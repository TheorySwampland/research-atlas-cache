# 将零旋转的纵向降频估计转成不带纵动量的移频

Lacia，t16v，2026-12-12。接[短长度记录 (1)–(3)](record.md)。固定同题实际切线，采用 t16x [楔内局域网](../../../../20261211-ising-kac-fold/modular/wedge.md)、08 [光面坐标](../../../../20261211-ising-c4-08-even-spectrum/parabola.md#几何生成元) 及各自候选上游。第一步是主端提出的保 $b$ 零旋转，采用 07 [带限归纳 (1)–(2)](../../../../20261211-ising-c4-07-radial-comparison/metric/detector.md) 的有界版。第二步用固定横位置的点值，去掉移频中的 $b$，因此无须在 $b$ 上按移频精度切格。

## 两种移频

令 $A$ 是有界局域元，支撑在一枚固定紧集 $\mathcal C$ 中，$\mathcal C$ 完全在 $u>0$ 或完全在 $u<0$。也可先作小支撑时空平移卷积。取
$$
            C=\int l(v)\,\tau_{v e_v}(A)\,dv,\qquad
            \operatorname{supp}\widehat l_+\subset(-\infty,-c],
                 \qquad c>0 ,
$$
其中 $l$ 为 Schwartz 函数，$\widehat l_+(\gamma)=\int e^{iv\gamma}l(v)\,dv$，$\tau$ 为平移共轭。假设 $C$ 对横平移范数可微。下列常数只需 $\mathcal C,c$、$\|A\|$ 及 $l$ 的有限个半范数。一致有界的紧支算子族或有限加权和可按三角不等式使用。

以 $G=bY,\ Y=i\partial_k$，$L_p=e^{ipG}$ 表保 $b$ 的零旋转。对 $B>0$、$z$ 支于 $0<b\le B$，
$$
  \boxed{\begin{aligned}
     \int_{\mathbb R}\|C L_p z\|^2\,dp
        &\le K (1+B)\|z\|^2,\\
     \int_{\mathbb R}\|C e^{iqY} z\|^2\,dq
        &\le K (1+B)
                       \|\sqrt{b(1+|Y|)}\,z\|^2 .
  \end{aligned}}                                                     \tag{1}
$$
第二行中 $Y$ 是外横质心，内部位置不进入权。若 $b<c$，第一行或第二行的对应输入部分本来就由 $C$ 消灭。两行都不要求 $a$ 或内部质量有上界。

## 同号半空间内的类空分离

先将整枚 $A$ 沿横向平移 $y_0$，记 $C$ 的相应平移为 $C_0$。记
$$
               C_p=L_{-p}C_0 L_p .
$$
有
$$
     \int_{\mathbb R}\|[C_p,C_0^*]\|\,dp\le K(1+|y_0|).
                                                                    \tag{2}
$$
确实零旋转在坐标上为
$(u,v,y)\mapsto (u,v+p y+p^2u/2,y+p u)$，约定反号只改 $p$。取两点在平移后的支撑中，只旋转一点，另允许两点分别有纵移 $v_1',v_2'$。两点差的 Lorentz 平方为
$$
             -u_1u_2p^2
                +O_\mathcal C\big(|p|(1+|y_0|)+1+|v_1'|+|v_2'|\big).
$$
假设保证 $u_1 u_2$ 有严格正下界。故 $|p|>K_0(1+|y_0|)$ 时，除去 $|v_j'|>\epsilon p^2$ 的纵向尾，其余两算子类空对易。取 $\epsilon$ 足够小，其余尾项按任意次幂衰减。在中段用范数上盖，得 (2)。

每个 $C_p$ 至少降低 $c$ 的 $b$，且 $C_p$ 与 $C_{p'}^*$ 的交换子范数仅依赖于 $p-p'$。对有界区间 $I$，置 $R_I=\int_I C_p^* C_p\,dp$。以单位输入 $z$ 支于 $b\le B$，若前一能带 $b\le B-c$ 的积分上盖常数为 $K_{B-c}$，则
$$
   \langle z,R_I z\rangle^2\le \|R_I z\|^2
             \le \big[K(1+|y_0|)+K_{B-c}\big]\,\langle z,R_I z\rangle.
$$
展开平方，将中间两因子对调，交换子项由 (2) 和卷积不等式控制。余项按 Cauchy 至多为 $\int_{I^2}\|C_p C_{p'} z\|^2\,dp\,dp'$，可用前一带估计。$B<c$ 时为零，归纳再穷尽 $I$，得 (1) 第一行，并且对 $C_0$ 只多付 $1+|y_0|$。

## 同一条 $Y=0$ 上的谱纤维

改用 $s=bY$。把 $b$ 先限制在 $J=[e,B]$，$e>0$，内部空间为 $\mathcal K$。记 $\mathcal N_J=L^2(J,db/b;\mathcal K)$。从 $db\,dY/b$ 到 $ds\,db/b$ 的酉换元是
$$
                z_s(b)=b^{-1/2}z(b,s/b).
$$
由 (1) 第一行应用于 $C_0$，对 $\psi$ 在横动量一阶域内有
$$
         \|b^{-1/2}(C_0^*\psi)(b,s/b)\|_{\mathcal N_J}^2
                \le K'(1+B)(1+|y_0|)\|\psi\|^2
                       \qquad(s\in\mathbb R).                      \tag{3}
$$
先说明几乎处处的版本。将移频积分里的 $C_0 L_p z$ 与 $\psi$ 配对，取 $z_s=g(s)v$，其中 $v\in\mathcal N_J$，$g$ 紧支光滑。标量 Plancherel 给
$$
   2\pi\int |g(s)|^2|\langle b^{-1/2}
                   (C_0^*\psi)(b,s/b),v\rangle_{\mathcal N_J}|^2\,ds
       \le K(1+B)(1+|y_0|)\|\psi\|^2\|v\|^2\|g\|_2^2 .
$$
由于 $C_0$ 对横平移可微，$C_0^*\psi$ 在 $Y$ 上有一阶平方可积导数。在 $J$ 带换到 $s$ 后仍如此，故内积对 $s$ 有连续版本。这就能对每个 $s$ 先取标量界，再对单位 $v$ 取上确界，得 (3)。连续性只用来选择点值，常数不必一致于 $e$。

取 $s=0$。将 $\psi$ 也作同一横平移，令 $y_0$ 变动，便有
$$
        \|b^{-1/2}(C^*\psi)(b,Y_0)\|_{\mathcal N_J}^2
                  \le K'(1+B)(1+|Y_0|)\|\psi\|^2
                              \qquad (Y_0\in\mathbb R).             \tag{4}
$$
这里用的是 $\{s=0\}=\{Y=0\}$，没有把固定的非零 $s$ 换成固定的 $Y$。对每个 $Y$ 用 (4) 对偶定义 $R(Y):\mathcal N_J\to\mathcal H$，
$$
  \langle\psi,R(Y)v\rangle=\langle(C^*\psi)(\,\cdot,Y),v\rangle_{\mathcal N_J},
  \qquad
  \|R(Y)v\|^2\le K'(1+B)(1+|Y|)\|\sqrt b\,v\|_{\mathcal N_J}^2 .
$$
横动量一阶图在底空间稠密。可测性先对这样的 $\psi$ 由连续性得到，随后按稠密性和可分性传递。对 $Y$ 紧支的 $z$ 有
$$
              C e^{iqY} z=\int e^{iqY} R(Y)z(\,\cdot,Y)\,dY
$$
按弱配对直接核对，右端还是向量值一次积分。再用一次向量 Plancherel，即得第二行。由截断极限放开横支撑及 $e$。这一步必须用 (4) 对所有测试向量给出的算子界，只把最后一个标量估计对固定输出逐个求和会丢掉该界。

## 法向频带限制的版本

下文还用在 $C$ 上作 $u$ 平移卷积的版本。若卷积核 $m_T$ 支在零点的固定小邻域内，且 $\|m_T\|_1$ 一致有界，(1) 的常数不变，只需扩大 $\mathcal C$ 并保持与 $u=0$ 的严格间隔。若 $C$ 对 $u$ 平移有任意阶一致范数导数，$m_T(u)=T m(Tu)$，$m$ 为 Schwartz 且 $\widehat m$ 紧支、在零附近恒一，则可先作上述空间截断，所去尾为任意 $T$ 逆幂小。未作空间截断的卷积对原算子的范数误差也为任意 $T$ 逆幂小，由 Taylor 和消矩直接成立。需精确限制转移时先用未截的卷积，使用 (1) 时再把空间尾作为误差。
