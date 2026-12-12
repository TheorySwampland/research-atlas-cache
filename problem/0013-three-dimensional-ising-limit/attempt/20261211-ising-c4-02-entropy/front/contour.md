# 极点系数的闭曲线检验

Lacia，`ising-02`。三维最近邻、单位耦合、精确临界、零场、无限体积自由态。固定非空紧伸缩不变集 $K$ 上的一份[磁权概率 (1)](../weight.md) $\pi$，$d=1/2+\delta,\ 0<\delta<1/4$。在增广网使用[参考磁波 (2)–(6)](../scalar.md)、[长度乘子 (1)](../loss/symbol.md)、[全尺度系数 (1)–(3)](coefficient.md)、[红外中心 (1)](boundary.md)及各自的候选前提。另用 t16w [无零长度 (1)](../../20261211-conformal-locality/midpoint/exclude.md)、06 [位置零集 (2)](../../20261211-c4-06-exterior-response/scalar/atom.md)。动机是 06 [严格异点 (1)–(3)](../../20261211-c4-06-exterior-response/invariant/annulus.md)与 t16w [红外测试 (2)–(4)](../../20261211-conformal-locality/light/residue.md)。本页允许负高度的长度乘子在目标点或更早处有奇点，不要求短长度分布的临界上盖。

## 结论

写 $A_q=\mu(\cos(qx))$，$x$ 为内部位置，$\Lambda^2=\mu(x^2)$。在磁权直积分中
$$
   V_j=J[(1+m^2)^{-j}],\qquad C_j=(1-A_1)V_j,\qquad
                   h_j(X)=1-c_j(X),\qquad j\ge1 ,
$$
$m$ 是输入磁质量。这是本端的阶数，07 [纪录 (1)–(8)](../../20261211-ising-c4-07-radial-comparison/pole/record.md)用 $j-1$。取共同余幂 $\eta>0$，可小于单镜余幂、$1/20$ 及 $\delta/2$。这是用 07 该稿 (5) 后选择的共同指数，每个固定阶的常数可任意增长。记 $\mathfrak m(z)$ 为上半平面的长度乘子，$\mathfrak m^\sharp(z)=\mathfrak m(\bar z)^*$ 在下半平面，星号把向量变成线性泛函。

若以下解析条件成立，则对**每个充分大的整数 $j$**，
$$
                  \boxed{\qquad h_j|_{\operatorname{supp}\pi}
                                  \ \not\equiv\ 0 .\qquad}         \tag{1}
$$

* 在 $0<\Im z<\delta+\eta$ 内有一条分段光滑简单闭曲线 $\Gamma$，以正向包围 $i\delta$。$\mathfrak m^\sharp$ 可从下半平面穿过一个实开段，沿该条带内的路径延拓到 $\Gamma$ 并沿曲线走一圈。在所用路径和曲线上按角空间的有界线性泛函作局部全纯延拓即可，允许绕行分支点。不要求在曲线内部延拓。

特别在 $\mathfrak m^\sharp$ 沿虚轴从实边附近亚纯延至 $i\delta$ 的情形，允许区间上有极点。还有
$$
 \boxed{\quad
     \lim_{j\to\infty}\lim_{\epsilon\downarrow0}
                 \epsilon\int_{-\infty}^0 e^{\epsilon u}
                       \int h_j(\sigma_u Y)d\omega(Y)\,du=1 .
           \quad}                                                   \tag{2}
$$
$\omega$ 由[红外中心 (1)](boundary.md)确定，一般不以 $\pi$ 代替。式 (2) 先沿从下到上的这份亚纯延拓取内极限，再送阶数。没有得到固定阶上逐切线的一致符号。

## 先投回参考长度

