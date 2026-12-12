# 保留纵动量标记的单磁点降频

ising-02，Lacia。固定[纵核零壳](shift.md)的实际切线、光向坐标及候选输入。使用 07 [单点降频 (2)–(5)][point]的两端窄窗方法和 t16w [磁点共轭 (1)–(5)][field]。本页直接在**原来的**零面响应上作单点检验，允许附加纵动量的尖锐标记。没有把这个结论自动转成纵核零壳上的磁点公式。

## 源与两层能量

取 $h_j=2^{-j}$，$j\ge2$，源 $x$ 在固定物理能带，$b$ 在正紧段。目标中 $X_j=\mathcal W_{h_j}x$，$a,b,k$ 是目标动量。取光滑非负 $\chi$，在 $[-1,1]$ 恒一，支在 $[-2,2]$，沿两半轴单调。固定 $L>0$，
$$
       R_j=j^L,\qquad B_j=H_{\chi(\cdot/R_j)},\qquad
       W_j=h_j^{-1/2} H_g X_j,\quad g\in\mathcal S(\mathbb R).
$$
取 $\rho$ 为 Schwartz，$\rho_\epsilon(s)=\epsilon^{-1}\rho(s/\epsilon)$，$c_1/j\le\epsilon_j\le c_2/j$，$c_1,c_2>0$ 固定。这里 $s$ 仍是一个独立变量。给定 $c,\gamma>0$ 和 $0<\gamma\le U$，令 $F$ 为实光滑紧支，支在 $[U+4c,\infty)$，定义
$$
             w_j(s)=\rho_{\epsilon_j}(s-b) F(B_j) W_j .
