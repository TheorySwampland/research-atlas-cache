# 零角各阶的能量恒等式

Lacia。使用[逆权的共同角空间 (1)–(5)](degree.md)、02 [磁泛函的推进下界 (3)][gap]及各自候选输入。写 $y=\log P$，$\lambda_j=j+d$，$d=\tfrac12+\delta$，$0<\delta<1/4$。本页的 $v_j=a_{j,0}$ 是零质量方向在普通空间角零行的系数向量。各个次数可独立乘任意非零标量。$B=1-|D|^2\ge0$ 表推进速度的平方亏损。

## 有限角向量上的型

内积对第二槽线性。在 $v_j$ 有限线性张成上用[一阶式 (2)](degree.md)定义的 $\ell_i$，置
$$
 \begin{aligned}
   A(u,v)&=\sum_{i=1}^2\langle\ell_i u,\ell_i v\rangle
                                       +d(d-1)\langle u,v\rangle,\\
   C(u,v)&=\sum_{i=1}^2
         \big(\langle\ell_i u,D_i v\rangle-\langle D_i u,\ell_i v\rangle\big).
 \end{aligned}
$$
$A\ge\delta^2 I$，$C$ 为反厄米型。更一般地对实 $p$，
$$
    A+ip C+p^2(1-B)\ \succeq\ \delta^2 I .
                                                                    \tag{1}
$$
确实在真实空间取 $\chi_L(y)e^{ipy}v$，$\chi_L(y)=L^{-1/2}\chi(y/L)$，其中 $\chi$ 是二次范数一的实光滑紧窗。按 02 [推进下界][gap]的证明，对任意物理波的两轴推进导数平方和至少为范数平方的 $1/4$。这个下界逐条实际切线、逐正质量行使用，随后在逆权下积分。$\|\chi_L'\|\to0$，所以
$\sum_i\|\ell_i v+ip D_i v\|^2\ge\frac14\|v\|^2$，即得 (1)。不需取实频率零点的未定直积分纤维。

对有限线性张成内任意 $u$，有
$$
 \boxed{\quad
      A(u,v_j)+\lambda_j C(u,v_j)
          +\lambda_j^2 \langle u,Bv_j\rangle
                            =2\delta\lambda_j \langle u,v_j\rangle .
       \quad}                                                       \tag{2}
$$
证明只用一次角导数。先不乘任何阶乘。由[一阶式 (2)](degree.md)，
$(\ell_i+\lambda_jD_i)v_j$ 落在同一次数的普通角 $1,-1$ 两行。故可再用一次该式，得
$$
        \sum_i(\ell_i+\lambda_jD_i)^2v_j=j(j+1)v_j .
$$
例如第一轴贡献的两个回到零行的系数各为 $j(j+1)/4$，第二轴相同，角二行相消。$j=0$ 时首步已为零。把最左一份 $\ell_i$ 移槽，再展开其余各项，得
$$
   \sum_i\langle\ell_i u,\ell_i v_j\rangle+\lambda_j C(u,v_j)
           -\lambda_j^2\langle u,(1-B)v_j\rangle
                             =-j(j+1)\langle u,v_j\rangle .
$$
因 $j(j+1)=\lambda_j^2-2\delta\lambda_j+d(d-1)$，得 (2)。没有单独对 $D_i v_j$ 再施加无界推进生成元。

## 各阶同时计数

写 $G_{kj}=\langle v_k,v_j\rangle$，$B_{kj}=\langle v_k,B v_j\rangle$。在 (2) 取 $u=v_k$ 与互换次数后的共轭联立，
$$
 \boxed{\begin{aligned}
     A(v_k,v_j)
       &=\lambda_k\lambda_j\left(
             \frac{4\delta}{\lambda_k+\lambda_j} G_{kj}- B_{kj}\right),\\
     C(v_k,v_j)
       &=(\lambda_j-\lambda_k)\left(
             \frac{2\delta}{\lambda_k+\lambda_j} G_{kj}- B_{kj}\right).
 \end{aligned}}                                                     \tag{3}
$$
取任一有限复列 $t_j$，令
$$
       h(s)=\sum_j e^{-\lambda_j s} t_j v_j,\quad
       b(s)=\int_s^\infty h(t)\,dt,\qquad s\ge0 .
$$
于是任一 $s$ 有
$$
 \boxed{\qquad
       \|B^{1/2}h(s)\|^2+A(b(s),b(s))
                        =4\delta\int_s^\infty\|h(t)\|^2\,dt .
       \qquad}                                                      \tag{4}
$$
由 (1)，第二项至少 $\delta^2\|b(s)\|^2$。例如每个非零 $v_j$ 的归一速度满足
$$
      \frac{\langle v_j,Bv_j\rangle}{\|v_j\|^2}
          \le\frac{2\delta}{\lambda_j}
                  -\frac{\delta^2}{\lambda_j^2}.
