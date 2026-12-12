# 单个正标签的双曲核与 Hardy 投影

端名 `atlas-98`，Lacia，2026-12-11。本次纸面推导，待独立复核。本文在整个 $L^2(\mathfrak m)$ 中计算正向基本平移到单个正标签所张成空间的正交投影。使用[辅助相位](tilt.md)式 (1)–(2) 的两体 Gram 和条件均值。

## 结论

记 $A=(\alpha,\beta)$，$\alpha>0$，$X_A=1-Z_{\alpha,\beta}$，$p=p_0$，定义两个闭子空间
\[
 \mathscr V=\overline{\operatorname{span}}\{X_A:\alpha>0,\ \beta\in\mathbb R\},
 \qquad
 \mathscr P=\overline{\operatorname{span}}\{1-e^{itp}:t\ge0\}.
\]
闭包均在 $L^2(\mathfrak m)$ 中取，投影分别记为 $P_{\mathscr V}$、$P_{\mathscr P}$。内积对第二槽线性。给 $\mathscr P$ 一个具体的 Mellin 表示。先以
\[
 B(p)=p\int_0^\infty e^{itp}b(t)\,dt
\]
将 $L^2((0,\infty),dt)$ 等距映到 $\mathscr P$，Fourier 积分按平方可积意义取。再令 $b_0(u)=\sqrt2 e^u b(e^{2u})$，对 $u$ 取变换 $\widehat b_0(k)=\int e^{-iku}b_0(u)\,du$，频率空间使用 $dk/(2\pi)$。在此表示中，
\[
 \boxed{\displaystyle
 P_{\mathscr P}P_{\mathscr V}P_{\mathscr P}\big|_{\mathscr P}
 \quad\text{为乘子}\quad
 \lambda(k)=\frac{\pi(1+k^2)(9+k^2)}{32\cosh(\pi k/2)} .}
 \tag{1}
\]
因而
\[
 \boxed{\displaystyle
 \|P_{\mathscr V}B\|^2
 =\int_{\mathbb R}\lambda(k)|\widehat b_0(k)|^2\frac{dk}{2\pi}
 \le \frac{9\pi}{32}\|B\|^2 .}
 \tag{2}
\]
常数最优，$9\pi/32<1$，任一非零 $B$ 都是严格不等式。固定快度 $0$ 可由平移换为任意 $y$。单个标签允许取整个上半平面上的任意线性组合，系数为复数。这里没有加入标签的乘积。

[半圆投影](semicircle.md)固定了 $p$ 的值，在该条件 Hilbert 空间中可以用所有半径重构常向量 $e$。那里 $w_A$ 含因子 $(p+i/D_A)/p$，$D_A=\alpha^2+\beta^2$。这个因子在条件空间里是常数，在这里却随谱点变化。(2) 不限制允许系数随 $p$ 变化的重构。若只取一个单标签向量，或先以固定复系数相加再与 $\mathscr P$ 比较，则须计入这个区别。

## 上半平面核

将 $A$ 视为双曲上半平面上的点 $\beta+i\alpha$，度量和体积为
\[
 ds^2=\frac{d\alpha^2+d\beta^2}{\alpha^2},\qquad
 dv=\frac{d\alpha\,d\beta}{\alpha^2}.
\]
设 $C=(\xi,\gamma)$，记
\[
 s_{AC}=\cosh d(A,C)
 =\frac{\alpha^2+\xi^2+(\beta-\gamma)^2}{2\alpha\xi},\qquad
 Q_0(s)=\frac12\log\frac{s+1}{s-1},\qquad
 H(s)=s-(s^2-1)Q_0(s),\quad H(1)=1.
\]
按[辅助相位](tilt.md)式 (1)，归一向量 $Y_A=X_A/\alpha$ 的 Gram 为
\[
 K(A,C)=\langle Y_A,Y_C\rangle=\frac43 H(s_{AC}).
\]
所以 $\mathscr V$ 与该核的再生核 Hilbert 空间等距，向量 $B\in\mathscr V$ 对应函数 $A\mapsto\langle Y_A,B\rangle$。对一般 $B\in L^2(\mathfrak m)$，这一函数即表示 $P_{\mathscr V}B$。

取 $\Delta=\alpha^2(\partial_\alpha^2+\partial_\beta^2)$，符号约定为非正。对径向函数，$\Delta=(s^2-1)\partial_s^2+2s\partial_s$。直接微分得
\[
 (6-\Delta)H=4Q_0,\qquad -\Delta Q_0=2\pi\delta_C
\]
其中以 $C$ 为中心，第二式按 $dv$ 的分布理解。事实上 $Q_0(\cosh d)=\log\coth(d/2)$，在 $d>0$ 上调和，在零点为 $-\log d+O(1)$，内圆的负径向通量趋于 $2\pi$。$H(\cosh d)=1+O(d^2|\log d|)$，径向导数为 $O(d|\log d|)$，故第一式无额外点质量。因此
\[
 \frac3{32\pi}(-\Delta)(6-\Delta)K(\cdot,C)=\delta_C.
 \tag{3}
\]

