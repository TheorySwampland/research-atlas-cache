# 实热流的正耗散、临界首项与整锥端点

## 1　单条切线的精确单调式

采用[上轮单截面导数稿](coneupperwave.md)的候选前提，特别是内部真长度的双交换子、有限传播、磁质量滑动和 Gaussian 长度支撑。端点识别另用 12 [临界边 (1)][edge]。固定题定格的任一实际切线 $X$，$K_X(1)=1$。全篇用同一增广网，
$$
      H=M^2,\quad Q=\Lambda^2,\quad \Phi=J_X1,\quad
      w_z=e^{-zH/2}\Phi,\qquad \Re z>0 .
$$
$M$ 为真质量，$\Lambda$ 为真长度。$H(v,w)=\langle Mv,Mw\rangle$。本页结果均为纸面候选。

取 $t,c>0$，令
$$
     V(t,c)=e^{Q/(2(t+c))}w_t,\qquad
     F(t,c)=\|V(t,c)\|^2 .
$$
**定理。** 在每一条切线上
$$
 \boxed{\begin{aligned}
     -\partial_t F(t,c)&=\|M V(t,c)\|^2 ,\\
     F(t,c)&=\int_0^\infty e^{-cm^2}d\nu_0(m)
                           +\int_t^\infty\|M V(u,c)\|^2du .
 \end{aligned}}                                                     \tag{1}
$$
$\nu_0$ 是 12 的整锥标准部分磁质量条带中线测度，标准磁投影为零时取零。第一行的流固定 $c$，无须先知道磁权或整锥标准性。第二行左边及首项均有限。第一行的方向精确，无倍率误差。固定场也有正耗散，末节算出其不同的衰减阶。

