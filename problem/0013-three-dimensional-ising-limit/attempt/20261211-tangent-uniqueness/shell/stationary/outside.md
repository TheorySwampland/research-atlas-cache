# 真磁伸缩修正在支撑外的物理梯度

采用 t16x [单环传递 (1)、(3)、(10)][ring]、[逐槽修正 (1)–(5)][velocity]、[单半面判据 (1)–(3)][side]，07 [条件方片隙 (7)][gap]、[位置分部 (2)–(4)][form]及各自上游的候选输入。使用单环传递中已给的远片因子，在两次守恒时将它保留下来。任一实际磁切线，$K(1)=1$，$g=\sqrt K$，$1/2<\alpha\le\beta<3/4$ 为滑动幂，$p>1$ 为严格贴壁幂。真面律写作 $\pi$，$D$ 是物理梯度，$\mu=\pi M$ 为正参考窗下的二次标记。$V$ 是单磁插槽的伸缩修正。

## 局部闭梯度

对开集 $U$，将 $F\mapsto\mathbf1_U D F$ 从 $\operatorname{Dom}\sqrt A$ 闭合至 $L^2(\pi)\to L^2(\mathbf1_U\mu)$，记为 $D_U$。它确实可闭。取正磁参考的预测 $h$，$D h=1$。对 $\psi\in C_c^\infty(U)$ 和有限个有界正高度紧支预测的有界光滑函数 $B$，有
$$
           \delta(\psi B)=B L_\psi h-\int\psi\,D B\,dM\in L^2(\pi).
$$
用[位置分部][form]、预测的有界相对梯度及质量矩。这样的 $\psi B$ 张满 $L^2(\mathbf1_U\mu)$，因为预测生成面记录，标记边际对原面律绝对连续。故伴随有稠密域。限制到更小开集时，与上述闭合相容。

取 $U$ 内开方片 $S$，边长 $s$。由[条件方片隙 (7)][gap]对图逼近取极限即得
$$
      \|F-E[F\mid \xi_{S^c}]\|_2^2
                   \le C s\|\mathbf1_S D_U F\|_{L^2(\mu)}^2 .
                                                                    \tag{1}
$$
在此处 $S$ 的边界可接触 $U$ 的边界。若 $F$ 已知仅读 $U^c$，则 $D_U F=0$，也可由下文的单孔公式直接得出。

## 单环的远片

令 $V_d^q(f)$ 为[单环传递][ring]所用的分量，$q$ 光滑且支在 $1\le |x|\le4$，$f$ 为实面积二次窗。若 $f$ 支撑与 $U$ 的距离至少为 $b>0$，则
$$
 \boxed{\qquad
       \|\mathbf1_U D V_d^q(f)\|_{L^2(\mu)}
         \le C_q\sqrt d\,g(d)
             \min\{1,(d/b)^{p-1/2}\}\|f\|_{L^2(d^2x)} .
        \qquad}                                                     \tag{2}
$$
这里 $p-1/2>1/2$，并没有把严格贴壁振幅替换成较强的逐记录平方标定。

