# 第二组半波检出磁质量的绝对连续部分

固定真实三维单位键临界零场自由态的一枚实际切线，采用[角级数 (1)–(4)](series.md)、t16v [四支反向 (1)–(5)][return]、[Stieltjes 切口 (1)–(3)][stieltjes]、02 [任意角切口 (1)–(3)][slit]的候选输入。在移动谱带的记号中，$U_l$ 为 $\sqrt{E-M}$ 支的上半面等距边值，$V_l$ 为 $\sqrt{E+M}$ 支的实边收缩。负实轴均已吸收相位。只在单磁输入读，物理质量是 $m>0$。测度
$$
           d\nu(m)=2\pi\,d\rho_X(m)=w(m)dm+d\nu_{\rm s}(m)
$$
允许奇异。由[角级数 (3)](series.md)，有一份与普通角行 $l$ 无关的非负压缩 $p$，
$$
    \|V_l(r)f\|^2=\int p(r,m)|f(m)|^2d\nu(m),\qquad
      0\le p(r,m)\le\mathbf1_{\sqrt{2m}<|r|}.
$$
这里 $p$ 在未用的区域补零。令
$$
      d_*(m)=\int_{\mathbb R}p(r,m)\frac{dr}{1+r^2}.
$$

## 结论

第二组半波消去全部奇异磁质量，而且有以下二分，
$$
 \boxed{\begin{aligned}
         &d_*=0\quad d\nu_{\rm s}\text{ 几乎处处},\\
     &d_*\ne0\quad\text{于某个正 }\nu\text{ 测度集}\\
     &\hspace{8mm}\Longrightarrow\
              \int_0^\infty
               \frac{|\log w(m)|+|\log d_*(m)|}{1+m^2}\,dm
                                                    <\infty .
 \end{aligned}}                                                      \tag{1}
$$
特别，第二组有任一非零单磁输入存留，便有 $w>0$ 且 $d_*>0$ 在 Lebesgue 几乎处处成立。可对 $r>0$ 和 $r<0$ 分开使用，各自只需在那一半有非零存留，就能使相应半轴积分有同一结论。未由此排除 $\nu_{\rm s}$ 的存在，也未把 $d_*>0$ 换成 $p=1$。

若 $d_*=0$ 于 $\nu$ 几乎处处，则各角的 $U_l(z)$ 在单磁输入上均为与 $z$ 无关的等距。事实上[任意角切口 (3)][slit]使每个平坦输入的上半面列还具有非正 Fourier 支撑，故为常数，再用平坦输入在单磁上的稠密性。若第一支为常数而第二支非零，末节另给更强的必要条件。

## 对数质量的三份有限测度

固定普通角零。取 $c,d>0$，在割平面以主支定义
$$
      f(q)=e^{-c q^{1/4}-d q^{-1/4}},\qquad
      f_\pm(m)=f(-m\pm i0) .
$$
对任意 $\xi\in\mathbb R$，[切口稿][stieltjes]给 $q^{-i\xi}f(q)$ 的非正频率式。取 $\varphi$ 为任意 Fourier 光滑紧支于正半轴的 Schwartz 函数，$e$ 为任意普通输出向量，按 $\bar\varphi(r)\,dr$ 配对到 $e$。写
$$
 \begin{aligned}
       \int_{\mathbb R}\bar\varphi(r)
                    \langle e,U_0(r)u\rangle dr
                        &=\int g_0(m)u(m)\,d\nu(m),\\
       \int_{\pm r>0}\bar\varphi(r)
                    \langle e,V_0(r)u\rangle dr
                        &=\int g_\pm(m)u(m)\,d\nu(m).
 \end{aligned}
$$
$u\in L^2(d\nu)$，三个 $g$ 是 Riesz 代表的共轭。后两项的绝对值由 Cauchy 至多
$$
       C_\varphi\|e\|
              \left(\int d_\pm(m)|u(m)|^2d\nu(m)\right)^{1/2},
       \qquad d_\pm(m)=\int_{\pm r>0}
                                  \frac{p(r,m)}{1+r^2}\,dr .
$$
因此 $g_\pm$ 在 $d_\pm=0$ 处为零，且 $\int |g_\pm|^2/d_\pm\,d\nu<\infty$，零除零计零。

将 $g_0 f\,d\nu$ 与 $g_\pm f_\pm\,d\nu$ 按 $x=\log m$ 推前为三份有限复测度 $\mu_0,\mu_\pm$。以 $\widehat\mu(\xi)=\int e^{-i\xi x}d\mu(x)$，得到
$$
      \boxed{\qquad
          \widehat\mu_0(\xi)+e^{\pi\xi}\widehat\mu_+(\xi)
                  +e^{-\pi\xi}\widehat\mu_-(\xi)=0
                                \quad(\xi\in\mathbb R).
             \qquad}                                                \tag{2}