$$
取目标输出带 $E_{H'}$ 固定。零面磁场测试 $f(v,y)$ 光滑，在 $y$ 紧支，$v$ 上 Schwartz，光向转移 $\Delta b=b_{\rm out}-b_{\rm in}$ 限在 $[-U,-\gamma]$，写 $\Phi_0(f)$ 为其磁点型积分。则沿只依赖源的一个子列，
$$
 \boxed{\qquad
       \int\|E_{H'}\Phi_0(f) w_j(s)\|^2ds\longrightarrow0 .
       \qquad}                                                      \tag{1}
$$
符号按[零面共轭][field]。允许可数固定测试同时取子列。结论中 $F$ 规定了**降频后仍有正的局部余额**。未含耗尽这一余额的转移。

## 对数尺度的一枚可和事件

固定 $A>1/(2-2\beta)$，其中 $1/2<\beta<3/4$ 是磁点幂。令 $\delta_j$ 为 $j^{-A}$ 附近的二幂数，$0<\delta_j\le1$。取充分小的绝对数 $c_*$ 和充分大的 $C_*$，对源内部概率 $\rho_\omega$ 记
$$
 \begin{aligned}
        e_j={}&\int \frac{db}b\,d\sigma(\omega)\,
                      \sup_Y\|x(b,Y,\omega)\|^2\\
         &\quad\cdot(\rho_\omega\otimes\rho_\omega)
           \{c_* h_j\delta_j\le |x_1-x_2|\le C_* h_j R_j\}.
 \end{aligned}
$$
横位置的上确界权可积，由横动量带限。任一非零距离落入第 $j$ 个区间时，其负二进对数与 $j$ 之差至多 $C\log j$。故
$$
          \sum_{j\ge2} e_j/\log j<\infty,\qquad
          \liminf_{j\to\infty}j e_j=0 .                            \tag{2}
$$
前式用每个距离的加权重叠次数一致有界，后式用 $\sum 1/(j\log j)=\infty$。沿 $j e_j\to0$ 取子列。对可数测试可用固定 $x$、固定 $A,L,c_*,C_*$ 以及其共同光向带的上盖。若同时改变这批参数，可将有限项的 $e_j$ 相加，逐个有限表用 (2)，再取对角子列。

## 二幂窗

在 $f$ 的每个横坐标 $y$ 处记
$$
                 H_d=H_{\chi((\cdot-y)/d)} .
$$
以下 $j$ 取足够大，$|y|+4<R_j$，故 $B_j\ge H_d$ 对 $d\le1$。$\Phi_y$ 记只沿 $v$ 作测试后的磁点。由共轭，$\operatorname{ad}_{H_d}$、$\operatorname{ad}_{B_j}$ 在这一点型上都给同一 $\operatorname{ad}_b$。特别，$B_j-H_d$ 可在两槽互换。所有有界光向带上的光滑函数演算也能这样使用。具体先用 Fourier 紧段求和，在共同图上以相位的至多一次图增长延拓，见[正转移稿 (2)–(4)](selection.md#双槽中遗留的窄窗因子)。

设 $\theta$ 为实光滑阶跃，低于 $c$ 为零，高于 $2c$ 为一。在第一槽分解恒等为
$$
       \theta(H_{\delta_j})
       +\sum_{\substack{d=2\delta_j,4\delta_j,\ldots,1}}
                       \big(\theta(H_d)-\theta(H_{d/2})\big)
       +(1-\theta(H_1)).
$$
光滑函数可在共同有界带乘紧支截断。因第二槽有 $B_j\ge U+4c$ 而降频至多 $U$，第一槽只需 $B_j\ge4c$。在每份中均可于第二槽加入 $\zeta(H_{d/8})$，$\zeta$ 取实光滑、低于 $\gamma/2$ 为零、高于 $\gamma$ 为一，因为 $H_{d/8}$ 非负且降频至少为 $\gamma$。首末项用 $d=\delta_j,1$。

对中间各项，第一槽另有 $H_{d/2}\le2c$，故 $B_j-H_{d/2}\ge2c$。将这一个差的光滑筛选移到第二槽，得到第二槽的附加乘子
$$
                P_d=\zeta(H_{d/8})\,\theta(B_j-H_{d/2}).
$$
末项改用 $\zeta(H_{1/8})\,\theta(B_j-H_1)$。首项只用 $\zeta(H_{\delta_j/8})$。以上谱隙使用可直接以任意小的松弛实施，避免使用锐投影保图。例如在两槽乘光滑间隔函数，若两支撑的差与 $v$ 转移不交，则配对为零，由共轭的 Fourier 测试和紧带多项式逼近即可。

## 图和概率一起估计

记 $\eta$ 为任意 $E_{H'}$ 单位向量，$\eta_d$ 为第一槽相应一项。由[单点稿 (5)][point]的二重对易子证明及带上光滑函数演算，
$$
                \|\eta_d\|+d\|\sqrt a\,\eta_d\|\le C\sqrt d .        \tag{3}
$$
首项与中间项用 $\theta(0)=0$。末项 $d=1$ 直接用相位保图。对第二槽有
$$
 \begin{aligned}
    \int_{\operatorname{supp}_y f}
       \left(\|P_d F(B_j) W_j\|^2
                       + d^2\|\sqrt a\,P_d F(B_j) W_j\|^2\right)dy
          &\le C d \,a_{j,d},\\
   a_{j,\delta_j}&=1,\qquad
   a_{j,d}=e_j+h_j^2\quad\text{其余各项}.
 \end{aligned}                                                       \tag{4}
$$
末项与 $d=1$ 的中间项分开读取。

说明 (4)。取 $p$ 为目标真实横位置概率。写 $B_j=b p(\chi(\cdot/R_j))$ 等。令 $J_y=P_d F(B_j)H_g$，使用[剖面图的链法则](graph.md#去掉精确同点的谱量)。对 $b$ 正紧带，$|J_y|^2$ 以及 $d^2$ 乘其二重对易子的绝对值，均至多
$$
       C\,\mathbf1_{\mathcal E_d(y)}
                 \int (|g(z)|^2+|g'(z)|^2)\,p(dz).                  \tag{5}
$$
事件 $\mathcal E_d$ 为 $H_{d/8}\ge\gamma/2$，在非首项还须有 $B_j-H_{d/2}\ge c$，末项把 $d/2$ 换成一。确实每份至少含有一个 $\zeta$ 或其导数，以及非首项的 $\theta$ 或其导数。所有剖面导数至多 $C/d$，$g$ 的导数项单独保留。复 $g$ 可分实虚。

对固定概率，事件的第一项要求距 $y$ 不超过 $d/4$ 的质量有正下界，故 $y$ 的可行长度至多 $Cd$。在非首项，另一份质量有正下界，距离 $y$ 至少 $d/2$，并且留在 $2R_j$ 内。因此二次独立抽样落在间距 $[d/4,C R_j]$ 的概率有正下界。把目标 $p$ 换成源的坐标，差距乘 $h_j$，真实平移 $Y$ 抵消。对源的 $Y$ 积分，(5) 中的最后一项费用至多 $h_j(\|g\|_2^2+\|g'\|_2^2)$ 乘 $x$ 的横位置上确界平方。故 (5) 对 $Y,y$ 积分后，首项只付 $C h_jd$，非首项付 $C h_jd e_j$。

为完整核对图等式中的右端，还要估 $d^2 h_j^{-1}\Re\langle aX_j, |J_y|^2 X_j\rangle$。$aX_j=h_j^2\mathcal W_{h_j}(a_{\rm old}x)$，$a_{\rm old}x$ 仍在共同物理能带。用两槽横位置上确界及上述长度积分，不用 $e_j$ 的增益就有 $C d h_j^2$。这证 (4)。纵标记 $\rho_{\epsilon_j}(s-b)$ 与 $a$ 强交换，故在 (4) 加入它并对 $s$ 积分只多 $\|\rho\|_2^2/\epsilon_j$。

## 合并

在 $\sqrt a\le1/d$ 合为一带，以上用二幂段。按[单点降频稿末段][point]，在两槽的 (3)、(4) 范数之间磁点代价为 $C d^{-\beta}$。对 $v$ 用测试的一次范数，对 $y$ 用 Cauchy–Schwarz。所有频带截断都可在半阶图上解除。于是
$$
       \|E_{H'}\Phi_0(f)w_j\|_{L^2_s}
          \le C\sqrt j\big(\delta_j^{1-\beta}
                                   +\sqrt{e_j}+h_j\big).
$$
用了 $\sum_{d\le1}d^{1-\beta}\le C$ 的二幂和。沿 (2) 的子列右边趋零，给 (1)。

**限制。** (1) 在零面 $u=0$ 及未经 $a$ 截断的输入上成立。把输入换成[纵核零壳](shift.md)的动量壳表达式，仍须核对沿 $s=b$ 的限制与未截断高 $a$ 部分，不能仅用普通二次空间的近似。横窗若为 Schwartz，可先按 $|y|\le R_j/2$ 使用相同证明，(4) 中的横积分以可积快降权替换紧支长度的 Cauchy–Schwarz，剩余部分以任意逆幂的横尾和半阶图支付。

[point]: ../../20261211-ising-c4-07-radial-comparison/massless/point.md
[field]: ../../20261211-conformal-locality/shellflux/point.md