先取 $d=1$。用固定小边长的方格分输入片 $B$、梯度片 $B'$，两中心距离与一取大者为 $R$。在[单环传递 (3)–(4)][ring]中传到 $\epsilon\downarrow0$ 时保留 $B'$，其结论给
$$
      \|\mathbf1_{B'}D C_{ij,l}(q;f\mathbf1_B)\|
                  \le C_q R^{-3/2-p} l^{-1}\|f\mathbf1_B\|_2 .
$$
确实原稿在两片上给出这个因子后才对全部片作 Young 求和。分离模板的 Fourier 展开对每个固定有限阶水平导数适用，片间距很大时以整份应力支撑在输入片的固定加宽内来取共同外壁，故同一上盖也适用于 $q$ 的一、二阶导数。

在[该稿 (10)][ring]先对 $j=1,2$ 从 $l$ 积分至固定小正高度，给 $C_{3j,l}$ 的梯度上盖 $C_q R^{-3/2-p}(1+|\log l|)\|f\mathbf1_B\|_2$。再对 $j=3$ 积分到零，得
$$
     \|\mathbf1_{B'} D V_1^q(f\mathbf1_B)\|
                   \le C_q R^{-3/2-p}\|f\mathbf1_B\|_2 .
$$
这是同一闭梯度下的强极限。若外片只取与 $U$ 相交的那些，且输入片与支撑相交，在 $b$ 很大时仅余 $R\ge c b$。二维行和为 $O(b^{1/2-p})$，Young 即得 (2) 的单位档。$b$ 有界时用全局式。按原稿 (1) 的单位换元，距离改为 $b/d$，总因子为 $\sqrt d\,g(d)$，证毕。

## 距离为正与接触半面

取 $f$ 有界紧支。若其支撑离 $U$ 至少 $b>0$，则
$$
  \boxed{\quad
      V(f)\in\operatorname{Dom}D_U,\qquad
      \|D_U V(f)\|_{L^2(\mu)}
                       \le C\sqrt b\,g(b)\|f\|_{L^2(d^2x)} .
        \quad}                                                      \tag{3}
$$
更具体地，取[逐槽稿][velocity]的二幂分割，$0<l\le b$，则
$$
       \sum_{d\le l}\|\mathbf1_U D V_d^q(f)\|
            \le C\sqrt b\,g(b)(l/b)^{p-\beta}\|f\|_2.
                                                                    \tag{4}
$$
由 (2) 在 $d\le b$ 用 $g(d)/g(b)\le C(b/d)^\beta$，在 $d>b$ 只用 $(d/b)^{1/2-\alpha}$ 求和。原向量和已在 $L^2(\pi)$ 收敛，故按局部图收敛。这里 $\alpha>1/2$ 在无穷远必需。

取 $H_\pm=\{\pm x_1>0\}$，$Q=(0,1)^2$。即便支撑与负半面相接，仍有
$$
 \boxed{\quad
       Z=V(\mathbf1_Q)\in\operatorname{Dom}D_{H_-},\qquad
       \|D_{H_-}Z\|\le C,\qquad
       D_{H_-} Z=0\quad\Longleftrightarrow\quad
                      X\text{ 有尺度律}.
        \quad}                                                      \tag{5}
$$
事实上对任意有界 $f$ 支在 $\overline Q$，在每个 $d\le1$ 将 $0<x_1\le d$ 的薄片与各档 $2^j d<x_1\le2^{j+1}d$ 分开。薄片的面积二次范数至多 $\sqrt d\|f\|_\infty$，后者至多 $\sqrt{2^j d}\|f\|_\infty$。代 (2) 再求和，仅付 $\sum_{j\ge0}2^{-j(p-1)}<\infty$。故
$$
      \|\mathbf1_{H_-} D V_d^q(f)\|
                   \le C d\,g(d)\|f\|_\infty \qquad(0<d\le1).
                                                                    \tag{6}
$$
对 $d\ge1$ 仍用全局上盖。此处使整侧梯度有限只需 $p>1,\ \beta<1,\ \alpha>1/2$。

若 $D_{H_-} Z=0$，在 $S=(-2N,0)\times(-N,N)$ 用 (1)，得 $Z$ 对每个 $N$ 都只读 $H_+$ 和远于 $N$ 的记录。直线边界可通过切去薄带后在磁窗二次范数逼近而忽略。由[单半面稿 (2) 后][side]同一条件相对密度估计，给出 $H_+$ 后，任一固定有界局部面读数再给出距原点 $N$ 以外的记录，预测改变量按 $L^2$ 趋零。确实先对正半面与负半面固定紧片内各一有界读数的乘积使用，按给定共同背景后的相对密度，负半面紧片与未给远尾的赔率误差为 $O(N^{-\alpha})$。再按二次稠密性即可。故 $Z\in L^2(\xi_{H_+})$，由[单半面判据][side]得尺度律。反向，尺度律给 $Z=\Delta\xi(\mathbf1_Q)$，它只读正半面，结论由下节证得。

## 单孔读数

令 $\Delta_h^y$ 为减去给定半宽 $h$ 方孔以外记录后的条件均值，$a_h\asymp h^{-3}$ 为[单孔标定](grid.md)的单位。对任何 $F,G\in\operatorname{Dom}D_U$ 及支在 $U$ 内紧集 $K$ 的有界可测 $w$，
$$
 \boxed{\quad
    a_h\int w(y)\langle\Delta_h^y F,\Delta_h^y G\rangle\,d^2 y
          \longrightarrow
          \int w(y)\overline{D_U F}D_U G\,d\mu .
      \quad}                                                        \tag{7}
$$
对全型域由[单孔平方和 (3)](grid.md)得到。由 (1) 和位置 Fubini，$h$ 小于 $K$ 到 $U^c$ 距离的一个固定小倍时，
$$
         \int_K\|\Delta_h^y G\|^2\,d^2y
                        \le C h^3\|D_U G\|^2 .
$$
这给 (7) 连续延至局部图。仅读 $U^c$ 的局部图向量在 (7) 左端恒为零，取 $G=F$、以 $K$ 穷尽 $U$，即得前述反向。对有界 $f$ 支在 $\overline Q$ 以及 $G=V(f)$，(6)、(7) 因而给负半面上可按小孔直接量出的局部能量，不需假设 $V(f)$ 整体有有限能量。

[ring]: ../../../20261211-ising-kac-fold/generator/transport.md
[velocity]: ../../../20261211-ising-kac-fold/generator/velocity.md
[side]: ../../../20261211-ising-kac-fold/generator/side.md
[gap]: ../../../20261211-ising-c4-07-radial-comparison/exterior/gap.md
[form]: ../../../20261211-ising-c4-07-radial-comparison/shell/form.md