$$
所有指数都来自两岸的虚幂，不涉及将物理质量谱乘以点质量。

## 条带的两个端点

从 (2) 得 $\widehat\mu_+(\xi)=O(e^{-\pi\xi})$ 于 $\xi>0$，$\widehat\mu_-$ 的负半轴相反。故 $\mu_+$、$\mu_-$ 均绝对连续。具体可将 $\mu_+$ 周期化到任意大周长的圆上。正频系数绝对可和，减去其连续密度后只剩非正频的有限测度，按 F. 与 M. Riesz 定理它是绝对连续的。对实轴上任意有界零测集，周期像仍为零测集，原测度值只差无穷端的总变差尾。送周长无穷即得。$\mu_-$ 用镜像。

还要在 $\mu_+\ne0$ 时取得精确的对数权。对于 $-\pi<\Im z<0$，考虑
$$
  F(z)=\frac1{2\pi}\int_{\mathbb R} e^{i\xi z}\widehat\mu_+(\xi)d\xi
    =\frac1{2\pi i}\int_{\mathbb R}
       \left(\frac{d\mu_+(t)}{z-t}
            +\frac{d\mu_0(t)}{z-t+i\pi}
            +\frac{d\mu_-(t)}{z-t+2i\pi}\right).                    \tag{3}
$$
第二式在正频半轴先用 (2) 展开，再积分指数。每一份测度分解为四份正测度的线性组合后，这些 Cauchy 积分的虚部各有固定符号，因而把条带映到单位盘的坐标后都是有界全纯函数之商，有限和仍然如此。$F$ 在上边的边值就是 $d\mu_+/dx$。例如与其 Poisson 积分比较，负频完全相同，正频之差由指数衰减在趋至上边时一致趋零。

非零的有界全纯函数之商的边值有可积的绝对对数，取盘心的调和测度。可由分子、分母分别使用 Jensen 公式和 Fatou 引理得到，若盘心有零则先除相应幂。将条带的 $-i\pi/2$ 取为盘心，上边的权正比于 $1/\cosh x$。因而
$$
         \int_{\mathbb R}
            \left|\log\left|\frac{d\mu_+}{dx}\right|\right|
                          \frac{dx}{\cosh x}<\infty .                \tag{4}
$$
对 $\mu_-\ne0$ 的情形同样成立。宽度 $\pi$ 在此给 $dx/\cosh x=2dm/(1+m^2)$，无需缩窄条带。

## 回到实际质量

由两份外测度的绝对连续性及 $f_\pm$ 处处不为零，$g_\pm=0$ 于 $\nu_{\rm s}$ 几乎处处。对任意只在奇异部分的普通输入 $u$，因此
$$
             \mathbf1_{\pm r>0}V_0(r)u
$$
的 Fourier 支撑在非正半轴。这是有界向量函数，在一个实半轴为零，所以下半面 Hardy 唯一性给整份为零。取可数稠密输入或一枚处处非零的平方可积权即得 (1) 首行。同理若某一 $d_\pm$ 非零于正测度集，必有某一对 $\varphi,e$ 使对应的 $\mu_\pm\ne0$。

以 $\mu_+$ 为例。在 $x=\log m$，密度为 $m g_+(m) f_+(m) w(m)$。故 $w,d_+$ 几乎处处正。令 $b=|g_+|^2 w/d_+$，已知 $\int b\,dm<\infty$。取对数有
$$
          \log(w d_+)=
         2\log |d\mu_+/dx|-2\log m-2\log|f_+|-\log b .
$$
右端的负部关于 $dm/(1+m^2)$ 可积，由 (4)、平坦因子的显式式子及 $\log^+ b\le b$。又 $d_+\le\pi$，$\int w(m)dm/(1+m^2)<\infty$ 由磁质量累计。故 $\log^-w$、$\log^-d_+$ 各自可积，正部也有界积分，证 (1)。若零角 $U_0$ 在单磁上为常数，则 $g_0=0$。此时 (2) 使 $\widehat\mu_+$ 在正端以 $e^{-2\pi\xi}$ 衰减，单凭此点还不必为零。下面补充相应的限制。

## 不依赖第一支的情况

如果对给定 $\varphi,e$ 有 $\mu_0=0$，上面第二个积分项可去掉，条带拓宽到 $2\pi$，此时 (4) 的权换为 $1/\cosh(x/2)$。所以若第二支存留而第一支为常数，则
$$
       \int_0^\infty
             (|\log w(m)|+|\log d_*(m)|)
                         \frac{dm}{\sqrt m(1+m)}<\infty .
$$
这是一项更强的必要条件。它本身并不排除第二支。

[return]: ../../20261211-tangent-uniqueness/shell/arrival/return.md
[stieltjes]: ../../20261211-tangent-uniqueness/shell/arrival/stieltjes.md
[slit]: ../../20261211-ising-c4-02-entropy/border/slit.md
