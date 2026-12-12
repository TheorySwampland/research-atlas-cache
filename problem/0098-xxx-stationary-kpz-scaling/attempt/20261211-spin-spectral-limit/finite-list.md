# 固定正标签列表的空间一致性

端名 `atlas-98`，Lacia，2026-12-11。本次纸面推导。这里证明固定数目的大自旋标签不但有联合动量包极限，其空间谱在零动量附近还允许除以物理动量的平方后连续取极限。本文不在列表长度上要求一致常数。

## 定理

取固定个标签 $A_i=(a_i,\lambda_i)$，$a_i/\sqrt N\to\alpha_i>0$，$\lambda_i/\sqrt N\to\beta_i$。假设任意两个极限标签相同的槽在每个 $N$ 也完全同标。记联合酉变换为 $U_i$，其固定标签球面极限为 $Z_i$。$\|\cdot\|_k$ 是空间平移纤维范数，$q=2S_0^z$。设 $f_N$ 是这些圆周变量的光滑函数，$f_N(1,\ldots,1)=0$，在 $C^1$ 中趋于 $f$。则
\[
 \boxed{\displaystyle
 G_N(p)=\frac{\|f_N(U)q\|_{p/N}^2}{p^2}
 \quad\longrightarrow\quad
 G(p)=\frac{\mathbb E_{\mathfrak m}(|f(Z)|^2\mid p_0=p)}{p^2}}
 \tag{1}
\]
在任意有界 $p$ 区间上一致成立。两侧均取唯一的连续版本，包含 $p=0$。先对多项式证明，此时左侧还有 $p=0$ 邻域一致的解析延拓。一般光滑函数的结论不涉及解析性。

## 有界角导数的切口矩阵

在固定 $n$ 槽切口 $\iota$ 中写出 $\boldsymbol A_i$ 的生成元。记
\[
 \mathcal E(X)=\sum_{i=1}^n\sum_{\gamma=1}^3
        \|[A_i^\gamma,X]\|_2^2.
\]
它等于各槽共轭秩 $r_i$ 下的 $r_i(r_i+1)$ 加权平方范数之和。允许 $X$ 带有旁观矩阵因子，均用归一迹。记 $b=\sqrt N$。常数只依赖固定列表及其极限标签。先证明，若 $\|X\|_2^2+\mathcal E(X)\le C_0$，则
\[
 \boxed{\displaystyle
 \|\iota X-\mathbb E_{[0,l-1]}\iota X\|_2
 \le C\sqrt{C_0}\,e^{-c l/N} .}
 \tag{2}
\]
这里 $X$ 本身取为不带旁观者，迭代中保留已有物理站作为旁观者。切口在零。

将一列辅助矩阵向右送过一个新物理站。一步的等距映射为
\[
 \Phi X=V^\dagger(I\otimes X)V,\qquad
 V=V_n\cdots V_1,\qquad
 V_j=\frac{1/2+i\lambda_j+\boldsymbol\sigma\cdot\boldsymbol A_j}
            {\sqrt{a_j^2+\lambda_j^2}} .
\]
有
\[
 \mathcal E(\Phi X)\le(1+C/N)\mathcal E(X).
 \tag{3}
\]
为证此式，移出共同共轭，需要估 $[V A_j^\gamma V^\dagger,I\otimes X]$。由单门总自旋守恒，$V_j A_j^\gamma V_j^\dagger-A_j^\gamma$ 是 $\sigma^\gamma/2-V_j(\sigma^\gamma/2)V_j^\dagger$。在物理 Pauli 基展开，三个非标量系数是 $\boldsymbol A_j/b$ 的次数至多二的多项式，系数有界。标量系数是 $O(b^{-1})$ 乘同类多项式，因 $\operatorname{tr}_{\rm phys}(V_j\sigma^\gamma V_j^\dagger)=2A_j^\gamma/(a_j^2+\lambda_j^2)$。其余门逐个作用在物理 Pauli 部分时，此结构保留，使用的旧系数与新门作用在不同辅助因子上。故
\[
 V A_j^\gamma V^\dagger
 =I\otimes(A_j^\gamma+b^{-1}P_{j0})+
            \sum_{\delta=1}^3\sigma^\delta\otimes P_{j\delta},
\]
各 $P$ 为全部 $\boldsymbol A_i/b$ 的固定次数有界系数多项式。Leibniz 公式给 $\|[P,X]\|_2\le C b^{-1}\sqrt{\mathcal E(X)}$。非标量部分与主项正交，标量修正另有 $b^{-1}$，求平方和得到 (3)。

按照 $\Phi$ 内部共轭的顺序，先处理第 $n$ 个槽。它每次都遇到新的物理恒等输入，后续门不碰此槽。因此即使其他槽和旧物理站上有任意系数，其秩质量仍服从 [平移误差](comoving.md) 式 (5) 后的单门递推。快度 $\lambda_j$ 使升降概率同乘 $a_j^4/(a_j^2+\lambda_j^2)^2$，如 [跨尺度比较](bridge.md) 式 (5)。槽的平均秩每步至少按比例 $c_1/N$ 减少，$c_1>0$ 对所有槽一致。经过 $l_1$ 站后，该槽非标量部分的平方范数至多
$e^{-c_1 l_1/N}\mathcal E(X)$，因为初始平均秩不大于 $\mathcal E(X)$。

