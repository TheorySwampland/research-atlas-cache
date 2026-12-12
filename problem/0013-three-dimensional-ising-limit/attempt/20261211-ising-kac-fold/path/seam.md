# 单轴的混合磁词只留下低光向频率

Lacia。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的实际磁切线，亦可取有一致上盖的直积分。引用 [08 剖面 (1)–(2)][profile]、[楔对偶 (1)–(3)][wedge]、[磁测试 (2)–(4)][energy]、[11 多薄窗 (3)][contact] 和各自候选前提。源波若取[法向边界值 (2)–(4)][source]，这里只用其**单轴**条件，允许无限静止自旋。

## 结论

取 $u=(t-x)/\sqrt2,\ v=(t+x)/\sqrt2$，平移相位 $au+bv-ky$，$E=1+a+b$。在原点的光面用
$$
            H_f=b\int f(Y+z)\mu(dz),\qquad V_s=e^{isH_f},
$$
$f$ 实光滑，$0\le f\le1$，各阶导数有界。固定有限个两两有正距的紧横窗 $I_i$，均与 $0$ 隔开。第 $i$ 枚磁测试为
$$
       h^{-1}d_i(u/h,v,y),\qquad 0<h<1 ,
$$
$d_i$ 在固定紧盒中光滑实值，横坐标在 $I_i$，第一变量支在 $[-C,0)$ 或 $(0,C]$。允许光滑有界族，支撑离零的距离不进入常数。各窗在小 $h$ 时两两严格类空。令 $A$ 为 $u<0$ 组的磁乘积，$B$ 为 $u>0$ 组的磁乘积，空组取一。

若 $f$ 在所有 $I_i$ 邻域为零，则对每个 $0<\epsilon<1$ 有
$$
           \boxed{\quad
       \|\mathbf1_{H_f\ge h^{1-\epsilon}}AB\Omega\|
                         =O_{\epsilon,N}(h^N)\qquad(N>0).
                  \quad}                                           \tag{1}
$$
常数允许依赖剖面、盒、词长和有限阶光滑半范数。令 $W$ 为点源，要求有 $m<\infty,\ 0\le s<1/2$ 满足
$$
   \|E^{-s}(1+b)^{-m}W\|<\infty,\qquad
     e^{iH_g}W=e^{ibg(0)}W
         \quad\text{于 }\big(\operatorname{Dom}E^{1/2}(1+b)^l\big)^*
$$
对所有有界实光滑剖面 $g$（各导数有界）与充分大 $l$ 成立。取 $\chi\in C_c^\infty(\mathbb R)$ 在零附近为一，$L=h^{1-\epsilon}$。则
$$
  \boxed{\quad
   \left\langle W,\big(1-\chi(b/L)\big)AB\Omega\right\rangle
                      =O_{\epsilon,N}(h^N)\qquad(N>0).
         \quad}                                                     \tag{2}
$$
还可分开两组。令 $A^{[r]}=e^{irb}Ae^{-irb}$，$\omega\in\mathcal S(\mathbb R)$ 的 Fourier 变换在零附近为零。则
$$
 \boxed{\quad
   \int_{\mathbb R}L\omega(Lr)
             \left\langle W,A^{[r]} B\Omega\right\rangle\,dr
                    =O_{\epsilon,N}(h^N)\qquad(N>0),
        \quad}                                                      \tag{3}
$$
平移 $B$ 组也成立。三式同样适用于伴随词。以 $w_v$ 为输入时，[质量累积 (3)][kernel] 的 $0<\sigma<1/2$ 足以取 $s<1/2$。事实上取 $(1/2+\sigma)/2<s<1/2$，在 $a\le T,\ b\le U$（$T,U\ge1$）内先积 $dk$ 再积 $db/b$，质量增长给波范数平方至多 $C(TU)^{1/2+\sigma}$。

## 一侧在大平台之内

