# 远距多组的分开和重合并有强极限

采用[局部运动律 (1)–(5)](moving-law.md)和[传播积分 (1)–(5)](group-speed.md)。为区分空间，记 $H_1$ 为单一非真空种子空间上的实际能量，$H_r$ 为 $r$ 份有序非真空种子空间的实际总能量，$\widehat H_1,\widehat H_r$ 为用同一平滑函数作出的有界延拓，读数区内恒等。$s>0,\ \sigma=\pm1$，前后实时间均为 $\sigma s$。

令 $A$ 是一色空间上的相容光滑函数，能量和位置支撑紧，满足[分团测试 (5)](group-shape.md)的位置限制。即给定具有正间隙的有界开集 $O_1,\ldots,O_r$，当 $A$ 的闭支撑中所有位置按这些开集指派时，各落在相应的某个固定紧内区 $B_j\subset O_j$，且每个开集非空。$A$ 可依赖动量。取 $r\ge2$，$r=1$ 时也可直接用恒等作为下面的映射。

写 $T_s$ 为把配置按 $z/(\sigma s)\in O_j$ 分到对应颜色的等距重排。在有位置落在全部开集外或某开集未被占用时取零。其伴随为从这些互离的有色区域向一色空间合并，**不乘排列因子**。令 $\operatorname{Op}^{(1)}_s,\operatorname{Pos}^{(1)}_s$ 为单空间的[局部拼合](moving-law.md)，上标 $(r)$ 指有色的同样操作。

有以下两个强极限，且互为伴随，
$$
 \boxed{\begin{aligned}
    \Omega_A^\sigma
       &=\operatorname*{s-lim}_{s\to\infty}
            e^{i\sigma s\widehat H_r} T_s\operatorname{Op}^{(1)}_s(A)
                               e^{-i\sigma s\widehat H_1},\\
    (\Omega_A^\sigma)^*
       &=\operatorname*{s-lim}_{s\to\infty}
            e^{i\sigma s\widehat H_1}\operatorname{Op}^{(1)}_s(A)^* T_s^*
                               e^{-i\sigma s\widehat H_r}.
 \end{aligned}}
 \tag{1}