现在丢掉这一非标量部分。这个槽随后先遇到物理恒等，永远保持标量。下一槽成为每步首先作用的非空槽。对其余槽，丢弃操作不会增加 $\mathcal E$，前 $l_1$ 步最多使其增至 $C_0 e^{C l_1/N}$。以此类推，将总长度 $l$ 分成依次使用的 $l_1,\ldots,l_n$。第 $j$ 次丢弃部分的平方范数至多
\[
 C_0\exp\{(C\sum_{i<j}l_i-c_1 l_j)/N\}.
\]
可以令各段长度比例为 $1,L,\ldots,L^{n-1}$，$L>1+2C/c_1$，舍入误差吸收在常数中。这样每次丢弃都是指数小，剩余输入在全部槽为标量。后续精确步骤等距，三角不等式给出一个纯物理前 $l$ 站近似，到条件期望的误差只会更小，故得 (2)。

## 固定换序的代价

令 $W$ 为取自列表的正向子词，允许空词，$Q_W$ 是沿该词依次嵌入的二倍切口自旋之和，故
$(W-I)q=(T-I)Q_W$。在把 $W$ 放在最前的坐标下，$Q_W/b$ 满足 $\|X\|_2^2+\mathcal E(X)\le C$。在任意固定公共列表坐标中也满足这一点。

具体地，每个换序 $R$ 同时共轭两个槽。若标签相同，交换不改变总角导数。否则
\[
 \mathcal E(R X R^\dagger)\le C\mathcal E(X).
 \tag{4}
\]
只需对被换的槽用 [快度过程](rapidity-process.md) 式 (8)。将各生成元除以 $b$，总自旋记 $J$，快度差除以 $b$ 记 $d$，则 $R^\dagger(\boldsymbol A_i/b)R$ 满足
\[
 (d^2+\mathcal M)Y=F,\qquad
 \mathcal M Y=\tfrac12\{J^2/b^2,Y\}
\]
的分量方程，其中 $F$ 是有界系数的固定多项式，若取逆门就把快度差反号。由标签分离，$d^2+(a_i-a_j)^2/b^2\ge c>0$，逆在 $L^2$ 上一致有界。对方程取与 $X$ 的交换子。右端除 $[F,X]$ 外只增加 $[J^2/b^2,X]$ 与 $Y$ 左右乘积的平均。$Y$ 是归一自旋的酉共轭，算子范数一致有界。由 Leibniz 公式再乘回 $b$ 得 $\|[R^\dagger A_i^\gamma R,X]\|_2\le C\sqrt{\mathcal E(X)}$，即 (4)。故任意固定次换序后可用 (2)。

## 正向差和有界动量

对固定次数的 Laurent 多项式 $f_N$，先乘一个共同单项式把所有词变成正向。该乘法在每个纤维是等距的，且在全一处不改变值。设所得式为 $\sum_W d_W W$，$\sum_W d_W=0$，另取共同列表含足所有槽，令 $Y_N=\sum_W d_W Q_W/b$。于是
\[
 G_N(p)=\frac{N^2|1-e^{ip/N}|^2}{p^2}
          \frac{1}{N}\sum_{l\in\mathbb Z} e^{ipl/N}
                    \langle T^l Y_N,Y_N\rangle .
 \tag{5}
\]
按 (2) 及零均值，相关系数为 $O(e^{-c|l|/N})$。将前因子分子中的模平方写成 $2N^2(1-\cos(p/N))$，(5) 即在 $|\operatorname{Im}p|<c/2$ 上解析且局部一致有界。特别地实轴上局部等度连续。由 [快度过程](rapidity-process.md) 式 (3) 及 [时间极限](limit.md) 式 (6) 的取整替换（有界动量包的测度相对 $\rho_N$ 一致有界），$p^2G_N(p)$ 在紧支连续测试下有唯一极限 $\mathbb E_{\mathfrak m}(|f(Z)|^2\mid p_0=p)$。故每个局部一致收敛子列在非零处有相同连续极限，零点由连续性也唯一。这给出 (1) 的多项式版本。

一般 $C^1$ 函数可先在 $C^1$ 范数下用三角多项式逼近，减去全一处的值。若误差为 $\delta$ 且在全一处消失，则其绝对值被 $C\delta\sum_i|1-U_i|$ 控制。用 (5) 的单标签结果，$\sqrt{G_N}$ 在每个紧集上的一致误差至多 $C\delta$，零点按连续延拓。对变化的 $f_N$ 先换成 $f$ 也是同一估计。故 (1) 成立。每个 $N$ 固定时的连续代表也由此逼近确定。这里没有要求多项式的解析带宽在次数增长时统一。