对紧支光滑函数 $g$，由 (3)
\[
 g=\frac3{32\pi}\int K(\cdot,C)
             [(-\Delta)(6-\Delta)g](C)\,dv(C)
\]
既是逐点等式也是再生核空间中的表示。右侧 Bochner 积分存在，因为 $K(C,C)=4/3$，核连续，且系数紧支可积。用再生性和分部积分得其范数为
\[
 \boxed{\displaystyle
 \|g\|_K^2
 =\frac3{32\pi}\int\big(|\Delta g|^2+6|\nabla g|^2\big)\,dv .}
 \tag{4}
\]
下节仅对可以在右侧范数中由紧支光滑函数逼近的显式函数使用 (4)。无需预设其他边界条件，也无需断言所有核空间函数都能如此逼近。

## 在径向变量上对角化

取半圆坐标
\[
 \alpha=e^w\cos\theta,\qquad \beta=e^w\sin\theta,
 \qquad w\in\mathbb R,\quad -\pi/2<\theta<\pi/2 .
\]
则 $D_A=e^{2w}$，$ds^2=\sec^2\theta\,(dw^2+d\theta^2)$，
$\Delta=\cos^2\theta\,(\partial_w^2+\partial_\theta^2)$。若 $g=\cos\theta\,a(w)$，$a\in H^2(\mathbb R)$，则
\[
 \boxed{\displaystyle
 \|g\|_K^2
 =\frac9{256}\int_{\mathbb R}
              (1+k^2)(9+k^2)|\widehat a(k)|^2\frac{dk}{2\pi}.}
 \tag{5}
\]
这里 $H^2(\mathbb R)$ 指二阶 Sobolev 空间。先取 $a$ 紧支光滑。在距两角端点小于 $2\epsilon$ 的区间光滑截断，使截断函数在距端点小于 $\epsilon$ 时为零，其一、二阶导数分别为 $O(\epsilon^{-1})$、$O(\epsilon^{-2})$。因为 $\cos\theta=O(\epsilon)$，(4) 中截断差的梯度平方积分为 $O_a(\epsilon)$。二阶项按平直坐标是
$\int\cos^2\theta\,|(\partial_w^2+\partial_\theta^2)g|^2dw\,d\theta$，截断差的二阶导数为 $O_a(\epsilon^{-1})$，故这一项也是 $O_a(\epsilon)$。截断因而在核空间中收敛，并由点值连续性得到指定的 $g$。在 (4) 的积分里，
\[
 \int|\Delta g|^2dv=\frac{3\pi}{8}\int |a''-a|^2dw,\qquad
 \int|\nabla g|^2dv=\frac\pi2\int (|a'|^2+|a|^2)dw.
\]
用 Plancherel 即得 (5)。一般 $a$ 以紧支光滑函数在二阶 Sobolev 范数逼近，此逼近也逐点收敛，故结论不变。

## 基本平移的投影

由于 $p$ 的边缘为 $dp/(2\pi p^2)$，开头的 $b\mapsto B$ 等距。并且 $1-e^{itp}$ 对应 $-i\mathbf1_{[0,t]}$，这些函数的线性张成稠密，故像恰为 $\mathscr P$。由[辅助相位](tilt.md)式 (2)，对 $Y_A$ 条件化得到
\[
 \mathbb E_{\mathfrak m}[Y_A\mid p]
 =-\frac{4i\alpha p}{3(1-iD_Ap)}
 =p\int_0^\infty e^{itp}
     \left(-\frac{4i\alpha}{3D_A}e^{-t/D_A}\right)dt .
\]
此条件均值本身在 $\mathscr P$ 中。对 $B$ 作内积并代入 $t=e^{2u}$，
\[
 \begin{aligned}
 \langle Y_A,B\rangle
 &=\frac{4i\alpha}{3D_A}\int_0^\infty e^{-t/D_A}b(t)\,dt\\
 &=\cos\theta\,a(w),\qquad
 a(w)=\frac{4\sqrt2 i}{3}\int_{\mathbb R}
       e^{u-w} e^{-e^{2(u-w)}} b_0(u)\,du .
 \end{aligned}
\]
所以
\[
 \widehat a(k)=\frac{2\sqrt2 i}{3}\,
      \Gamma\!\left(\frac{1+ik}{2}\right)\widehat b_0(k),\qquad
 |\widehat a(k)|^2=\frac{8\pi}{9\cosh(\pi k/2)}
                      |\widehat b_0(k)|^2.
\]
第一式用 $z=e^{2(u-w)}$，第二式用 Gamma 反射公式。指数衰减保证 $a\in H^2(\mathbb R)$。以 (5) 计算 $P_{\mathscr V}B$ 的范数，即得 (2)，极化得到 (1)。最后用 $\cosh$ 的 Euler 乘积，
\[
 \lambda(k)=\frac{9\pi}{32}
   \prod_{n=2}^\infty
        \left(1+\frac{k^2}{(2n+1)^2}\right)^{-1}.
\]
最大值仅在 $k=0$ 取得，故 $L^2$ 中没有非零等号向量。取 $\widehat b_0$ 支撑逐渐收缩到零即可逼近上界。该计算给出了精确的投影损失，未决定不同快度之间完整的 Hardy 子空间相关，也未识别题定时间剖面。
