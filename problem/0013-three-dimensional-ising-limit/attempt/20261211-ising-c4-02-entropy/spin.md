# 总动量平移读出高自旋的谱测度

ising-c4-02，Lacia。使用 [高横动量 (1)–(8)](high.md) 及其全部上游输入，包含 07 的 [完整向量等式](../20261211-ising-c4-07-radial-comparison/global/vector.md)、[偶扇区无零质量](../20261211-ising-c4-07-radial-comparison/massless/README.md)和[调和内积 (1)–(5)](../20261211-ising-c4-07-radial-comparison/wave/gram.md)。本页限伸缩不变概率。测度 $\mu$ 仍为光面读数。若需测度膨胀，采用 [高横动量](high.md#结论)的 $\iota,X$。下面不要求非零位置处无原子。

平行结果见 06 的[质量与自旋](../20261211-c4-06-exterior-response/scalar/spin.md)。该稿对普通紧剖面有更强的联合谱结论。本页保留 $c\ne0$ 的未截断二次项，后续[单枚估计](tail.md)对纯二次项给不取平均的双侧谱窗和跨轨道条件。

## 结论

以 $\mathscr R(v)$ 表示 07 的换轴酉，$S$ 是使其在第 $j$ 行为 $((v-iM)/(v+iM))^j$ 乘横反射的自旋。下式的正负号只按这条约定，不预设空间转动生成元的正向。写
$$
      E_v(w)=\|w\|^2+v^{-2}\|Mw\|^2,\quad
      L_v=-\frac{2MS}{v^2+M^2},\qquad
      T_v(g,c)=-v^2 G(g)Z_v+c\,\tfrac{v^2}2\kappa Z_v .
$$
其中 $g\in C_c^\infty(\mathbb R\setminus\{0\})$，$c$ 为任意复数，$G(g)=\mu(g)$。设 $g(x)=\int\varphi(q)e^{iqx}dq$，
$$
     A(g)=\int\varphi(q)A_q\,dq
            =\int\varphi(q)q^2 e^{-iqX}\iota Z_q\,dq ,
$$
第二式按长度局部谱带极限。$A_q$ 如 [高横动量 (1)](high.md)。则对任意 $f\in C_c^\infty(\mathbb R\setminus\{0\})$，
$$
 \boxed{\quad
     \lim_{R\to\infty}\mathop{\rm av}_R
           E_v\big(f(L_v)T_v(g,c)\big)
          =\left\| f(X)\big(A(g)+c\,\iota Z\big)\right\|^2 .
 \quad}                                                             \tag{1}
$$
平均为 $\rho(v/R)dv/R$，$\rho$ 是 [高横动量](high.md) 的偶光滑概率密度。$c=0$ 时 $f$ 可不避零。右侧若含 $Z$ 须先乘窗再去掉长度截断。两槽可以同时极化。特别 $g=0,c=1$ 时右端是
$$
                \frac{B}{\pi}\int |f(x)|^2\frac{dx}{x^2} .          \tag{2}
$$
这里 $B=\Re\langle Z,\nu(1) Z\rangle$。确实伸缩和横向反射给该边际密度为 $x^{-2}$ 的常数倍，代入 $1-\cos x$ 定标。故要排除 $B>0$，只需在归一自旋 $L_v$ 的任意一个固定正距带上证明左端沿一列趋零。

## 把自旋谱乘法化成换轴

写 $f(x)=\int \eta(h)e^{ihx}dh$，在第 $j$ 行乘子 $\mathscr R(v)\mathscr R(v+h)$ 的相位关于 $h$ 的导数为 $-2jM/((v+h)^2+M^2)$。对 $|v|\ge2$ 有
$$
 \left\| f(L_v)-\int\eta(h)\mathscr R(v)\mathscr R(v+h)\,dh\right\|
                   \le C_f |v|^{-1}.                               \tag{3}
$$
估计与自旋号无关。先去掉 $|h|>|v|/2$ 的迅降尾。对每个 $M$ 令
$$
       s=\int_0^h\frac{v^2+M^2}{(v+r)^2+M^2}\,dr .
$$
则该段内 $s/h$ 一致上下有界，$|s-h|\le C h^2/|v|$，$|ds/dh-1|\le C|h|/|v|$。在积分里换元后相位恰为 $s L_v$。将变换后的密度换回 $\eta(s)$ 只付 $C_f/|v|$ 的一阶范数误差，因 $\eta$ 和导数迅降，两个区间相差的端部在 $|v|$ 的固定比例以外。联合谱演算即得 (3)，并可用在 $E_v^{1/2}$ 图范数。

## 移动慢的输入

把 $w=v+h$ 限于 $|h|\le |v|/2$。有
$$
 \begin{split}
       E_v(T_v(g,c))^{1/2}&\le C_{g,c}|v|^{1/2},\\
       E_v(T_w(g,c)-T_v(g,c))^{1/2}
                        &\le C_{g,c}|h|\,|v|^{-1/2}.               \tag{4}
 \end{split}
$$
第一式和第二式均由 [高横动量 (8) 的图估计](high.md#大动量第一侧)，把其中 $\nu(q)$ 换为固定 $G(g)$，用 $|G(g)|\le C_g\kappa$ 及 $\Gamma_g\le C_g\kappa$。$\kappa$ 本身的版本是 [07 局部 Lipschitz (2)](../20261211-ising-c4-07-radial-comparison/wave/gram.md#另一侧在质量能量下局部-lipschitz) 的伸缩。用 (3)–(4) 先去迅降尾再换输入，得
$$
   \mathscr R(v) f(L_v)T_v(g,c)
       =\int_{|h|\le |v|/2}\eta(h)\mathscr R(w)T_w(g,c)\,dh
                                       +o_{E_v^{1/2}}(1).           \tag{5}
$$
按 [高横动量 (7)–(8)](high.md) 和 07 完整向量式，
$$
    \mathscr R(w)T_w(g,c)
          =W_w+c(N_w-V_w)+o_{E_w^{1/2}}(1),\qquad
     N_w=\nu(w)Z,\quad V_w=\frac{w^2}{w^2+M^2}v_w .
$$
在所需的 $w$ 上 $E_w$ 和 $E_v$ 一致等价。$V_w$ 在非零实数上可微且 $E_v(V_w-V_v)^{1/2}\le C |h|/\sqrt{|v|}$，由有理式和质量缩放。故当 $c\ne0$ 时 $\int\eta=0$ 消去 $V_v$，截掉的尾亦可忽略。

## 位置读数

$W_w$ 由 [高横动量 (5)](high.md) 明确给出，取 $v+h$ 后，即每一项在 $G$ 中多乘 $e^{ihx}$。把积分放回整个实轴，对 $W_w$ 只需该稿 (5) 后的图分解，它在 $E_v^{1/2}$ 中至多按 $1+|h|$ 的固定幂增长，一致于 $|v|\ge2$。对 $N_w$ 用 $\|N_w\|\le C\sqrt{|w|}$、$\|M N_w\|\le C |w|^{3/2}$ 即可。在 $c\ne0$ 时，由 $\int\eta=0$ 得
$$
          \int \eta(h)N_{v+h}\,dh=-G(e^{ivx}f(x))Z .
$$
先在长度紧带上积分，右侧在质量图域有意义，左侧的图域积分由上述界存在，故普通向量的等式也给图域等式。

在 (5) 右端于是得到 [高横动量 (4)](high.md#一份高频读数) 的组合，膨胀向量为 $-f(X)(A(g)+c\,\iota Z)$。用该稿 (4)、(6) 给出的平均以及 $\mathscr R(v)$ 的酉性和保质量性，得到 (1)。

## 无平均的纯角尾

$g=0,c=1$ 的 (1) 对 $v\to+\infty$ 还可去平均。先取 $f$ 为偶函数。此时 $v$ 的正负只相差横向反射。记 $Y=\kappa Z_1/2$，$L=L_1$。则
$$
       E_v(f(L_v)T_v(0,1))=v E_1(f(L/v)Y)\qquad(v>0).
$$
在任一紧环，该缩放正测度质量一致有界。可把取值在该环的质量用一个大些环上、$R\asymp v$ 的平均从上控制。于是可取模糊极限，(1) 对任意紧支光滑平均权成立，逼近固定伸缩倍率的点质量，即给不取平均的同一极限。特别对 $0<a<b$，
$$
 \boxed{\displaystyle
  \lim_{R\to\infty}R E_1\!\left(\mathbf1_{\{aR<|L|\le bR\}}Y\right)
              =\frac{2B}{\pi}\left(\frac1a-\frac1b\right).
 }                                                                    \tag{6}
$$
把上端改成无穷也成立，用一致环带上界求和。只要任意一个固定倍率远角带有一列满足次线性倒数上界，就排除 $B>0$。

**状态。** 上游候选条件下的推导。式 (6) 也可对 07 的临界角增量作 Tauber 反演。本页 (1) 还保留了任意剖面 $g$ 与有符号谱窗之间的交叉信息。尚未消去右端的 $B$。