设 $f$ 在 $A$ 组的横窗邻域为零。取 $R=c/h$，$c>0$ 足够小。若 $u<0$ 落在这组紧支内，则
$$
         v+\frac{(y-y')^2}{-2u}>Rf(y')-C_0
                           \qquad(y'\in\mathbb R)
$$
对固定 $C_0$ 成立。先用共同纵平移 $C_0$ 将此组送入 $W_{Rf}$。因为该平移与 $H_f$ 对易，不影响谱上盖。记平移后向量为 $\xi$，$K$ 为实推进生成元，$e^{itK}$ 使 $v\mapsto e^t v$。则 $\xi$ 和 $V_{-R}\xi$ 都在右楔实空间。前者用 $f\ge0$，后者用移去剖面的酉等式。各磁窗谱截断的乘积给出所需实闭包，撤截断可用两两强对易和磁词真空范数有限。

记词长为 $d$。对每个整数 $n\ge0$，
$$
   \|K^n\xi\|+\|e^{-\pi K}\xi\|
        +\|e^{-\pi K}V_{-R}\xi\|\le C_n h^{-C_d}.                  \tag{4}
$$
$C_d$ 与 $n$ 无关。实推进微分仅用 $u\partial_u,v\partial_v$，保留测试的归一与固定盒上盖。用 [11 多薄窗 (3)][contact] 每枚至多付 $h^{-\beta/2}$ 及对数，$\beta<3/4$。后两项用 Tomita 实性，各等于 $\|\xi\|$。

令 $P_D=\mathbf1_{H_f\ge D}$。对 $0<\alpha<\pi$ 有
$$
     \|P_D e^{-\alpha K}\xi\|
        \le e^{-RD\sin\alpha}\|\xi\| .                               \tag{5}
$$
确实对实 $t$ 用 $e^{itK}V_R=V_{e^t R}e^{itK}$，在 $0<\Im t<\pi$ 将其施于 $V_{-R}\xi$。左边为 $\xi$ 的虚推进，右边第一因子为收缩，第二因子由条带两端的模范数与谱插值控制，两份连续边值相同，故内值相同。取 $t=i\alpha$ 得 (5)。

对每个 $n\ge1$，取 $\alpha=(RD)^{-1/2}$，先设 $n\alpha\le\pi/2$。以 $1-(1-e^{-\alpha K})^n$ 近似恒等，各项用 (5)。余项在 $K\ge0$ 以 $\alpha^n|K|^n$ 控，在 $K<0$ 以 $C_n\alpha^n e^{-\pi K}$ 控。由 (4) 并调整小 $RD$ 段，得任意 $q>0$ 的
$$
    \|P_D A\Omega\|\le C_q h^{-C_d}(1+RD)^{-q},\qquad
    \|H_f^n A\Omega\|\le C_n h^{n-C_d}.                              \tag{6}
$$
后式按 $D$ 二幂求和。对 $B$ 组取 $-C_0$ 的纵平移及 $W_{-Rf}'$，模推进方向反向，两处符号同时反转，故 (6) 不变。

## 两组的有限差分

在每枚磁测试的谱上截到绝对值不超过 $h^{-1}$，用 $A_0,B_0$ 表所得有界乘积。则
$$
       \|A_0\|+\|B_0\|\le2h^{-d_*},
       \quad
       (A_0-A)\Omega,\ (B_0-B)\Omega,\
             (A_0B_0-AB)\Omega=O_N(h^N)                             \tag{7}
$$
于普通范数，$d_*$ 是总词长。确实用共同谱定理，在任一被删的第 $i$ 窗上多插 $k$ 个该磁窗及 $h^k$。多薄窗上盖即使重复也适用，额外费用为 $O(h^{k(1-\beta/2)})$ 乘对数，足以任取精度。若两组各纵移不超过 $c_1/h$，对 $c_1$ 充分小所有窗仍两两严格类空，(7) 的末一项仍一致。此时用共同谱上的 Hölder，单窗全部矩由纵平移不变与多薄窗上盖支付。

以下将 $R$ 的常数减小一次。记 $A_t=V_t A_0 V_{-t},\ B_t=V_t B_0 V_{-t}$。两组分别属于
$$
          \mathcal M(W_{Rf-C_0}),\qquad\mathcal M(W_{-Rf+C_0})'
$$
在共轭前的范围。为使两组在同一剖面两侧，还需处理 $f$ 为零处的常数 $C_0$。取有界光滑实函数 $g$ 在 $A$ 组横窗附近为 $-2C_0$，在 $B$ 组横窗附近为 $2C_0$。用上节几何式分别在近横窗与余区，实际有
$$
        A_0\in\mathcal M(W_{g+Rf}),\qquad
        B_0\in\mathcal M(W_{g-Rf})'.
$$
所以 $[A_t,B_z]=0$ 于 $|t|,|z|\le R$，只用 [08 剖面 (2)][profile] 和剖面序。

置 $\Delta_r C_t=C_{t+r}-C_t$。当 $2n|r|\le R$ 时，
$$
 \begin{aligned}
      (V_r-1)^{2n}A_0B_0\Omega
       &=\sum_{j=0}^{2n}\binom{2n}{j}
             (\Delta_r^j A)_0(\Delta_r^{2n-j}B)_{jr}\Omega .
 \end{aligned}
$$
每项可让高阶差分先作用于真空。其 $k\ge n$ 阶范数由 (6)、(7) 至多为 $C_n h^{-C_{d_*}}(|r|h)^k+O_N(h^N)$。另一因子用算子范数。因此在 $0\le r\le 1/L$ 上，换回 $AB\Omega$ 后有
$$
    \|(V_r-1)^{2n}AB\Omega\|
                \le C_n h^{-C'_{d_*}}h^{n\epsilon}+O_N(h^N).
$$
平方后按 $L\,dr$ 平均，谱变量 $\lambda\ge L$ 上乘子平均值 $\int_0^1|e^{it\lambda/L}-1|^{4n}dt$ 有正下盖。令 $n$ 足够大得 (1)，阈值允许任意固定正倍数。

## 负图与两组的独立移动

取 $f$ 在原点邻域为一、两组横窗邻域为零。由源条件可把 (2) 的 $b$ 换成 $H_f$，用 Fourier 积分即可。按[剖面图界][point]，$V_r$ 在 $\operatorname{Dom}E^{1/2}(1+b)^l$ 的图范数至多增长 $C_l(1+|r|)$，因为 $\sqrt{M^2+k^2}$ 的增量由 $|r|b\|f'\|_\infty$ 控制。因此 $(1-\chi(H_f/L))AB\Omega$ 在这份图里至多付 $h$ 的固定负幂，普通范数由 (1) 快降。取 $0<\theta<1$ 使 $\theta\ge2s$，再取 $l\theta\ge m$，谱插值即得 (2)。

对 (3) 重选 $f$ 在 $A$ 组横窗附近为一，在原点和 $B$ 组横窗附近为零。置
$$
   C_r=e^{ir(b-H_f)}A_0 e^{-ir(b-H_f)},\qquad
   D_r=e^{-irH_f}B_0 e^{irH_f}.
$$
由于 $1-f$ 在 $A$ 窗上为零，$f$ 在 $B$ 窗上为零，两组在共轭前分别处于 $W_{g+R(1-f)}$ 和 $W_{g-Rf}'$ 的代数，共轭后在 $|r|\le R$ 仍分别处于 $W_g$ 和 $W_g'$ 的代数。故不同参数时也对易。用 (6) 对 $A$ 取 $1-f$，对 $B$ 取 $f$，仍得上节的高阶差分上盖。更直接地，在 $|r|\le R$ 内将 $C_r\Omega,D_r\Omega$ 各作 $n-1$ 阶 Taylor 外推，以 $n$ 个节点 $r_j=j$（$0\le j<n$）的 Lagrange 插值表示。由 (6)、(7)，每份插值余量至多
$$
   C_n h^{-C_{d_*}} h^n(1+|r|)^n
                           +O_N(h^N)(1+|r|)^n .
$$
先在 $C_rD_r\Omega$ 中替换 $D_r\Omega$，再替换 $C_r\Omega$ 时，把已插值的 $D_{r_j}$ 移至左边。为避免多付 $(1+|r|)^n$，第二次插值用更高阶 $n'$，首份保持 $n$。所得向量多项式积分为零，因为 $\omega$ 全部矩为零。常数 $C_{d_*}$ 及两有界因子的范数幂均与 $n,n'$ 无关，积分后首项付 $h^{n\epsilon}$，第二次的项付 $h^{n'\epsilon-(1-\epsilon)n}$，依次选择 $n,n'$ 即得任意次幂。$|r|>R$ 的多项式及原积分尾由 $LR\gtrsim h^{-\epsilon}$、Schwartz 快降支付。故由 (7) 有
$$
       \left\|\int L\omega(Lr)\,V_{-r}A^{[r]}B\Omega\,dr\right\|
                                          =O_N(h^N).
$$
在区间外用 [磁测试 (3)][energy] 的普通 Schwartz 半范数上盖，允许 $h^{-1},|r|$ 的固定多项式。用同样上盖和剖面图界，整个向量在前段的半阶图中至多为 $h$ 的固定负幂。插值并用 $V_r W=W$ 即得 (3)。交换两组后仍取原点附近为零的剖面，在上述几何式中把 $1-f$ 与 $-f$ 的角色对换，给出移动 $B$ 的同一结论。

## 界限

这里未把 (3) 加强到同组中每枚磁窗各自移动。若 $b$ 与 $h$ 同阶，则 $a\asymp h^{-1}$ 仍允许质量及横动量均在固定带内。沿实推进将 $(u,v)=(hU,V)$ 换成 $(U,hV)$，正好把这个余区移回普通尺度及反向零面。故 (1)–(3) 本身不排除由反向零面读数产生的混合实性缺口。

[profile]: ../../20261211-ising-c4-08-even-spectrum/ward/profile.md
[wedge]: ../modular/wedge.md
[energy]: ../modular/energy.md
[contact]: ../../20261212-ising-11-scale-rigidity/contact.md
[source]: ../mellin/source.md
[kernel]: ../mellin/kernel.md
[point]: ../../20261211-conformal-locality/shellflux/point.md