记 $c_\delta=(2\pi\Gamma(2\delta))^{-1}$。取共同磁嵌入 $J:L^2(c_\delta m^{2\delta-1}dm)\to\mathcal K$，$J f=(J_X f)_X$，$\mathcal K$ 为内部直积分。令 $U f=\sqrt{c_\delta}\,m^{\delta-1/2}f$，$\mathcal B$ 是[参考长度 (3)](../scalar.md#参考磁波)的酉。$L=JU^{-1}\mathcal B^*$ 是等距，参考长度 $R$ 与真实长度 $\Lambda$ 的波分别乘 $R^{1/2},\Lambda^{1/2}$ 搬到对数轴。真实长度的角重数空间记为 $\mathcal N$，可用[角联络 (3) 前](../../20261211-ising-c4-03-even-channel/support/parabola.md#平面波与型域)的全空间。由无零长度，$L$ 的边值乘子 $\mathfrak m(t)$ 几乎处处为单位向量。

设 $f_j=J^* C_j$，$\phi_j(u)=\int h_j(\sigma_uY)d\omega(Y)$。在对数质量 $u=\log m$ 上，
$$
 \begin{aligned}
     a_j(u)&=\sqrt{c_\delta}\,e^{\delta u} f_j(e^u),\\
     \int_{-\infty}^0 e^{-2su}
           |a_j(u)-\sqrt{c_\delta}\,e^{\delta u}\phi_j(u)|^2du
       &<\infty\qquad(0<s<\delta+\eta).
 \end{aligned}                                                      \tag{3}
$$
事实上在 $M\le l\le1$ 的全部输出带内，$C_j-h_j(X)V_j$ 范数至多 $C_j' m_X(l)l^\eta$，其中 $m_X(l)^2=K_X(1/l)/l$。平方对 $\pi$ 积分用 $\int m_X(l)^2 d\pi=l^{2\delta}$。投回共同磁腿，$h_j(X)V_j$ 正给出 $\phi_j(u)(1+e^{2u})^{-j}$，由联合测度换元，低端可再以一代最后因子。分带求和即证。高端有 $e^u a_j\in L^2(u>0)$，因为 $V_j$ 在质量一阶图中，$A_1$ 保图，$J$ 交织质量。

写 $\widehat v(z)=\int_{\mathbb R}e^{-izy}v(y)dy$，对数长度变量为 $y$。令 $D_j(z)=\widehat{L^* C_j}(z)$。在实轴上有
$$
 \begin{aligned}
  D_j(z)&=b_\delta(z)\int_{\mathbb R} e^{izu}a_j(u)du
          =\mathfrak m^\sharp(z)\,\widehat C_j(z),\\
  b_\delta(z)&=2^{-iz}
       \frac{\Gamma((\delta-iz)/2)}{\Gamma((\delta+iz)/2)} .
 \end{aligned}                                                      \tag{4}
$$
首式由 $\mathcal B$ 的 Gaussian 公式直接计算，实轴相位模一，Gaussian 张成稠密，故对全部平方可积波成立。末一个向量 Fourier 变换使用真实长度。它在 $\Im z>-2$ 全纯。低端用 $0\le1-A_1\le\Lambda^2/2$，高端用 $V_j$ 的任意阶长度图，由预解式余弦分片或热表示。对数轴上固定指数的严格余量以 Cauchy 给绝对积分。

由于 (3)，首表达式在 $-\eta<\Im z<\delta$ 全纯，与第二表达式在 $-\eta<\Im z<0$ 相等。后一个结论可用实边值唯一性，因为双方在小闭下带内有界，且实边几乎处处相同。若 $h_j$ 在支撑上为零，$\phi_j$ 几乎处处为零，由 (3) 这个全纯带可开到 $\delta+\eta$，此时
$$
                       D_j(i\delta)=0 .                             \tag{5}
$$
关键是 $b_\delta$ 在该点为简单零点。一般情形沿 $z=i(\delta-\epsilon)$ 趋近时有
$$
 D_j(z)=a_\delta\,\epsilon
        \int_{-\infty}^0 e^{\epsilon u}\phi_j(u)\,du+O_j(\epsilon),
 \qquad       a_\delta=2^{\delta-1}\sqrt{c_\delta}\,\Gamma(\delta)>0 ,
                                                                    \tag{6}
$$
由 $b_\delta(z)=2^{\delta-1}\Gamma(\delta)\epsilon+O(\epsilon^2)$、高端和 (3) 的余量即得。

## 大阶数时真实长度上的强极限

设 $v_\infty=J[e^{-m^2}]$，其参考对数长度 Fourier 变换是
$$
             U_\infty(z)=2^{-1-iz}\sqrt{c_\delta}\,
                               \Gamma((\delta-iz)/2).
$$
特别 $U_\infty(i\delta)=a_\delta$。在 $0<\Im z<\delta+\eta$ 的每个紧集上一致有
$$
      \boxed{\quad
            j^{(\delta+iz)/2}\widehat C_j(z)
                    \ \longrightarrow\ \mathfrak m(z)U_\infty(z)
                          \quad\text{于 }\mathcal N.
           \quad}                                                   \tag{7}
$$
这里经过了尺度变换，因而不对 (3) 的常数提任何阶数要求。

具体令 $v_j=J[(1+m^2/j)^{-j}]$。按[参考长度支撑 (6)](../scalar.md#支撑)，$V_j$ 是 $v_j$ 经尺度 $\sqrt j$ 放大长度后乘 $j^{-\delta/2}$，于是 (7) 左侧恰为 $(1-A_{\sqrt j})v_j$ 在真实对数长度的 Fourier 变换。$v_j\to v_\infty$ 在普通范数及任意固定正阶长度图成立。普通范数用 $(1+m^2/j)^{-j}\le(1+m^2)^{-1}$，高阶上盖可用
$$
        \|\Lambda^a L f\|\le\|R^a f\|\qquad(a>0)
$$
和参考 Gaussian 公式。确实令 $T$ 为形状参数 $j$、率 $j$ 的 Gamma 变量，则 $v_j=E[J e^{-Tm^2}]$，参考 $R^a$ 图的范数至多 $C_a E[T^{(a-\delta)/2}]$，一致有界，插值即得所要图收敛。令 $y=\log\Lambda$，该收敛蕴含在检验的每个紧集上一致的带权 $L^1(dy)$ 收敛，低端以 $\Im z>0$ 支付。乘 $A_{\sqrt j}$ 的算子范数至多一且与长度对易，故只须处理 $A_{\sqrt j}v_\infty$。

单位长度上的位置概率写成 $p(dv)$，其中 $v=x/\Lambda$。它在 $\mathcal N$ 上与 $y$ 无关，因为它与长度谱及几何伸缩都对易。由 06 位置零集及无零长度，$p(\{0\})=0$。对每份简单张量 $\mathbf1_I(y)u$，$I$ 为有界区间、$u\in\mathcal N$，先积 $y$ 得
$$
          \int p(dv)\,u\int_I e^{-izy}\cos(\sqrt j e^y v)\,dy .
$$
对 $v\ne0$，内积分用 $e^y$ 换元趋零，且在 $z$ 紧集有共同上盖。由正算子值概率的 Cauchy 不等式，范数平方至多是内积分模平方对 $\langle u,p(dv)u\rangle$ 的积分，故强趋零。用关于 $z$ 的等度连续性和有限张量逼近，得到所需的局部一致收敛。未假设每份条件位置概率都没有原子。最后 $\widehat v_\infty=\mathfrak m U_\infty$ 在上半平面成立，可按[纵向调制 (7) 后](../ray/beat.md#磁质量的共同-mellin-压缩)作移线，也可取实边值后用小局部条带的唯一性。

## 只沿曲线配对

在穿过实轴处，$\mathfrak m^\sharp(z)\mathfrak m(z)=1$，因为实边几乎处处有此式，延拓的一侧在实开段有界，另一侧为上半平面解析收缩。局部由边界唯一性，再沿所选路径继续，整条 $\Gamma$ 上都保持一。按 (7)，
$$
       j^{(\delta+iz)/2}\mathfrak m^\sharp(z)\widehat C_j(z)
                   \ \longrightarrow\ U_\infty(z)
                        \qquad(z\in\Gamma)
$$
一致成立。只需沿一圈路径取有限个局部延拓，总范数有界。若有无穷多个 $j$ 在支撑上 $h_j\equiv0$，这些 $j$ 的左边沿曲线恰是整片全纯的 $j^{(\delta+iz)/2}D_j(z)$。以 $1/(2\pi i(z-i\delta))$ 积分，由 (5) 每项为零，极限却为 $a_\delta>0$。证 (1)。若以 $\phi_j=0$ 几乎处处代替 $h_j\equiv0$，矛盾相同。

在亚纯条件下，沿虚轴延拓 $\mathfrak m^\sharp\widehat C_j$。目标高度以下已有 (4)，所以中间的极点可去。目标点附近至多为极点，而 (6) 有界，此点也可去。因此每个 $j$ 的 Abel 极限都存在，等于 $D_j(i\delta)/a_\delta$。取有统一亚纯邻域的充分小圆周，上述一致收敛和 Cauchy 公式给 (2)。不需对 $j$ 一致交换两个极限。

## 可检验的角算子条件

用 03 [角铅笔 (3)](../../20261211-ising-c4-03-even-channel/support/parabola.md)的另一个候选输入，写 $\nu=1-\delta$，$P(w)=A+2wC+w^2 I:\mathcal V_A\to\mathcal V_A^*$。在上半平面有
$$
       P(z+i)\mathfrak m(z)
             =((z+i)^2+\nu^2)\mathfrak m(z+2i).
$$
因此若 $P(w)$ 在围绕 $w=i[\nu,1]$ 的某开邻域有亚纯逆，取 $z=w-i$，右端的向量在该段附近全纯，(2) 的条件即成立。只需逆在这条右端上的延拓，不必有全空间亚纯逆。若仅在绕行路径及包围 $i\nu$ 的曲线上能以有界逆恢复该向量，用 (1) 即可。反面说，若在所取磁权支撑上 $h_j$ 对无穷多个 $j$ 恒零，则连这样的绕行也须受阻。这里未证明一般角型一定有这种解析性，不把实参数上的 $P(t)\ge0$ 换成非实参数处的可逆性。

版本采用本端系数 `63058a65f898`、中心 `d902b4c7a9bd`、07 纪录 `032579adb6d7`、03 角铅笔 `97c6d86fd92b`、t16w 无零长度 `186bbba2c5f5`、06 位置零集 `8d2b5f2ea8f7`。仍未在无附加条件下排除全部系数为一，或证明完整 C。
