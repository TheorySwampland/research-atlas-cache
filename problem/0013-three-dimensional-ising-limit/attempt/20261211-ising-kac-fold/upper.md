# 从亚临界的最坏尺度取得严格上幂

设在 $\beta_j<\beta_c$、$R_j\to\infty$ 时，每条真实方差归一的场切线都有坐标与面对角方向的多项式反射正性。满足[镜像序条件 (1)](reflection.md)的有限程核已满足这个输入，包括径向非增核。本页仅在这一输入下给出
$$
 \begin{aligned}
 \frac{\chi_s}{\chi_r}&\le C_\eta(s/r)^{2+\eta}\qquad(0<\eta<1),\\
 \frac{B_s}{B_r}&\le C(s/r)^{1-\delta}\qquad(\delta>0)
 \end{aligned}\qquad 1\le r\le s.                                   \tag{1}
$$
$\delta$ 依赖核。两个结论都对 $0\le\beta\le\beta_c$ 一致。临界时第一式及[尺度 (4)](scale.md)给 $q(s)/q(r)\lesssim_\eta(r/s)^{1-\eta}$。第二式待有全尺度 $B_r\lesssim J_r$ 后可将该上盖提升至指数 $1+\delta/2$。

## 共同抽取

此页的 $G,\chi,B$ 取当前温度，记 $v_s=\chi_s/s^3$。对非负平移不变协方差 $G$ 和 $G^2$，格块方差比较给 $\chi_{2s}\lesssim\chi_s,\ B_{2s}\lesssim B_s$，常数与温度无关。$G^2$ 用两份独立自旋的逐点乘积。只需二幂倍率，最后单调性恢复全部半径。

考察 $R=R_j\to\infty$，$0\le\beta_j<\beta_c$，以 $R^3\sqrt{v_R}$ 归一 $M_R$。此规范与任一固定正窗的标准差可比，一致紧性、共同矩与 Wick 支配同[磁化场紧性][field]。若存在固定 $0<p\le1$，使每个固定二幂 $t>0$ 在充分大 $j$ 时满足
$$
                  v_{tR}/v_R\le C t^{-p},                            \tag{2}
$$
则任一切线的位移协方差为非负非零密度 $k$，且 $k(x)\le C'|x|^{-p}$。确实，小球质量至多 $C t^{3-p}$，单位方盒内总质量为一。离零的二幂环带上用弱 MMS 及 $q(s)\lesssim v_s$ 得逐点上盖。若温度未被下限隔开，下述坏尺度必有 $\beta_j\to\beta_c$，故可用[尺度稿](scale.md)中 $\beta\ge\beta_c/2$ 的统一弱 MMS。为看这一点，任何严格亚临界闭区间上整格 $\chi_\infty$ 一致有限，$B_\infty\le\chi_\infty$，不可能出现下述无界比值。

## 易感率

固定 $\eta\in(0,1)$，取 $p=1-\eta$。若第一式失败，则在一列亚临界温度可取 $r\le s$ 使 $s^p v_s/(r^p v_r)\to\infty$。临界失败也能转到亚临界，因为每个固定有限半径的自由关联由下连续。在同一温度的二幂 $u\ge r$ 中最大化 $u^p v_u$，记最大点为 $R$。存在性由 $\chi_\infty<\infty$。固定倍程比较使 $R/r\to\infty$，遂有 (2)。这与[谱稿的库仑端点](spectrum.md)中 $p<1$ 不可能矛盾，证明第一式。此处只用线性反射正性。

## 平方泡

若第二式失败，取 $\delta_j\downarrow0$，可在亚临界取二幂 $r\le s$，使 $B_s s^{-1+\delta_j}/(B_r r^{-1+\delta_j})\to\infty$。同样在二幂 $u\ge r$ 中最大化 $B_u u^{-1+\delta_j}$ 取 $R$。则 $R/r\to\infty$ 且
$$
 B_{tR}\le t^{1-\delta_j} B_R\quad(tR\ge r,\ t\text{ 为二幂}),\qquad
                         B_R\asymp R^3 v_R^2.                        \tag{3}
$$
次式一边是 Cauchy。另一边因 $B_R-B_{R/2}\ge(1-2^{-1+\delta_j})B_R$，用弱 MMS 得外壳平方和至多 $C R^3 v_R^2$。再对 $tR$ 用 Cauchy 得 $v_{tR}/v_R\le C t^{-1-\delta_j/2}$，在极限中给 $k(x)\le C/|x|$。严格地，固定 $t$ 后 $t^{-\delta_j/2}\to1$，故可在 (2) 用统一常数和 $p=1$。

按[谱稿 (3)](spectrum.md)，沿此列所得场 $X$ 的协方差谱 $s$ 满足 $L^2s(L\xi)\to A/|\xi|^2$，并以 $C|\xi|^{-2}$ 支配。令 $X^{(L)}(f)=L^{-1/2}X(L^3 f(L\cdot))$，其协方差恰趋于非零库仑核。以下验证在二次放大时保留真实四阶缺口。

取固定二幂 $L\ge1$，$T=R/L$，先令 $j\to\infty$。用格块行和及单位盒内正下界的紧支窗比较，或直接用位移测度在盒上的收敛，得
$$
                v_T/(L v_R)\longrightarrow
                         L^2\int_{[-1/L,1/L]^3} k(z)\,dz .
$$
右端在 $L\to\infty$ 时有有限正上下界，由刚得到的库仑收敛和非负位移测度（盒边界为零测集）。于是 $T^3v_T^2\asymp R^3v_R^2/L$，按先 $L$ 后取足够大 $j$ 的量词，常数与 $L$ 无关。由 (3) 同样有 $B_T\lesssim B_R/L$，故 $B_T\lesssim T^3v_T^2$。

任选固定非零非负光滑紧支窗 $f$，由[有限图反泡式][four]及格块比较，
$$
             -\kappa_4(M_T(f)/(T^3\sqrt{v_T}))
                         \gtrsim_f T^3 v_T^2/B_T\gtrsim_f1.
$$
乘上换算到 $X^{(L)}$ 的因子 $\sqrt{v_T/(Lv_R)}$ 再取极限，缺口保持。随 $L$ 再抽场律和矩的共同极限，紧性可用 $k(x)\le C/|x|$ 与 Wick，也可对 $T$ 作原格对角抽取。反射正性、Wick 及四点换源的每个配对上盖均封闭，见[谱稿末节](spectrum.md)。于是库仑极限四阶累积量必为零，矛盾。得到 (1) 第二式。这是 t13h [严格滑动上幂][upper]的亚临界选择版本，不预设原格的二次红外上界。

[field]: ../20261211-critical-magnetic-path/paper/field.tex
[four]: ../20261211-critical-magnetic-path/paper/fourth.tex
[upper]: ../20261211-tangent-uniqueness/rigidity/upper.md