$$
两端只读能量支撑附近的实际空间，实际总能量、真实总动量交织。若用[定位后的 $r$ 色函数](group-speed.md#任意相容读数的修正) $A^{(r)}$ 表示将 $A$ 忽略颜色读取、再只留指定颜色处，则在 (1) 中亦可用 $\operatorname{Op}^{(r)}_s(A^{(r)}) T_s$ 代替 $T_s\operatorname{Op}^{(1)}_s(A)$。对固定能量范围用相容的位置函数时，可以用任意有余量的能量窗实现。

## 支撑内的两种读法

时间段可分成固定有限个小比例段。在每个小段上，可把 $T_s$ 改为不动的区域重排 $T$，取区域在本段中覆盖全部 $s B_j$ 的小扩大并仍互离。时间反号时相应反射这些区域。因 $B_j$ 有固定余量，区域和其边界间的缓冲为 $c S$，也可同时为稍大的支撑留余量。由[局部化规则](moving-law.md#只保留零阶时的乘积)，乘上所读算子后，两种重排的差为 $O(S^{-\infty})$。同一结论用于伴随。

若 $F$ 有上述位置支撑，以 $F^{(r)}$ 记有色版本，则在固定小段有
$$
 \begin{aligned}
    T\operatorname{Op}^{(1)}_s(F)
          &=\operatorname{Op}^{(r)}_s(F^{(r)}) T +O(s^{-1/2}),\\
    T\operatorname{Pos}^{(1)}_s(F)T^*
          &=\operatorname{Pos}^{(r)}_s(F^{(r)}) +O(s^{-1/2}),\\
    (\widehat H_r T-T\widehat H_1)\operatorname{Op}^{(1)}_s(F)
          &=O(S^{-\infty}).
 \end{aligned}
 \tag{2}
$$
末式也对任意平滑紧支的总能动量乘子成立。实际上在相距 $cS$ 的区域中，把不同色先视为单份的远组，[局部乘子 (3)](word.md)使该乘子精确到任意次反幂。离开区域的部分可按相隔估计舍去。对前两式只需主项，在两边插各自的平方窗。支撑内无色与有色的 $h$ 距离在 $O(d)$ 窗内相同，因每个位置只能由同一个开集内的位置匹配。每份无色小组的直径 $O(d)$，一定只属一种颜色。在两侧取[共同细分的主项](moving-center.md#改变分组或代表位置)，两种读法至多差 $C d/s$，移动分割再付 $C/d$。两套分割各自的占用例外部分由[有限组数 (1)](meso-box.md)及能量窗消去。使用每端有界重叠给 (2)。若仅在指派边界处输入，只有离开支撑固定余量的部分被舍去，故按相隔估计适用同样的等式。

## 先求修正后的极限

取 $F_A=A+\mathcal D A$，记第一行极限前的算子以 $T$ 和 $F_A$ 代入后为 $V_s$，两边向量记 $\psi_s=e^{-i\sigma s\widehat H_1}\psi,\ \phi_s=e^{-i\sigma s\widehat H_r}\phi$。由 (2) 末式与[运动公式 (2)](moving-law.md)，
$$
       \partial_s\langle\phi,V_s\psi\rangle
        =s^{-1}
          \langle\phi_s,T\operatorname{Pos}^{(1)}_s(\mathcal D F_A)
                         \psi_s\rangle
             +O(s^{-3/2})\|\phi\|\|\psi\| .
 \tag{3}
$$
重排固定处可微，换段时跳跃范数总和有限。确实各自误差为 $O(S^{-1/2})$，相邻重排都覆盖所需内区。取[控制函数 (3)](group-speed.md)的 $G$，支在仍满足指派条件的较大紧内区，记 $G^{(r)}$ 为有色版本。令
$$
    a_s(\psi)=\langle\psi_s,\operatorname{Pos}^{(1)}_s(G)\psi_s\rangle,
        \qquad
    b_s(\phi)=\langle\phi_s,\operatorname{Pos}^{(r)}_s(G^{(r)})\phi_s\rangle .
$$
则 (3) 主项的绝对值至多
$$
             s^{-1}a_s(\psi)^{1/2}
                       \big(b_s(\phi)+C s^{-1/2}\|\phi\|^2\big)^{1/2},
$$
由[传播积分 (4)](group-speed.md)及 (2) 第二式。两者分别对 $ds/s$ 有界积分，上盖为各自向量范数平方的固定倍。于是对任意固定 $\psi$，将 (3) 从 $s_1$ 积到 $s_2$，以 Cauchy 及 $a_s(\psi)$ 的积分尾趋零，得到对单位球 $\phi$ 一致的 Cauchy 估计。固定 $\phi$ 反向亦同。这给两个修正后强极限。

由[修正消失 (5)](group-speed.md)，第一行中可直接去掉 $\mathcal D A$。对伴随，用 (2) 第一式及[取伴随 (4)](moving-law.md)把修正换到有色侧，因 $\mathcal D(A^{(r)})=(\mathcal D A)^{(r)}$，也可用 (5)。故得 (1)。

## 真实总平移

对 $g$ 为紧支光滑总能动量函数，由 (2) 末式及[谱乘积 (4)](moving-law.md)，有
$$
       g(H_r,\mathbf P^{(r)}) T\operatorname{Op}^{(1)}_s(A)
           =T\operatorname{Op}^{(1)}_s(A)g(H_1,\mathbf P^{(1)})
                         +O(s^{-1/2}).
$$
两侧同时在 $g$ 等于一于所读能区时也与原算子相差 $O(s^{-1/2})$。故两端实际，取强极限得到交织，允许用谱投影取代平滑窗。特别不需要在色空间中把冗余零谱指定为某一种粒子。