$$
(4) 还控制系数有相消的组合。尤其在 $L^2(\mathbb R_+,ds;\mathcal N)$ 中取
$$
        \mathcal H_c=\overline{\operatorname{span}}
                \{e^{-\lambda_j s}v_j:\ j\ge0\}.
$$
它正是把 $C_{j,0}(1)$ 的闭张成换成 $s=-y$。在此空间，
$h\mapsto B^{1/2}h(0)$ 与 $h\mapsto\int_0^\infty h(t)dt$ 从有限和各延成有界映射，算子范数至多 $2\sqrt\delta$ 和 $2/\sqrt\delta$。未对任意 $h$ 假设逐点意义的端值或绝对可积。左平移保持这个空间，因而 $s>0$ 也有同样的连续延拓。

## 正交化后的两个预算

可以按任意次序选择不同的次数 $j$。对每个已选次数定义一枚普通单位角向量 $e_j$，使下列两个 Bessel 界同时成立。初始 $\Theta(z)=1$，$\Re z>0$。加入次数 $j$ 时，先定义
$$
      e_j=\frac{\Theta(\lambda_j)^* v_j}
                       {\|\Theta(\lambda_j)^* v_j\|},
          \qquad f_j=\Theta(0)e_j ,
$$
随后在右端添一因子，
$$
      \Theta(z)\ \longleftarrow\
        \Theta(z)\left(1-\frac{2\lambda_j}{z+\lambda_j}
                                      |e_j\rangle\langle e_j|\right).
$$
各个已用因子在新参数 $\lambda_j$ 均可逆，$\Theta(0)$ 是酉，故两向量均有定义。对每份普通角向量 $u$，
$$
 \boxed{\begin{aligned}
        \sum_j\lambda_j|\langle u,B^{1/2}e_j\rangle|^2
                   &\le 2\delta\|u\|^2,\\
        \sum_j\lambda_j^{-1}|\langle u,f_j\rangle|^2
                   &\le (2/\delta)\|u\|^2 .
 \end{aligned}}                                                     \tag{5}
$$
这里的 $e_j$ 必须在加入前由早先各项变换，未声称未正交化的 $v_j/\|v_j\|$ 满足同一求和式。

证明。对 $\mathcal H_c$ 作 Laplace 变换 $h\mapsto\widehat h(z)=\int_0^\infty e^{-zs}h(s)ds$。在右半平面 Hardy 空间用边界测度 $dp/(2\pi)$，这是酉。单项 $v_j/(z+\lambda_j)$ 与点求值 $u\mapsto\langle v_j,u(\lambda_j)\rangle$ 对偶。与已选各项正交的全空间恰为 $\Theta H^2$，可逐次验证。因子在 $e_j$ 方向只加一枚标量零点，在正交补为一，边界酉；除回该零点仍为 Hardy 函数。于是在已有正交补上，下一项的点求值向量归一后为
$$
           \widehat h_j(z)=\Theta(z)\frac{\sqrt{2\lambda_j}}{z+\lambda_j}
                                                              e_j ,
$$
这里取更新之前的 $\Theta$。从而 $h_j$ 是有限指数和、彼此正交且范数一。取 $z\to+\infty$ 时 $z\widehat h_j(z)$ 和 $z=0$，分别得
$$
        h_j(0)=\sqrt{2\lambda_j}\,e_j,\qquad
        \int_0^\infty h_j(s)ds=\sqrt{2/\lambda_j}\, f_j .
$$
把 (4) 后的两份算子作用于这组正交输入即证 (5)。

特别任一有限次数集 $J$ 都满足
$$
   \boxed{\qquad
       \dim\operatorname{span}\{v_j:j\in J\}
                       \ \ge\ \frac\delta2\sum_{j\in J}(j+d)^{-1}.
         \qquad}                                                    \tag{6}
$$
确实 $f_j$ 均落在这份有限张成内，取该空间的正交基对 (5) 第二行求和即可。还有
$$
         A(f_j,f_j)+\lambda_j^2\|B^{1/2}e_j\|^2
                      = 2\delta\lambda_j ,
$$
直接读出 (4)。由 (5) 及 $A\ge\delta^2$，任一枚固定的有限秩角投影都只能承担有限份额的倒次数总和。没有证明这些角向量在单磁列中的保留比例。

**范围。** (1)–(6) 保留实际切线、增广网、共同谱交、零质量方向及逆权等上游。该恒等式控制方向，所有 $v_j$ 的独立改单位均保持它。不能只靠它上盖最初的系数范数，仍需与固定规范的动量降阶或原磁点相接。

[gap]: ../../20261211-ising-c4-02-entropy/front/charge.md
