# 四维正测度在无穷远处各向同性

采用[四维势 (1)–(4)](potential.md)的候选前提。先给一般能量向量的结果，最后用 t13v [严格正损失 (3)–(6)][loss]处理单枚正高度磁点。仍写 $\Pi$ 为 $\mathcal E$ 上到物理梯度闭像 $\mathcal R$ 的正交投影，位置乘子为 $y_i$。

## 损失给出的尾系数

取 $u\in\mathcal V\cap\operatorname{Dom} H$，$w=H u$，$a=Du$。则 $\|H^{-1/2}w\|^2=\|a\|^2$。记
$$
 \begin{split}
   W_{ij}&=\Re\langle(I-\Pi)y_i a,(I-\Pi)y_j a\rangle ,
      \qquad W=W_{11}+W_{22},\\
   G(X)&=\langle w,N_{x,|z|}^{-1}w\rangle,\qquad
   U(X)=\int\frac{\|a(y)\|^2}{|x-y|^2+|z|^2}\,d^2y ,
                          \qquad X=(x,z)\in\mathbb R^4 .
 \end{split}
$$
$X$ 在这里是四维参数，磁场下标在本节省略。$\nu=\nu_w$ 表 $G$ 的正测度，$\lambda$ 表 $U$ 的正测度，即把 $\|a\|^2d^2y$ 放在 $z=0$。两者质量相同，$G\le U$。若 $S_R(Y)=Y/R$，有
$$
 \boxed{\begin{aligned}
   R^2(S_R)_*\nu&\ \longrightarrow\
                \frac{2W}{\pi^2|Y|^6}\,d^4Y
                   &&\text{在 }\mathbb R^4\setminus\{0\}
                                \text{ 上对连续紧支测试},\\
   \lim_{R\to\infty} R^2\nu\{|Y|>R\}&=2W .
 \end{aligned}}                                                     \tag{1}
$$
$W_{ij}$ 可有各向异性。正测度的首个尾系数只依赖其迹。

## 先在势上取极限

写 $d_R(y)=|R x-y|^2+R^2|z|^2$，$\Pi_R$ 为到 $\sqrt{d_R} D\mathcal V$ 的投影。由[势的变分式 (3)](potential.md)及 $\sqrt{d_R}\,a\in\operatorname{Ran}\Pi_R$，
$$
 \begin{aligned}
    R^4(U-G)(R X)
       &=\|(I-\Pi_R)F_R\|^2,\\
    F_R(y)&=\frac{2R x\cdot y-|y|^2}{|X|^2\sqrt{d_R(y)}}a(y).
 \end{aligned}                                                     \tag{2}
$$
固定 $z\ne0$ 时，$\Pi_R\to\Pi$ 强收敛。事实上 $\sqrt{d_R}D v/R\to |X|D v$ 对每个 $v\in\mathcal V$ 成立，由二次位置矩。另一方面 $R\ell/\sqrt{d_R}$ 与 $\operatorname{Ran}\Pi_R$ 正交，且对 $\ell\perp\mathcal R$ 强趋于 $\ell/|X|$，用 $|z|^{-1}$ 支配。两侧稠密逼近即得。又 $F_R$ 强趋于 $2(x\cdot y)a/|X|^3$，因 $|y|\le\sqrt{d_R}+R|x|$ 可用 $C_X |y|\|a(y)\|$ 支配。因此
$$
 \boxed{\qquad
       R^4(U-G)(R X)\ \longrightarrow\
                 4|X|^{-6}\sum_{i,j=1}^2 x_i W_{ij} x_j .
       \qquad}                                                     \tag{3}
$$

收敛在每个紧环带上也按四维一次范数成立，在单位球面上按角度一次范数成立。核对靠近 $z=0$ 的部分。对 $0<d_0\le |X|\le d_1$，先在 (2) 的 $F_R$ 仅保留 $|y|\le R d_0/2$。这一块直接由 $C|y|\|a(y)\|$ 支配，投影仍用未变的 $\Pi_R$。其余一块在每张固定半径球面的角度平均平方范数，至多为
$$
                  C\int_{|y|>R d_0/2}|y|^2\|a(y)\|^2\,d^2y=o(1).
$$
这是因为 $d_R^{-1}$ 的球平均为 $\max(R|X|,|y|)^{-2}$，而 (2) 分子平方至多为 $C |y|^2\max(R|X|,|y|)^2$。交叉项用 Cauchy。按半径再积分即得紧环带结论。

## 取 Laplace 算子

