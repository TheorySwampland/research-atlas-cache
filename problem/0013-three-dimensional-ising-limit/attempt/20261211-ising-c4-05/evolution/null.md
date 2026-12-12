# 光面无质量区可删去固定倍宽的真面窄带

**ising-c4-05 子研究，Lacia 的条件证明。** 使用[穿孔投影与位置能量 (3)](commute.md)、[分带总量 (1)–(2)](packing.md)及其候选输入。在一条实际切线上工作，不预设尺度律。本页用“无质量”表示光面位置概率在一个横区为零，与物理静质量无关。

## 结论

光面坐标及 $B_t$ 取[大推进 (1)–(2)](../boost/limit.md)的约定。记 $b$ 为正纵动量，$\lambda$ 为包含中心位置的光面交换概率，$b_I=b\lambda(I)$。在真空上 $b_I=0$。取固定有界开区间 $I$，$L>0$，$x_t$ 为任意实数列，置
$$
       T_t=(x_t-Lt,x_t+Lt)\times I,\qquad
       \Pi_{T_t}u=E[u\mid\xi_{T_t^c}] .
$$
则对任意实际面向量 $\psi$，
$$
 \boxed{\quad
       b_I\psi=0
       \quad\Longrightarrow\quad
       \|(1-\Pi_{T_t}) B_t^*\psi\|\longrightarrow0 .
       \quad}                                                       \tag{1}
$$
因此对每个固定 $\psi$，消失对纵向平移 $x_t$ 一致。无需假定 $\psi$ 有正质量或紧能带。

还有谱上界。对 $B<\infty$ 及任何 Borel 集 $S\subset[0,B]$，若 $\psi$ 的联合谱落在 $b\le B,b_I\in S$，则
$$
 \boxed{\quad
    \limsup_{t\downarrow0}\|(1-\Pi_{T_t}) B_t^*\psi\|^2
          \le C\,\big(e^{\sqrt2 C_0 L B}-1\big)
                \min\{1,L |S|\}\,\|\psi\|^2 .
       \quad}                                                       \tag{2}
$$
$|S|$ 是一维 Lebesgue 测度，$C_0$ 来自[分带总量 (1)](packing.md)，可增大。上盖中的 $L$ 先固定。若 $x_t$ 发散，分离配对 (3) 的常数只需与横区保持正间隔，故同样适用。

## 横区外的光向动量

取 $B_t\Pi_{T_t}B_t^*$ 的任一弱聚点 $Q$。对每个支在 $\mathbb R\setminus\bar I$ 的光滑紧支 $g$，选 $\chi(0)=1$ 的光滑紧支纵窗，$c(x,y)=\chi(x)g(y)$。按[穿孔交换 (3)](commute.md)，$Q$ 与 $b\int g\,d\lambda$ 谱交换。用递增的光滑截断趋于 $\mathbf 1_{\mathbb R\setminus\bar I}$，对指数酉按共同谱支配收敛，得
$$
                  [Q,e^{is(b-b_I)}]=0,\qquad s\in\mathbb R .        \tag{3}
$$
此处删去两个端点有理由。对每个固定横点 $r$，$\lambda(\{r\})=0$ 按 Hilbert 空间中的乘子意义成立。确实光面直积分可在 $Y=i\partial_k$ 的位置表中写成 $\lambda(dy)=\mu(d(y-Y))$，内部概率 $\mu$ 与 Lebesgue 位置变量 $Y$ 分开，见[光面剖面 (1)](../../20261211-ising-c4-02-entropy/balance/ward.md)。在任一简单张量上积分，$Y$ 的连续底测度给固定一点零质量，再用稠密性。这里没有排除单个随机概率有位置随样本而变的原子。

## 以许多平移读取同一个投影

令 $h=2L$，取原面沿 $x$ 位移 $\sqrt2 t h j$ 的酉 $S_{t,j}$，$j\in\mathbb Z$。按[推进坐标](../boost/limit.md)，
$$
                 B_t S_{t,j} B_t^*
                       =\exp\{\mathrm i h j(b-t^2 a)\}
                          \ \longrightarrow\ e^{\mathrm i h j b}
$$
强收敛，若选反向平移则把 $j$ 换为 $-j$。投影 $S_{t,j}^*\Pi_{T_t}S_{t,j}$ 给出相应移动后的窄带外资料，任意两条带互不交。先假设 $\psi$ 在 $b\le B$ 上。取任意有限 $j$ 集，用[分带总量 (2)](packing.md)含 $b$ 截断的版本。沿给出 $Q$ 的子列取极限，再令有限集增大，得
$$
    \sum_{j\in\mathbb Z}
       \|(1-Q)^{1/2}e^{\mathrm i h j b}\psi\|^2
             \le C\big(e^{\sqrt2 C_0 L B}-1\big)\|\psi\|^2 .
                                                                    \tag{4}
$$
特别不需要将纵向平移在所有 $j$ 上作一致逼近。由 (3) 及 $b-b_I$ 与 $b_I$ 的强交换，可将 (4) 中每个 $b$ 改成 $b_I$。若 $b_I\psi=0$，左边各项相同，只能全为零。即 $Q\psi=\psi$。所有弱聚点均如此，原投影的误差平方就是一减投影的二次读数，故强误差趋零。任意 $\psi$ 先用 $b$ 截断，因其与 $b_I$ 强交换且投影为收缩，得到 (1)。

## 谱宽

将
$$
              v_j=(1-Q)^{1/2}e^{\mathrm i h j b_I}\psi
$$
看作二次可和向量列。它的圆周 Fourier 函数支在 $hS$ 对 $2\pi$ 取模所得的集合上，取圆周相位使指数符号一致。对任意固定二次测试 $z$，标量列 $\langle z,v_j\rangle$ 是有限复测度的 Fourier 系数，该测度为
$$
        D\longmapsto
          \langle (1-Q)^{1/2}z,\mathbf1_{\{h b_I\bmod 2\pi\in D\}}\psi\rangle.
$$
由系数唯一性，前述 Fourier 函数与 $z$ 配对就是该测度相对归一圆周长的二次密度，因而断言对任意 Borel $S$ 成立，无须改用闭包。$S$ 有界，仅需有限次切开和取模。用可数稠密测试，向量值也有此支撑。由 Cauchy 及 Parseval，
$$
     \|v_0\|^2
        \le \min\{1,h|S|/(2\pi)\}\sum_{j\in\mathbb Z}\|v_j\|^2 .
$$
代入 (4) 即证 (2)，每个弱聚点的上盖相同。

**结论边界。** 与[固定矩形的投影上盖](commute.md#结论)合看，光面在 $I$ 内有正质量的波，删去一个包含中心线的固定开矩形后，其带外预测在大推进下趋零。光面在 $I$ 内无质量的波，如今可以删去任意固定倍 $t$ 宽的窄带而不变。两条结果的宽度次序不同。还未把它们合成同一族投影的强极限，亦未得到[双带判据 (1)–(2)](rectangle.md)要求的精确幂次。