**证明。** 令 $p=1/(t+c)$。在 $\Lambda$ 轴乘光滑实截断 $\chi$，由长度乘子平方公式
$$
   \|M \chi e^{pQ/2}w_t\|^2
     =\Re\langle\chi^2 e^{pQ}w_t,H w_t\rangle
       +\|(\chi'+p\Lambda\chi)e^{pQ/2}w_t\|^2 .
$$
这里 $\chi$ 指 $\chi(\Lambda)$，取零点附近恒值，长度域的乘子式参[质量相位第 2 节](currenttransport.md)。用 $p'=-p^2$ 得
$$
 \partial_t\|\chi e^{pQ/2}w_t\|^2
      =-\|M\chi e^{pQ/2}w_t\|^2+
          \langle V(t,c),[(\chi')^2+2p\Lambda\chi\chi']V(t,c)\rangle .
                                                                    \tag{2}
$$
此式内乘正指数的项先只取有界长度段。

说明去截断。固定 $t_0,c>0$，在 $t_0$ 的小复邻域里，用[复 Gaussian 稿 (3) 的证明](anglegap.md)，取 $a$ 大而固定。其截尾式给
$$
   \|\mathbf1_{\Lambda^2>B} w_z\|
       \le C e^{-\gamma B},\qquad
   \gamma<\inf_z\Re(1/(2z))-1/(4a).
$$
确实截尾的第一项是指数乘 $G_a(B)$，在 $B$ 上有二次整体界，第二项用 Cauchy。先在 $[B-1,B]$ 平均，再用谱尾单调性即可。可取 $2\gamma>\sup \Re(1/(z+c))$。因此左边的范数平方及其一阶导数均可去截断，导数可将两槽解析化后用 Cauchy。取 $\chi=\chi_b$ 在 $[0,b]$ 为一、$[2b,\infty)$ 为零、导数 $O(1/b)$。式 (2) 同时可用于两个截断之差，故在 $M$ 图下也是 Cauchy。去截断得 (1) 第一式。

$F$ 非负递减。为识别其极限，在 12 [临界边 (1)][edge] 取 $\sigma=1/(2t)$，于是 $w_t=u_\sigma$，
$$
        F(t,c)=\int \exp[-c m^2/(1+c/t)]\,d\nu_\sigma(m).
$$
该稿给每个固定正 Gaussian 权下的极限。将变动指数用两枚邻近的固定指数夹住即可。积分第一式得到第二式。

## 2　非固定运动在临界热耗散中的下界

取
$$
     h_X(u)^2=K_X(1/u)/u,\qquad X_u=\sigma_{\frac12\log u}X .
$$
$t$ 作热时间，换距离单位 $\sqrt t$ 给
$$
   F_X(tv,c)=h_X(1/\sqrt t)^2 F_{X_t}(v,c/t),\qquad
   t\|M_X V_X(tv,c)\|^2
       = h_X(1/\sqrt t)^2\,\|M_{X_t} V_{X_t}(v,c/t)\|^2 .           \tag{3}
$$
这是磁谱换元和 (1)。以下每项下界可取任意固定 $a>1$。

**定理。** 若 $Y$ 取遍满足 $k_Y^+(R_*)\ge c_*>0$ 的切线，则在充分小的 $e>0$ 上，
$$
          F_Y(1,e)-F_Y(a,e)\ \ge\ c_1>0 .                          \tag{4}
$$
常数与起点一致。也可把条件换成在 $|s|\le D$ 的某一处有 $|P_0(\sigma_sY)|\ge c_0>0$。于是若 C 失败，可取同一实际 $Y$，对 $W=\sigma_{-\frac12\log t}Y$ 及任一固定 $c>0$，在所有充分大 $t$ 上都有
$$
    F_W(t,c)-F_W(at,c)
          \ \ge\ c_1 \sqrt t K_W(\sqrt t)\ \ge\ c_2 t^{-\delta_+}.
                                                                    \tag{5}
$$
$\delta_+<1/4$。若 $W$ 在远离固定集的紧不变集上，(5) 对每枚 $W$、充分大的每个 $t$ 一致成立。此处用[几何平均稿第 3 节](rgpluslog.md)的中点势平衡选取 $D,c_0$。选择第一种 $Y$ 用[质量输运第 6 节](currenttransport.md)。

**证明。** 若 (4) 失败，取 $e_j\downarrow0$ 及 $Y_j$，由 (1) 有
$$
      \int_1^a\|M V(t,e_j)\|^2dt\longrightarrow0.
$$
任取固定有限长度段、$M$ 图范数不超过一的 $v_j$ 支在其内。乘以在该段邻域为一的更大光滑长度窗 $\chi$，则
$$
          z\longmapsto H(v_j,\chi e^{Q/(2z)}w_z)
$$
在右半平面全纯，局部一致有界。由长度局域性及紧片乘子图估计，在 $[1,a]$ 把指数 $1/(2t)$ 换成 $1/(2(t+e_j))$ 只差 $O(e_j)$。故在这段上的二次积分趋零，正规族给整个右半平面局部一致趋零。按[单截面导数稿 (4) 及第 6 节](coneupperwave.md)，对实正 $\sigma,\tau$ 得
$$
      Q(w_\sigma,w_\tau)-\sigma\tau H(w_\sigma,w_\tau)\to0
$$
并可延拓到两槽复参数，进而 $P_{2R_*}(Y_j)\to0$ 与 $P_0(\sigma_sY_j)\to0$ 于 $|s|\le D$。两种条件均矛盾。由 (3) 得其余结论。

## 3　正权下的第二项恰为临界图能量

仅本节以后取[角能量稿](coneupper.md)的正磁权 $\mu$，$d=1/2+\delta$，$\nu=1-\delta$。写 $F$ 为正权积分，按共用磁列的等距规范统一除掉常数振幅，故
$$
 \|\ J f\|^2=\int |f(m)|^2m^{2\delta-1}dm,\qquad
                      \|w_t\|^2=N t^{-\delta},\quad N=\Gamma(\delta)/2 .
$$
令 $\mathcal T$ 为所有有限长度支撑的 $M$ 图向量。对 $z$ 在右半平面，按局部图理解
$$
    R_z=e^{Q/(2z)}w_z,\quad
    \mathcal E(z)=\sup_{v\in\mathcal T,\ \|Mv\|\le1}
                                     |H(v,R_z)|^2,\qquad
    D_E=\mathcal E(1).
$$
不要求 $R_z$ 是普通向量。也不把 $\mathcal E$ 当成截断后磁压的某项形式幂级数。

**定理。** 有 $0\le A_\infty\le N$，
$$
 \boxed{\quad
  F(\infty,c)=A_\infty c^{-\delta},\qquad
  \lim_{t\to\infty} t^\delta\!
            \left[F(t,c)- A_\infty c^{-\delta}\right]= D_E/\delta .
      \quad}                                                       \tag{6}
$$
允许 $D_E=\infty$。若 $D_E$ 有限，$0<c\le t$ 时有上界
$$
  F(t,c)- A_\infty c^{-\delta}
       \le \frac{D_E}{\delta}t^{-\delta}
            + C\sqrt{D_E}\,c^{\nu/2}t^{-(1+\delta)/2}
            + C c^\nu t^{-1}.                                      \tag{7}
$$
[实热和截锥的联系](coneflowstrip.md)将证明 $D_E=0$ 恰在该正权只看到固定点时发生，并给出与上轮截锥导数临界系数 $L$ 的严格比较。

**证明。** 由 02 [单向长度支撑][scalar]，在共用列上，$w_z$ 的真长度谱尾不大于其参考长度尾。参考长度波为 $z^{-\delta} r^{\delta-1/2}e^{-r^2/(2z)}$。这是规范 $V_sJf=J[s^\delta f(s\cdot)]$ 下对 $L^2(dr)$ 的表示。因此
$$
  F(t,c)\le N (t^{-1}+c^{-1})^\delta,\qquad
  F(t,c)=t^{-\delta}F(1,c/t) .
$$
这给 $A_\infty$ 及其形式。(1) 仍在正权积分后成立，由单条切线的指数域局部界或 Tonelli 即可。

当 $D_E<\infty$ 时，用 $W(1)$ 表示 $H(v,R_1)=\langle Mv,W(1)\rangle$，其范数平方为 $D_E$。$M\mathcal T$ 在正质量空间稠密，因为长度截断在 $M$ 图稠密，$M$ 无核。前者的证明是取 $\chi_b,\sqrt{1-\chi_b^2}$ 的光滑二窗，导数 $O(1/b)$，按质量分割恒等式及闭性即可在 $M$ 图逼近。

对 $0<\lambda\le1$，记 $B_\lambda=e^{-\lambda Q/2}$。有
$$
 \begin{split}
      \|M B_\lambda R_1\|&\le
               \sqrt{D_E}+C\lambda^{\nu/2},\\
       M B_\lambda R_1&\longrightarrow W(1)
                \qquad\text{强收敛}.                               \tag{8}
 \end{split}
$$
事实上，记 $E=\|M B_\lambda R_1\|$。按 (2) 所用的乘子式，
$$
 E^2=\Re\langle M B_\lambda^2 R_1,W(1)\rangle+
              \lambda^2\|\Lambda B_\lambda R_1\|^2 .
$$
先乘有限长度截断再撤去即可，指数留有 $\lambda$ 余量。参考长度尾比较使 $\|B_\lambda R_1\|^2\le C\lambda^{-\delta}$，末项用减半 $\lambda$ 至多为 $C\lambda^\nu$。再对 $B_\lambda R_1$ 用二窗 $B_\lambda,\sqrt{1-B_\lambda^2}$ 的质量分割，
$\|M B_\lambda^2 R_1\|^2\le E^2+C\lambda^\nu$。导数界 $C\sqrt\lambda$，零处可先用光滑平坦截断逼近并用闭性。上述两式给 $E\le\sqrt{D_E}+C\lambda^{\nu/2}$。对 $M\mathcal T$ 测试时有局部图收敛，得到强收敛。若 $D_E=\infty$，同样的局部测试给 $E\to\infty$。

最后，
$$
   \|M V(u,c)\|^2=u^{-1-\delta}\,
            \|M B_{c/(u+c)}R_1\|^2.
$$
将 (8) 和无限情形分别代入 (1) 直接积分，便得 (6)–(7)。

**固定场检验。** 在固定场上参考长度等号成立，$F(t,c)=N(t^{-1}+c^{-1})^\delta$。此时 $F(t,c)-F(at,c)=O_c(t^{-1})$。可见 (4)–(5) 里必须单独扣清的正是不同于这一基准的额外耗散。

[edge]: ../../20261212-ising-12-scale-flow/cone/edge.md
[scalar]: ../../20261211-ising-c4-02-entropy/scalar.md