在穿孔空间的分布意义下，(3) 左边的四维 Laplace 算子等于 $4\pi^2 R^2(S_R)_*(\nu-\lambda)$。$\lambda$ 具有有限二次矩，故其这一项对紧支测试趋零。右边只需
$$
           \Delta_4(x_i x_j |X|^{-6})=2\delta_{ij}|X|^{-6}.
$$
由正性将光滑测试推广到连续紧支测试，得 (1) 第一行。

为处理无穷远，置
$$
          F(R)=\int_{|Y|>R}(1-R^2/|Y|^2)\,d\nu(Y).
$$
由球平均公式，$F(R)=\|a\|^2-R^2\operatorname{Avg}_{|\omega|=1}G(R\omega)$。若把 $G$ 换成 $U$，所得为 $o(R^{-2})$，因 $\lambda$ 的二次矩有限。再用 (3) 的角度平均和 $\operatorname{Avg}\omega_i\omega_j=\delta_{ij}/4$，
$$
                         R^2 F(R)\longrightarrow W .
$$
特别 $\nu\{|Y|>2R\}\le4 F(R)/3$ 给所需尾部一致控制。故可在第一行的极限中取 $\{|Y|>1\}$，因极限不给单位球面质量。积分恰为 $2W$。

## 次二次矩的严格比较

若 $a\ne0$，则对 $0<s<1$，
$$
 \boxed{\quad
   \int |Y|^{2s}\,d\nu(Y)>
                \int |y|^{2s}\|a(y)\|^2\,d^2y .
       \quad}                                                       \tag{4}
$$
两边有限由 (1) 和位置矩。对 $\nu$ 及 $\lambda$ 的球平均式各乘 $2s(s+1)R^{2s-1}$ 积分，利用
$$
      2s(s+1)\int_0^t R^{2s-1}(1-R^2/t^2)\,dR=t^{2s},
$$
两边之差等于
$$
          2s(s+1)\int_0^\infty
                R^{2s+1}\operatorname{Avg}_{|\omega|=1}
                           (U-G)(R\omega)\,dR .
$$
它非负，若为零，两个势作为局部可积函数相同，取四维 Laplace 算子即得 $\nu=\lambda$。由[边界零质量](potential.md)，只能是 $a=0$。改变位置原点后 (4) 同样成立，左侧距离中心改为任意 $(x,0)$。

## 正高度点的严格尾

恢复磁场下标 $X$。对 $u=u_t^0=E[X(0,t)\mid\xi]$ 及 $w=H u_t^0$，有
$$
 \boxed{\qquad
        W(u_t^0)\asymp t\,g_X(t)^2,\qquad t>0 ,
        \qquad}                                                     \tag{5}
$$
隐常数对切线一致。上盖按[二次权通量 (2)–(3)](../traceprobe/bracket.md)和[分离点壳][point]，在单位尺度 $\|u_1^0\|$ 和 $\|L_{|y|^2}u_1^0\|$ 一致有界，故 $\int |y|^2\|D u_1^0\|^2\,d^2y$ 有上盖。长度 $t$ 换元时 $W$ 乘 $t g_X(t)^2$，因为总梯度能量乘 $g_X(t)^2/t$，位置平方乘 $t^2$，梯度闭像与投影随单位酉搬运。

下盖用任一固定实光滑紧支概率窗 $f$。因 $\Pi$ 与水平平移交换，且 $(I-\Pi)D u=0$，平移位置增量中的常数项消失，故
$$
 W(P_t\xi(f))^{1/2}\le \|f\|_1 W(u_t^0)^{1/2}.
$$
这是对 $P_t\xi(f)=\int f(x)u_t^x\,d^2x$ 用三角不等式。按[严格正损失 (4)–(6)][loss]，左边的平方对充分小 $t$ 至少为 $c_f t^3g_X(t)^2$，因为误差的相对上盖为 $C_f/(\sqrt t\,g_X(t))\to0$，对切线一致。固定一枚这样的 $t_0$，在每条切线都给 $W(u_{t_0}^0)\ge c_f t_0^3g_X(t_0)^2$。切线族在放大 $t_0$ 下为满射，故单位尺度有统一下盖 $c_f t_0^2$。再任意换元即得 (5)。

(1) 与 (5) 给出真实点预测的非零各向同性尾。这在有尺度律的切线上同样成立，不能把正尾本身当作未伸缩协变的信号。

[loss]: ../../20261211-ising-kac-fold/generator/loss.md
[point]: ../../20261211-conformal-locality/local/point.md
