# 两频向量可由放大后的原子和逼近

Lacia，ising-06。采用[单切线 (1)–(6)](fiber.md)、[分位数 (1)–(10)](quantile.md)及其上游候选输入。本页先在多次取样共同子列上工作。以下由[单切线稿](fiber.md)取普通质量律时只用反号版本。按主端[独立相位 (2)](../packet/phase.md#标记极限的输入缩减)替换其分离步骤后，反号零点也不再需要。

## 结论

沿用[梯度稿 (1)–(3)](gradient.md)的 $A_n,V_n,Z_n,\eta_n,\Pi_n,\omega$，其中 $r_n\to+\infty$，一次位置测度取 $T_X$。用 $z_x=\eta_n(\{x\})$，$p=p_n$ 为任意实数列，$|p|\to\infty$，并写
$$
    C_n(g)=\int e^{ipx}g(x)\eta_n(dx),\qquad
    C_n^b(g)=\int e^{ipx}g(x)b(z_x)\eta_n(dx) .
$$
$g$ 为离零光滑紧窗，允许复值。$b$ 为有界连续函数，先要求在零附近为零。此时 $C_n^b$ 在每个样本上只是有限原子和。则
$$
   \boxed{\quad
      \lim_n\int |C_n(g)-C_n^b(g)|^2d\Pi_n
         =\int |g(x)|^2 z|1-b(z)|^2d\mathfrak b_X(x,z) .
      \quad}                                                       \tag{1}
$$
若 $0\le b_\delta\le1$，在 $[0,\delta]$ 取零，在 $[2\delta,\infty)$ 取一，(1) 右边随 $\delta\downarrow0$ 趋零，且左边误差对任意固定 $2\le q<\infty$ 的 $L^q(d\Pi_n)$ 范数也趋零，先送 $n$ 再送 $\delta$。这比只知道 $C_n$ 自身的平方范数多给了一份与选中原子的相位配对。

对 $f\in C([0,\infty])$，置 $b_f(z)=f(z^{-1/2})$，$b_f(0)=f(\infty)$。还有不必乘大原子截断的强极限
$$
   \boxed{\quad
      \left\| f\left(\frac M{r_n|p_n|}\right) C_n(g)Z_n
                       - C_n^{b_f}(g) Z_n\right\|\longrightarrow0 .
         \quad}                                                     \tag{2}
$$
(1)–(2) 对每条 $r_n\to+\infty$ 的序列成立，无须预选子列。式 (2) 只含质量乘子；若再带角位置，可按[质量律的拼合步骤](mass.md#拼合小窗)对角位置作固定连续乘子逼近。

## 选中一枚原子时的质量型

取[分位数 (1)](quantile.md#一枚可读原子)的振幅 $B$、相位 $T$ 和选中位置 $x_*$，质量 $z_*\in[c_B,C_B]$。允许将 $B$ 乘有界光滑柱函数或若干份这种振幅，只需在每次使用中仍有固定的局部质量截断，且 $B$ 在 (10) 的意义下可逼近。有限个振幅的乘积可用该稿末段的同一逼近，保持普通上盖。用 $\mathcal V_{n,p}$ 表 $V_n$ 配上等价的原像范数
$$
      \|v\|_{n,p}^2=\|v\|^2+p^{-2}\|v\|_{V_n}^2 .
$$
与在 (1) 中直接使用不规则的 $B_n Z_n$ 不同，读能量型时先用实光滑可用柱函数 $F$，$F(0)=0$，使其 $L^2$ 逼近误差如[分位数 (10)](quantile.md#预解)。由同一稿 (6)–(9)，
$$
  \limsup_n
     \left\|\left(p^{-2} A_n-\Gamma_n(T,T)\right)
                  e^{\pm ipT_n} F_n Z_n\right\|_{\mathcal V_{n,p}^*}
       \le C_T\|(F-B)\partial T\|_\omega .                         \tag{3}
$$
先取 $B$ 实。确实 (9) 的证明只须把 $R_n u_n$ 换成 $\|v_n\|_{n,p}\le1$ 的任意测试。仍有 $\|v_n\|\le1$、$\|v_n\|_{V_n}\le|p|$，故该证明给 $C_T\|\mathcal D(F\partial T)\|$ 的上盖。由[原子消去](atom.md)有 $\mathcal D(B\partial T)=0$，得 (3)，其右边由 $\eta(|\partial T|^2)$ 的统一上盖和逼近误差控制。此结论对任意自由超滤可用。对 $\cos(pT_n)$ 和 $\sin(pT_n)$ 取两符号相加减，(3) 仍成立。$B$ 复值时分别逼近两份实振幅。

取另一份光滑紧窗 $h$，则有
$$
   \boxed{\quad
   \lim_n\left(
        \int e^{-ip x_{*,n}}\overline{B_n}\,C_n(h)\,d\Pi_n
            -\int\overline{B_n}z_{*,n} h(x_{*,n})\,d\Pi_n
                              \right)=0 .\quad}                    \tag{4}
$$

**证明。** 先把 $B$ 换成任一同类实振幅，最后复化。$C_n(h)$ 的实虚两份记为 $Q_n$，各有 $\|Q_n Z_n\|_{n,p}\le C_h$。因为普通项由两次取样上盖，梯度项用[实能量等式 (2)](gradient.md#记号)，$|\partial Q_n|\le C_h(1+|p|)$ 且支撑固定。将 $Q_n Z_n$ 与 (3) 的余弦、正弦版本作实部配对。对两份实乘子 $U,Q$，实极化给
$$
         \Re\langle Q Z_n,A_n U Z_n\rangle
                         =\int\Gamma_n(Q,U)d\Pi_n .
$$
这也适用于 $U=F_n\cos(pT_n)$ 或 $F_n\sin(pT_n)$，先在每个固定 $n,p$ 作分位数光滑逼近，按图极限传递。普通配对本身是实数。用这四个实等式做复线性组合，第一槽取共轭，便可在标量积分里写成
$$
 \begin{aligned}
   &\int e^{-ipT_n}F_n\Gamma_n(T,T) C_n(h)d\Pi_n\\
   &\hspace{6mm}=\int e^{-ipT_n}F_n
             \int e^{ipx} h(x)\partial T(\eta_n,x)\eta_n(dx)\,d\Pi_n
                                       +\mathcal R_{n,F}.
 \end{aligned}                                                     \tag{5}
$$
这里 $\limsup_n|\mathcal R_{n,F}|\le C_{h,T}\|(F-B)\partial T\|_\omega$。具体在梯度积中主项为 $(-ip)(ip)/p^2=1$。导数落在 $F$ 或 $h$ 上只付 $O_{h,F,T}(1/|p|)$，用梯度的二次上盖。质心扣除项为 $O_{h,F,T}(r_n^{-2})$，因两份未中心化的一次积分至多为 $C_{h,F,T}(1+|p|)$ 乘固定紧段质量的多项式，且均无常数。如此取四式只是组合实部，并未把实能量等式错用在一般复乘子上。

在 (5) 两端将 $F$ 换为 $B$。左侧误差用 $\Gamma_n(T,T)$ 的统一上盖及 $C_n(h)$ 的普通二次上盖。右侧内积分的二次范数由 $\eta_n(|\partial T|^2)\le C_T$ 及 $\int\eta_n(|h|^2)d\Pi_n\le C_h$ 控制。因此逼近误差可任意小。由[分位数 (4)](quantile.md#分位数及其梯度)，左端剩 $e^{-ipx_*}B(1/z_*-r_n^{-2})C_n(h)$，右端剩 $B h(x_*)$。最后将振幅换成 $z_* B$ 即得 (4)，其在 (10) 的逼近来自同一连续标记截断。复系数由实线性相加。

## 多个不交区间

设 $B_1,B_2$ 来自两个闭包不交的位置窗，记相应质量和位置为 $z_i,x_i$。有
$$
       \int e^{ip(x_1-x_2)} B_1(\eta_n) \overline{B_2(\eta_n)}
                      d\Pi_n\longrightarrow0 .                      \tag{6}
$$
此处省略标记的 $n$。事实上用 $T=T_1-T_2$，在 $B=B_1\overline{B_2}$ 的有效样本上
$$
      T=x_1-x_2,\qquad
      \partial T=\mathbf1_{x=x_1}/z_1-\mathbf1_{x=x_2}/z_2,
               \qquad \Gamma_n(T,T)=1/z_1+1/z_2 .
$$
故 (3) 及[分位数的预解步骤](quantile.md#预解)仍成立，质量平方读数在有效集上有固定正下界。可直接在 (3) 中以一枚实可用乘子 $G$ 作用于 $Z_n$ 测试，其中 $G$ 在所需的质量截断盒上为一、在零样本附近为零。其图范数 $\|G_n Z_n\|_{V_n}$ 一致有界。左端的 $p^{-2}A_n$ 项配对因此为 $O_F(1/|p|)$，其余照 (5) 先替换振幅。将 $B$ 除以 $1/z_1+1/z_2$，因各个标记离零且有界，仍可用分位数 (10) 的连续逼近，便得 (6)。

## 拼回所有标记

对固定的 $b$，在 $\operatorname{supp}g$ 的稍大紧段 $K$ 内划分闭包不交的小区间 $I_j$，令 $g_j=g\varphi_j$ 为对应的光滑分片，留足够窄的隙。先将 $b$ 的支撑限于 $[\delta,L]$，$\delta>0$，高端用 $\eta_n(K)$ 的高阶矩去除即可。对每片取 $\chi_j=1$ 于 $g_j$ 的支撑，按[分位数 (1)](quantile.md#一枚可读原子)取 $B_j$。总质量截断在大窗读数不超过预设的 $L_0>L$ 时取一，过渡在 $2L_0$ 前结束，局部读数 $\eta_n(\chi_j)$ 的下截断取在 $\delta/2$ 以下。各片由同一大窗读数控制。则
$$
      C_n^b(g)\quad\text{可在 }L^2(d\Pi_n)\text{ 中以}\quad
               \sum_j e^{ipx_{j,n}}B_j(\eta_n)
             \quad\text{逼近}.
$$
这里的含义是先作 $n$ 的上极限，再按精度选取固定截断和有限划分。具体地，去掉大窗上截断的误差平方由 $C_{g,b}\int_{H>L_0}H^2 d\Pi_n$ 支付。缝隙误差由[质量稿的分片](mass.md#拼合小窗)中的两次测度控制。在 $H\le2L_0$ 时，每个有贡献的区间至少有一枚质量不小于 $\delta$ 的原子，故区间数至多 $2L_0/\delta$。因局部突出程度不足而被 $\psi$ 删去的部分，由[质量稿 (5)](mass.md#从大原子读到一枚小窗)，其总误差平方至多
$$
      C_{g,b}\frac{2L_0}{\delta}
       \int\!\iint_{K^2,\,0<|x-y|\le d}
                          \eta_n(dx)\eta_n(dy)d\Pi_n ,
$$
其中 $d$ 为最大区间直径。用[严格近点](fiber.md#不用齐次性恢复精确对角)，先取 $n$ 上极限后送 $d\downarrow0$ 即可。普通误差与 $p$ 无关。上述近似的振幅均受 $C_{g,b}\eta_n(K)$ 逐样本支配。

对每个有限分片，用 (4) 配对 $C_n(g)$，用 (6) 和各片自身的对角读数计算有限和的平方。按[质量稿 (4)](mass.md#从大原子读到一枚小窗)的单原子换元和同样的严格近点估计取回各片，给
$$
 \begin{aligned}
    \lim_n\int\overline{C_n^b(g)}C_n(g)d\Pi_n
         &=\int |g(x)|^2 z\overline{b(z)}d\mathfrak b_X,\\
    \lim_n\int |C_n^b(g)|^2d\Pi_n
         &=\int |g(x)|^2 z|b(z)|^2d\mathfrak b_X .
 \end{aligned}                                                       \tag{7}
$$
在第一行，(4) 的 $z_*h(x_*)$ 给未截断的那一枚原子质量。对实 $g$，$|C_n(g)|$ 逐样本不依赖 $p$ 的符号，故[单切线 (2)](fiber.md#结论)只用反号版本就给其平方范数的极限。对正负任一调制，先代实 $g$ 和实 $b_\delta$ 入 (7)，即得 $C_n(g)-C_n^{b_\delta}(g)$ 的二次范数在两重极限中为零。对复 $g$ 分两次应用即可。因此对复 $g$ 自身的平方也有极限 $\int |g|^2 z\,d\mathfrak b_X$。与 (7) 合用得 (1)。高于二阶的逼近由所有固定紧矩插值得到。

对 $b=b_\delta$ 的截断和，用[分位数 (2)](quantile.md#一枚可读原子)分别处理每个 $B_j$，得到 (2) 两端均乘 $b_\delta$ 的版本。固定分片先取极限，然后由上述估计恢复截断和。对一般 $f$ 先减去 $f(\infty)$，此时 $b_f$ 在零标记为零，故右侧去掉 $b_\delta$ 的费用由 $\sup_{0\le z\le2\delta}|b_f(z)|$ 及紧窗二次矩支付。左端去掉截断用 (1)，加回常数即证 (2)。整个证明沿任意多次取样共同子列适用，极限中的 $\mathfrak b_X$ 已由[单纤维稿](fiber.md)确定，故也适用于任意两频序列。

**界限。** (1) 中的逼近是在普通范数中。趋于零的标记仍可能承担全部逃向无穷的质量二次矩。
